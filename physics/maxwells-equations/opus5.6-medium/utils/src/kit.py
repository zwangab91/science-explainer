from eng import *
import phys as ph
MS=4
_c=ctx.renderbuffer((W,H),4,samples=MS,dtype='f2');_d=ctx.depth_renderbuffer((W,H),samples=MS);msf=ctx.framebuffer([_c],_d)
refl_t=tex(W//2,H//2);refl_d=ctx.depth_renderbuffer((W//2,H//2));reflf=ctx.framebuffer([refl_t],refl_d);rb_t=tex(W//2,H//2);rbf=ctx.framebuffer([rb_t])
LIGHT='''
vec3 env(vec3 d,float r){vec3 c=mix(vec3(.05,.055,.07),vec3(.13,.15,.21),smoothstep(-.6,.9,d.y));float e=.05+r*.8;
 vec3 a=normalize(vec3(-.6,.75,.45)),b=normalize(vec3(.9,.25,.3)),g=normalize(vec3(.1,.35,-1.));
 c+=vec3(1.,.93,.84)*2.4*smoothstep(.93-e*.35,.93+e*.12,dot(d,a))/(1.+r*2.);
 c+=vec3(.5,.7,1.)*1.3*smoothstep(.95-e*.35,.95+e*.1,dot(d,b))/(1.+r*2.);c+=vec3(.6,.75,1.)*.8*smoothstep(.90-e*.35,.90+e*.1,dot(d,g))/(1.+r*2.);return c;}
vec3 shade(vec3 n,vec3 v,vec3 alb,float met,float r){vec3 f0=mix(vec3(.04),alb,met);vec3 c=vec3(0);vec3 L[3]=vec3[3](normalize(vec3(-.6,.75,.45)),normalize(vec3(.9,.25,.3)),normalize(vec3(.1,.35,-1.)));vec3 K[3]=vec3[3](vec3(1.,.93,.84)*2.2,vec3(.5,.7,1.)*.8,vec3(.6,.75,1.)*.8);
 float a2=max(r*r*r*r,.002);for(int i=0;i<3;i++){float nl=max(dot(n,L[i]),0.);vec3 h=normalize(L[i]+v);float nh=max(dot(n,h),0.);float D=a2/(3.14*pow(nh*nh*(a2-1.)+1.,2.));c+=K[i]*nl*(alb*(1.-met)*.7+f0*min(D,14.)*.12);}
 float fr=pow(1.-max(dot(n,v),0.),5.);c+=alb*(1.-met)*mix(vec3(.03),vec3(.09,.11,.15),n.y*.5+.5);c+=env(reflect(-v,n),r)*(f0+(max(vec3(1.-r),f0)-f0)*fr);return c;}
'''
VSI='''#version 330
in vec3 p;in vec3 n;in float hd;in vec4 a;in vec4 b;in vec4 c;in vec4 d;uniform mat4 VP;uniform float fy;out vec3 Wp,N;flat out vec4 C,M;
// a: position, radius ; b: axis vector, headsize ; c: colour, emission ; d: metal, rough, -, -
void main(){float L=length(b.xyz);vec3 y=L>1e-6?b.xyz/L:vec3(0,1,0);vec3 t=abs(y.y)<.95?vec3(0,1,0):vec3(1,0,0);vec3 x=normalize(cross(t,y)),z=cross(x,y);
 vec3 q;float hl=min(b.w,L*.62);
 if(KIND==0){float s=hl/max(b.w,1e-6);q=vec3(p.x*a.w*s,hd>.5?L-hl+p.y*hl:p.y*(L-hl),p.z*a.w*s);}
 else if(KIND==1)q=p*a.w; else if(KIND==2)q=vec3(p.x*a.w,p.y*L,p.z*a.w); else q=vec3(p.x*a.w,p.y*L,p.z*b.w);
 vec3 nn=KIND==3?normalize(n/vec3(a.w,L,b.w)):n;Wp=a.xyz+x*q.x+y*q.y+z*q.z;N=x*nn.x+y*nn.y+z*nn.z;if(KIND==1){Wp=a.xyz+q;N=n;}Wp.y=fy<0.?-Wp.y:Wp.y;if(fy<0.)N.y=-N.y;C=c;M=d;if(fy>1e8)Wp+=b.xyz*b.w*hd*a.w;gl_Position=VP*vec4(Wp,1);}'''
FSI='#version 330\n'+LIGHT+'''in vec3 Wp,N;flat in vec4 C,M;uniform vec3 cp;uniform float dimk;out vec4 o;void main(){vec3 v=normalize(cp-Wp),n=normalize(N);if(dot(n,v)<0.)n=-n;vec3 c=shade(n,v,C.rgb,M.x,M.y);float nv=max(dot(n,v),0.);c+=C.rgb*C.a*(M.z>.5?(.25+1.1*pow(nv,2.)):(.55+.45*nv));if(M.z>.5)c+=vec3(1.)*C.a*.6*pow(nv,8.);o=vec4(c*dimk,1);}'''
def _arrow(k=20):
    V_=[];a=np.linspace(0,2*np.pi,k+1);r=.42
    prof=[((r,0),(r,1),(1,0),0),((r,1),(r,1),(1,0),0),((0,0),(r,0),(0,-1),0)]
    def seg(r0,y0,r1,y1,nr,ny,h):
        for i in range(k):
            P=lambda q,rr,yy:(rr*np.cos(a[q]),yy,rr*np.sin(a[q]),nr*np.cos(a[q]),ny,nr*np.sin(a[q]),h)
            V_.extend([P(i,r0,y0),P(i,r1,y1),P(i+1,r0,y0),P(i+1,r0,y0),P(i,r1,y1),P(i+1,r1,y1)])
    seg(r,0,r,1,1,0,0);seg(0,0,r,0,0,-1,0);seg(1,0,0,1,.93,.36,1);seg(0,0,1,0,0,-1,1);return np.array(V_,'f4')
def _sph(k=48,m=28):
    V_=[];P=lambda i,j:(lambda t,f:(np.sin(t)*np.cos(f),np.cos(t),np.sin(t)*np.sin(f)))(np.pi*j/m,2*np.pi*i/k)
    for i in range(k):
        for j in range(m):
            for q in((i,j),(i+1,j),(i,j+1),(i,j+1),(i+1,j),(i+1,j+1)):p=P(*q);V_.append(p+p+(0,))
    return np.array(V_,'f4')
def _cyl(k=64,bev=.0):
    V_=[];a=np.linspace(0,2*np.pi,k+1)
    def seg(r0,y0,r1,y1,nr,ny):
        for i in range(k):
            P=lambda q,rr,yy:(rr*np.cos(a[q]),yy,rr*np.sin(a[q]),nr*np.cos(a[q]),ny,nr*np.sin(a[q]),0);V_.extend([P(i,r0,y0),P(i,r1,y1),P(i+1,r0,y0),P(i+1,r0,y0),P(i,r1,y1),P(i+1,r1,y1)])
    seg(1,0,1,1,1,0);seg(0,0,1,0,0,-1);seg(1,1,0,1,0,1);return np.array(V_,'f4')
def _box():
    V_=[]
    for ax in range(3):
        for s in(-1,1):
            n=[0,0,0];n[ax]=s;u,v=[k for k in range(3) if k!=ax]
            for q in((-1,-1),(1,-1),(-1,1),(-1,1),(1,-1),(1,1)):p=[0,0,0];p[ax]=s;p[u]=q[0];p[v]=q[1];p=[p[0],p[1]*.5+.5,p[2]];V_.append(p+n+[0])
    return np.array(V_,'f4')
class Mesh:
    def __init__(s,kind,data):
        s.p=ctx.program(vertex_shader=VSI.replace('KIND',str(kind)),fragment_shader=FSI);s.ib=ctx.buffer(reserve=64*20000,dynamic=True)
        s.v=ctx.vertex_array(s.p,[(ctx.buffer(data.tobytes()),'3f 3f 1f' if 'hd' in s.p else '3f 3f 4x','p','n',*(['hd'] if 'hd' in s.p else [])),(s.ib,'4f 4f 4f 4f/i','a','b','c','d')]);s.n=len(data)
ARW,SPHM,CYL,BOX=Mesh(0,_arrow()),Mesh(1,_sph()),Mesh(2,_cyl()),Mesh(3,_box())
TUP=ctx.program(vertex_shader='''#version 330
in vec3 p;in vec3 n;in vec4 c;in vec2 d;uniform mat4 VP;uniform float fy;out vec3 Wp,N;out vec4 C;out vec2 M;void main(){Wp=p;N=n;if(fy<0.){Wp.y=-Wp.y;N.y=-N.y;}C=c;M=d;gl_Position=VP*vec4(Wp,1);}''',fragment_shader='#version 330\n'+LIGHT+'''in vec3 Wp,N;in vec4 C;in vec2 M;uniform vec3 cp;uniform float dimk;out vec4 o;void main(){vec3 v=normalize(cp-Wp),n=normalize(N);if(dot(n,v)<0.)n=-n;vec3 c=C.a<-.5?vec3(0):shade(n,v,C.rgb,M.x,M.y);c+=C.rgb*max(C.a,0.)*(.5+.5*max(dot(n,v),0.));o=vec4(c*dimk,1);}''')
_tv=ctx.buffer(reserve=48<<20,dynamic=True);TUV=ctx.vertex_array(TUP,[(_tv,'3f 3f 4f 2f','p','n','c','d')])
class Scene:
    def __init__(s): s.I={0:[],1:[],2:[],3:[]};s.T=[];s.after=[]
    def _add(s,k,pos,r,ax,hd,col,em,met,ro,fl):
        pos=np.atleast_2d(np.asarray(pos,float));n=len(pos);o=np.zeros((n,16),'f4');o[:,:3]=pos;o[:,3]=r;o[:,4:7]=ax;o[:,7]=hd;o[:,8:11]=col;o[:,11]=em;o[:,12]=met;o[:,13]=ro;o[:,14]=fl;s.I[k].append(o)
    def arrows(s,pos,vec,col,r=.05,hd=.18,em=.5,met=0.,ro=.35,center=False):
        pos=np.atleast_2d(np.asarray(pos,float));vec=np.broadcast_to(np.asarray(vec,float),pos.shape);L=np.linalg.norm(vec,axis=1);k=L>.012
        if not k.any():return
        if center:pos=pos-vec/2
        g=lambda x:np.asarray(x)[k] if np.ndim(x)>0 and len(np.asarray(x))==len(k) else x
        s._add(0,pos[k],g(r),vec[k],g(hd),g(col),g(em),met,ro,0)
    def ball(s,pos,r,col,em=0.,met=0.,ro=.3,glow=0): s._add(1,pos,r,(0,1,0),0,col,em,met,ro,glow)
    def cyl(s,a,b,r,col,em=0.,met=1.,ro=.25): a=np.asarray(a,float);s._add(2,a,r,np.asarray(b,float)-a,0,col,em,met,ro,0)
    def box(s,a,ax,hx,hz,col,em=0.,met=0.,ro=.3): s._add(3,a,hx,ax,hz,col,em,met,ro,0)
    def tube(s,P,r,col,em=0.,met=0.,ro=.3,k=7,pure=False):
        """P (m,n,3); col (3,) or (m,n,3); em scalar or (m,n)"""
        P=np.asarray(P,float);P=P[None] if P.ndim==2 else P;m,n=P.shape[:2];d=np.gradient(P,axis=1);d/=np.linalg.norm(d,axis=-1,keepdims=True)+1e-12
        ref=np.where(np.abs(d[:,:1,1:2])<.9,np.array([0,1.,0]),np.array([1.,0,0]));u=np.empty_like(P);x=np.broadcast_to(ref,(m,1,3))[:,0]
        for i in range(n): x=x-d[:,i]*(x*d[:,i]).sum(-1,keepdims=True);x=x/(np.linalg.norm(x,axis=-1,keepdims=True)+1e-12);u[:,i]=x
        w=np.cross(d,u);a=np.linspace(0,2*np.pi,k+1);N=u[:,:,None]*np.cos(a)[:,None]+w[:,:,None]*np.sin(a)[:,None]
        r=np.broadcast_to(np.asarray(r,float),(m,n));V_=np.zeros((m,n,k+1,12),'f4');V_[...,:3]=P[:,:,None]+N*r[...,None,None];V_[...,3:6]=N;V_[...,6:9]=np.broadcast_to(np.asarray(col,float),(m,n,3))[:,:,None];V_[...,9]=np.broadcast_to(np.asarray(em,float),(m,n))[:,:,None];V_[...,10]=met;V_[...,11]=ro
        q=np.stack([V_[:,:-1,:-1],V_[:,1:,:-1],V_[:,:-1,1:],V_[:,:-1,1:],V_[:,1:,:-1],V_[:,1:,1:]],-2);s.T.append(q.reshape(-1,12))
    def _go(s,cam,fy,dim):
        VP=vp(cam)
        for k,m in((0,ARW),(1,SPHM),(2,CYL),(3,BOX)):
            if not s.I[k]:continue
            d=np.concatenate(s.I[k]);m.ib.orphan();m.ib.write(d.astype('f4').tobytes());_u(m.p,VP,cam,fy,dim);m.v.render(moderngl.TRIANGLES,m.n,instances=len(d))
        if s.T:
            d=np.concatenate(s.T).astype('f4');_u(TUP,VP,cam,fy,dim)
            for i in range(0,len(d),900000): q=d[i:i+900000];_tv.orphan();_tv.write(q.tobytes());TUV.render(moderngl.TRIANGLES,len(q))
    def draw(s,cam,bg=1.,floor=None,rf=.5,dim=1.,tint=(1,1,1)):
        ctx.disable(moderngl.BLEND)
        if floor is not None:
            # shift world so floor is y=0
            c2=Cam(cam.pos-np.array([0,floor,0]),cam.pos-np.array([0,floor,0])+cam.R[2]);c2.R=cam.R;c2.f=cam.f;sh=s._shift(-floor)
            reflf.use();ctx.clear(0,0,0,0);ctx.enable(moderngl.DEPTH_TEST);sh._go(c2,-1.,dim);ctx.disable(moderngl.DEPTH_TEST);_bl(rbf,s=refl_t,d=(2.6/960,0));_bl(reflf,s=rb_t,d=(0,3.2/540))
        BGP(hdr_fb(),cR=cam.R,cf=cam.f,cp=cam.pos-np.array([0,floor or 0,0]),fl=1. if floor is not None else 0.,rt=refl_t,rf=float(rf),k=float(bg),tint=tint)
        msf.clear(0,0,0,1,depth=1.0);BGC(msf,s=hdr)
        ctx.enable(moderngl.DEPTH_TEST);s._go(cam,1.,dim);ctx.disable(moderngl.DEPTH_TEST);ctx.copy_framebuffer(fb,msf);fb.use();add()
    def _shift(s,dy):
        o=Scene()
        for k in s.I:
            for a in s.I[k]:b=a.copy();b[:,1]+=dy;o.I[k].append(b)
        for a in s.T:b=a.copy();b[:,1]+=dy;o.T.append(b)
        return o
def hdr_fb(): return fb
def _u(p,VP,cam,fy,dim):
    for n,v in(('VP',tuple(VP.T.ravel())),('cp',tuple(cam.pos)),('fy',float(fy)),('dimk',float(dim))):
        if n in p:p[n]=v
def vp(c,n=.05,f=400.):
    V=np.eye(4);V[0,:3],V[1,:3],V[2,:3]=c.R[0],c.R[1],-c.R[2];V[:3,3]=-V[:3,:3]@c.pos;P=np.zeros((4,4));P[0,0]=c.f/960;P[1,1]=c.f/540;P[2,2]=(f+n)/(n-f);P[2,3]=2*f*n/(n-f);P[3,2]=-1;return P@V
_bl=Pass('uniform sampler2D s;uniform vec2 d;void main(){vec4 c=texture(s,uv)*.2;for(int i=1;i<5;i++){float w=exp(-float(i*i)*.12)*.17;c+=w*(texture(s,uv+d*float(i))+texture(s,uv-d*float(i)));}o=c;}')
BGC=Pass('uniform sampler2D s;void main(){o=vec4(texture(s,uv).rgb,1);}')
BGP=Pass('''uniform mat3 cR;uniform float cf,fl,rf,k;uniform vec3 cp,tint;uniform sampler2D rt;
float h2(vec2 p){vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}float vn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h2(i),h2(i+vec2(1,0)),f.x),mix(h2(i+vec2(0,1)),h2(i+1.),f.x),f.y);}
void main(){vec3 d=normalize(vec3((uv.x-.5)*1920./cf,(uv.y-.5)*1080./cf,1)*cR);vec2 q=uv-vec2(.5,.52);vec3 c=mix(vec3(.013,.019,.040),vec3(.0015,.002,.005),smoothstep(0.,.75,length(q*vec2(1.,.8))))*k*tint;
 if(fl>.5&&d.y<-.001){float t=-cp.y/d.y;vec3 p=cp+d*t;float m=vn(p.xz*2.)*.6+vn(p.xz*9.)*.4;float F=.05+.9*pow(1.-abs(d.y),4.);vec3 w=vec3(.012,.016,.028)*exp(-dot(p.xz,p.xz)*.012)*k*(.7+.6*m)+texture(rt,uv).rgb*F*rf*(.7+.5*m)*2.;c=mix(c,w,exp(-max(t-14.,0.)*.05));}
 o=vec4(c,1);}''')
# soft drifting dust for depth
_ds=np.random.default_rng(4).uniform(-1,1,(170,3))
def dust(c,t,box=(9,5,9),k=1.,ctr=(0,0,0)):
    P=_ds*np.array(box)+np.array(ctr)+np.stack([.12*np.sin(t*.11+_ds[:,1]*9),.10*np.sin(t*.13+_ds[:,0]*7),.1*np.cos(t*.09+_ds[:,2]*8)],1);p,z=c(P);g=(z>.6)
    if g.any():dots(p[g],np.clip(26/z[g],1.4,9),np.array([.10,.14,.22])*k*(1/(1+(z[g]/9)**2))[:,None])
def glow(c,p,r,col): q,z=c(np.asarray(p,float));dots(q,r*c.f/z,col)
def tex_label(n): pass
eAM=np.array([1.,.33,.045]);eCY=np.array([.07,.42,1.]);COP=np.array([.92,.45,.24]);BRA=np.array([.85,.58,.24]);STL=np.array([.55,.58,.64]);RED=np.array([.72,.05,.035]);WHT=np.array([.78,.79,.82])
# --------- equations rendered with a maths font
_eq={}
EQP=ctx.program(vertex_shader='#version 330\nin vec2 p;in vec2 t;out vec2 u;void main(){u=t;gl_Position=vec4(p.x/960.-1.,1.-p.y/540.,0,1);}',fragment_shader='#version 330\nin vec2 u;out vec4 o;uniform sampler2D s;uniform vec4 c;void main(){float a=texture(s,u).r;o=vec4(c.rgb*a*c.a,a*c.a);}');EQV=ctx.vertex_array(EQP,[(tb,'2f 2f','p','t')])
EQS=[]
def eqn(s,x,y,sz=44,col=(1,1,1),a=1.,anc='m'):
    if a<.003:return 0
    k=(s,sz)
    if k not in _eq:
        import matplotlib;matplotlib.use('Agg');matplotlib.rcParams['mathtext.fontset']='stix'
        from matplotlib.textpath import TextPath
        from matplotlib.figure import Figure
        from matplotlib.backends.backend_agg import FigureCanvasAgg
        fg=Figure(figsize=(16,2),dpi=100);cv=FigureCanvasAgg(fg);fg.text(.5,.5,s,fontsize=sz*.72,ha='center',va='baseline',color='k');cv.draw();b=255-np.asarray(cv.buffer_rgba())[...,0];xs=np.where(b.any(0))[0];b=b[:,xs[0]-2:xs[-1]+3];b=np.ascontiguousarray(b);t=ctx.texture((b.shape[1],b.shape[0]),1,b.tobytes(),alignment=1);t.filter=(moderngl.LINEAR,)*2;_eq[k]=t
    t=_eq[k];w=t.width;EQS.append((t,x-(w/2 if anc=='m' else 0 if anc=='l' else w),y-t.height/2,col,a));return w
def eqflush(fa):
    out.use();add()
    for t,x,y,col,a in EQS:
        tb.write(np.array([x,y,0,0,x+t.width,y,1,0,x,y+t.height,0,1,x+t.width,y+t.height,1,1],'f4').tobytes());t.use(0);EQP['s']=0;EQP['c']=tuple(col)+(float(min(a,1)*fa),);EQV.render(moderngl.TRIANGLE_STRIP,4)
    EQS.clear()
# --------- plates (Blender renders, linear)
_P={}
def plate(n):
    if n not in _P:
        a=np.load(f'a/{n}.npy');h,w,c=a.shape;_P[n]=tex(w,h,c,'f2',np.ascontiguousarray(a[::-1]).tobytes())
    return _P[n]
PLS=Pass('uniform sampler2D a,b,c;uniform vec3 wa,wb,wc;uniform vec3 v;void main(){vec2 q=(uv-.5)/v.z+v.xy;o=vec4(texture(a,q).rgb*wa+texture(b,q).rgb*wb+texture(c,q).rgb*wc,1);}')
def plates(names,ws,v=(.5,.5,1)):
    n=list(names)+[names[0]]*(3-len(names));w=[(q,)*3 if np.isscalar(q) else q for q in ws]+[(0,0,0)]*(3-len(ws));ctx.disable(moderngl.BLEND);PLS(fb,a=plate(n[0]),b=plate(n[1]),c=plate(n[2]),wa=w[0],wb=w[1],wc=w[2],v=v);fb.use();add()
def pv(p,v): p=np.asarray(p,float);return np.stack([((p[...,0]-v[0])*v[2]+.5)*1920,((p[...,1]-(1-v[1]))*v[2]+.5)*1080],-1)
def view(cx,cy,z): m=.5/z;return (min(max(cx,m),1-m),1-min(max(cy,m),1-m),z)  # centre in image coords (y down)
def bolt(p0,p1,seed,col,w=2.,j=.16,n=26):
    r=np.random.default_rng(seed);p0,p1=np.asarray(p0,float),np.asarray(p1,float);d=p1-p0;L=np.linalg.norm(d)+1e-6;u=np.array([-d[1],d[0]])/L;x=np.linspace(0,1,n);o=np.cumsum(r.normal(size=n));o-=o[0]+(o[-1]-o[0])*x;o/=abs(o).max()+1e-6;P=p0+d*x[:,None]+u*(o*j*L)[:,None];line(P,col,w)
FLP=Pass('''uniform vec2 c;uniform float s,t,a;void main(){vec2 p=vec2(gl_FragCoord.x-c.x,gl_FragCoord.y-(1080.-c.y))/s;if(abs(p.x)>1.2||p.y<-.6||p.y>1.8)discard;float x=p.x-.035*sin(t*5.1+p.y*3.)*p.y-.02*sin(t*9.3+p.y*6.)*p.y;float H=1.*(1.+.05*sin(t*7.)+.04*sin(t*11.7+1.));float u=clamp(p.y/H,0.,1.);float w=.17*pow(max(u,0.)+.03,.42)*pow(1.-u,.75)*1.75;float k=(p.y>-.02&&p.y<H?1.:0.)*smoothstep(1.,.25,abs(x)/max(w,.001));
 vec3 f=mix(vec3(3.4,1.9,.75),vec3(2.6,.95,.18),smoothstep(.45,1.,u))*mix(.35,1.,smoothstep(.05,.35,u))+vec3(.05,.16,.7)*smoothstep(.22,.0,u);o=vec4(f*k*1.3+vec3(1.,.42,.10)*.16*exp(-dot(vec2(x,p.y-.4),vec2(x,p.y-.4))*3.),.7*k)*a;}''')
def flick(t): return .93+.045*np.sin(t*8.3)+.03*np.sin(t*13.7+2)+.02*np.sin(t*21+1)
def clear(c=(0,0,0)): fb.use();ctx.clear(*c,0);add()
