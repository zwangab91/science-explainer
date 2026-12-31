from eng import *
import os,bpy,json
def exr(f):
    n='cache/'+f.replace('/','_')+'.npy'
    if os.path.exists(n) and os.path.getmtime(n)>os.path.getmtime(f): return np.load(n)
    i=bpy.data.images.load(os.path.abspath(f),check_existing=False);w,h=i.size;a=np.empty(w*h*4,'f4');i.pixels.foreach_get(a);bpy.data.images.remove(i);a=a.reshape(h,w,4).astype('f2');a[...,3]=1
    np.save(n+f'.{os.getpid()}.npy',a);os.replace(n+f'.{os.getpid()}.npy',n);return a
_P={}
def ptex(n):
    if n not in _P:
        f=f'hi/{n}.exr';f=f if os.path.exists(f) else f'plates/{n}.exr'
        a=exr(f);t=tex(a.shape[1],a.shape[0],4,'f2',a.tobytes());t.build_mipmaps();t.filter=(moderngl.LINEAR_MIPMAP_LINEAR,moderngl.LINEAR);_P[n]=t
    return _P[n]
PL=Pass('''uniform sampler2D s;uniform vec2 c;uniform float z,g,sat;uniform vec3 tint;uniform vec4 box;void main(){vec2 q=uv;q.y=1.-q.y;if(q.x<box.x||q.x>box.z){o=vec4(0);return;}vec2 p=c+(q-.5)/z;p.x=(box.w>.5)?p.x:p.x;vec3 k=texture(s,vec2(p.x,1.-p.y)).rgb*g*tint;float l=dot(k,vec3(.3,.6,.1));o=vec4(mix(vec3(l),k,sat),0.);}''')
class Map:
    def __init__(s,u=.5,v=.5,z=1.,dx=0.): s.u,s.v,s.z,s.dx=u,v,z,dx
    def __call__(s,p): p=np.asarray(p,float);return np.stack([960+(p[...,0]-s.u)*1920*s.z,540+(p[...,1]-s.v)*1080*s.z],-1)
def plate(n,u=.5,v=.5,z=1.,g=1.,sat=1.,tint=(1,1,1),box=(-1,0,2,0)):
    h=.5/z;u=float(np.clip(u,h,1-h));v=float(np.clip(v,h,1-h));fb.use();add();PL(fb,s=ptex(n),c=(u,v),z=float(z),g=float(g),sat=float(sat),tint=tint,box=box);return Map(u,v,z)
# ------- ink on paper: alpha in R, time of writing in G
def homog(src,dst):
    A=[]
    for (x,y),(u,v) in zip(src,dst): A+=[[x,y,1,0,0,0,-u*x,-u*y,-u],[0,0,0,x,y,1,-v*x,-v*y,-v]]
    return np.linalg.svd(np.array(A,float))[2][-1].reshape(3,3)
SX=4.15;HP=np.array([[SX,0,-.5*SX],[0,-SX*9/16,.5*SX*9/16],[0,0,1.]])
IK=Pass('''uniform sampler2D s;uniform vec2 c;uniform float z,p,a;uniform mat3 H;uniform vec4 r;uniform vec3 col;void main(){vec2 q=uv;q.y=1.-q.y;q=c+(q-.5)/z;vec3 h=H*vec3(q,1.);vec2 w=h.xy/h.z;vec2 t=(w-r.xy)/(r.zw-r.xy);if(any(lessThan(t,vec2(0)))||any(greaterThan(t,vec2(1)))){o=vec4(0);return;}
vec2 k=texture(s,t).rg;float m=k.r*smoothstep(k.g-.002,k.g+.012,p*1.02)*a;m*=.93;o=vec4(col*m,m);}''')
PX=520 # canvas px per paper unit
def _t(im,tm): a=np.stack([im,tm],-1).astype('u1')[::-1];t=ctx.texture((im.shape[1],im.shape[0]),2,a.tobytes());t.build_mipmaps();t.filter=(moderngl.LINEAR_MIPMAP_LINEAR,moderngl.LINEAR);return t
class Ink:
    """text with x_ (sub), ^ marks: segments list of (string,size factor,dy)"""
    def __init__(s,segs,x,y,sz,anc='l',col=(.012,.016,.045)):
        if isinstance(segs,str): segs=[(segs,1,0)]
        W_=0;L=[]
        for t,f,dy in segs:
            for ch in t:
                k='mg' if 0x370<=ord(ch)<0x400 else 'm';ft=font(k,int(sz*PX*f));L.append((ch,ft,W_,dy));W_+=ft.getlength(ch)
        m=int(sz*PX*.5);im=Image.new('L',(int(W_)+2*m,int(sz*PX*1.9)));d=ImageDraw.Draw(im);b=sz*PX*1.3
        for ch,ft,x0,dy in L: d.text((m+x0,b+dy*sz*PX),ch,font=ft,fill=255,anchor='ls')
        a=np.array(im);h,w=a.shape;tm=np.clip((np.arange(w)-m)/W_,0,1)[None]*235+np.linspace(12,0,h)[:,None];s.t=_t(a,np.broadcast_to(tm,a.shape).clip(0,250));s.col=col
        W1=w/PX;x0=x-m/PX-(0 if anc=='l' else W_/PX/2);s.r=(x0,y-(h-b)/PX,x0+W1,y-(h-b)/PX+h/PX);s.w=W_/PX
class Stroke:
    def __init__(s,paths,wd=.018,col=(.012,.016,.045)):
        P=[np.asarray(p,float) for p in paths];al=np.concatenate(P);x0,y0=al.min(0)-.08;x1,y1=al.max(0)+.08;w,h=int((x1-x0)*PX),int((y1-y0)*PX);im=np.zeros((h,w));tm=np.full((h,w),250.);yy,xx=np.mgrid[0:h,0:w]
        L=[np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))] for p in P];T_=sum(l[-1] for l in L);acc=0;rg=np.random.default_rng(3)
        for p,l in zip(P,L):
            n=int(l[-1]*PX/2)+2;u=np.linspace(0,l[-1],n);wob=np.convolve(rg.standard_normal(n+60),np.hanning(61)/30,'valid')*.004
            X=(np.interp(u,l,p[:,0])-x0)*PX+wob*PX;Y=(y1-np.interp(u,l,p[:,1]))*PX+wob[::-1]*PX;R=wd*PX/2*(1+.15*np.convolve(rg.standard_normal(n+60),np.hanning(61)/30,'valid'))
            for a,b,r,q in zip(X,Y,R,u):
                i0,i1,j0,j1=int(max(b-r-2,0)),int(b+r+3),int(max(a-r-2,0)),int(a+r+3);c=np.clip(r+.5-np.hypot(xx[i0:i1,j0:j1]-a,yy[i0:i1,j0:j1]-b),0,1)*255;S=im[i0:i1,j0:j1];tt=tm[i0:i1,j0:j1];tt[(c>0)&(tt==250)]=(acc+q)/T_*240;np.maximum(S,c,out=S)
            acc+=l[-1]
        s.t=_t(im,tm);s.r=(x0,y0,x1,y1);s.col=col
def ink(M,k,p,a=1.,col=None):
    if p<=0 or a<=0: return
    fb.use();add();IK(fb,s=k.t,c=(M.u,M.v),z=float(M.z),p=float(min(p,1.)),a=float(a),H=HP,r=k.r,col=col or k.col)
# ------- glowing particle with a readable surface
OB=ctx.program(vertex_shader='#version 330\nin vec2 k;uniform vec3 b;out vec2 e;void main(){e=k*3.2;vec2 p=b.xy+k*b.z*3.2;gl_Position=vec4(p.x/960.-1.,1.-p.y/540.,0,1);}',fragment_shader='''#version 330
in vec2 e;out vec4 o;uniform vec3 col;uniform float a,t,sgn,glow;
float n3(vec3 p){return sin(p.x*2.1+1.7*sin(p.y*1.7+t*.6))*sin(p.y*2.3+1.3*sin(p.z*2.1-t*.5))*sin(p.z*1.9+1.9*sin(p.x*1.3+t*.4));}
void main(){float r=length(e);vec3 c=vec3(0);float al=0.;if(r<1.){vec3 n=vec3(e.x,-e.y,sqrt(1.-r*r));float f=pow(1.-n.z,2.2);float m=n3(n*1.6)*.5+n3(n*3.1+3.)*.25;float l=max(dot(n,normalize(vec3(-.5,.6,.65))),0.);c=col*(.13+.30*l+.22*m*m*3.+1.5*f)+pow(max(dot(reflect(vec3(0,0,-1),n),normalize(vec3(-.5,.6,.65))),0.),30.)*.6;
float w=.085;float s=0.;if(abs(e.y)<w&&abs(e.x)<.40)s=1.;if(sgn>0.&&abs(e.x)<w&&abs(e.y)<.40)s=1.;c=mix(c,vec3(1.8),s*step(.5,abs(sgn)));float aa=smoothstep(1.,1.-.03,r);c*=aa;al=aa;}
float h=exp(-max(r-1.,0.)*2.6)*smoothstep(3.2,1.8,r)*(r>1.?1.:0.);o=vec4((c+col*h*.30*glow)*a,al*a);}''')
_oq=ctx.buffer(np.array([-1,-1,1,-1,-1,1,1,1],'f4').tobytes());_ov=ctx.vertex_array(OB,[(_oq,'2f','k')])
def orb(p,r,col,sgn=0,a=1.,t=0.,glow=1.):
    if a<=.003 or r<.3: return
    fb.use();add();OB['b']=(float(p[0]),float(p[1]),float(r));OB['col']=tuple(map(float,col));OB['a']=float(a);OB['t']=float(t);OB['sgn']=float(sgn);OB['glow']=float(glow);_ov.render(moderngl.TRIANGLE_STRIP)
VI=np.array([.45,.38,1.])
def ray(p,d,s,k,L=170,lam=26,amp=13,col=(.75,.70,1.),t=0):
    """gamma ray: short wave packet whose head has travelled s px along d"""
    if k<=0 or s<=0: return
    d=np.asarray(d,float)/np.hypot(*d);n=np.array([-d[1],d[0]]);x=np.linspace(max(0,s-2*L),s,160);e=np.sin(np.pi*np.clip((x-(s-2*L))/(2*L),0,1))**1.2
    q=np.asarray(p,float)+d*x[:,None]+n*(amp*e*np.sin(x*6.283/lam))[:,None];line(q,np.array(col)*(e*k)[:,None],2.)
    tr=np.linspace(0,max(0,s-L),40);line(np.asarray(p,float)+d*tr[:,None],np.array(col)*.10*k*np.linspace(.2,1,40)[:,None],1.2)
def flash(p,r,k): 
    if k>.002 and r>100: blob(*p,r*1.1,r*1.1,np.array([.55,.55,1.])*k*.5);blob(*p,r*.42,r*.42,np.array([1.,.95,.9])*k*2.2)
    elif k>.002: dots([p],r*2.6,np.array([.55,.55,1.])*k*.55);dots([p],r,np.array([1.,.95,.9])*k*2.2)
# ------- antialias
ldr=ctx.texture((W,H),3);ldr.filter=(moderngl.LINEAR,)*2;ldrf=ctx.framebuffer([ldr]);ident=Pass('uniform sampler2D s;void main(){o=texture(s,uv);}')
QD=Pass('uniform sampler2D s;uniform vec4 b;uniform vec3 c0,c1;uniform float a;void main(){vec2 q=uv;q.y=1.-q.y;vec2 t=(q*vec2(1920,1080)-b.xy)/(b.zw-b.xy);if(any(lessThan(t,vec2(0)))||any(greaterThan(t,vec2(1)))){o=vec4(0);return;}float v=texture(s,t).r;o=vec4(mix(c0,c1,smoothstep(.35,1.1,v))*v*a,0.);}')
