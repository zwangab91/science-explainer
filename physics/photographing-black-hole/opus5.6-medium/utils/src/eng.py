import numpy as np,moderngl,json
from PIL import Image,ImageDraw,ImageFont
W,H=1920,1080
ctx=moderngl.create_context(standalone=True,backend='egl')
VS='#version 330\nin vec2 p;out vec2 uv;void main(){uv=p*.5+.5;gl_Position=vec4(p,0,1);}'
quad=ctx.buffer(np.array([-1,-1,3,-1,-1,3],'f4').tobytes())
def tex(w,h,c=4,dt='f2',data=None,rep=False):
    t=ctx.texture((w,h),c,data=data,dtype=dt);t.filter=(moderngl.LINEAR,)*2;t.repeat_x=t.repeat_y=rep;return t
class Pass:
    def __init__(s,fs):
        s.p=ctx.program(vertex_shader=VS,fragment_shader='#version 330\nin vec2 uv;out vec4 o;\n'+fs);s.v=ctx.vertex_array(s.p,[(quad,'2f','p')])
    def __call__(self,fbo,**k):
        s=self
        fbo.use();i=0
        for n,v in k.items():
            if n not in s.p: continue
            if hasattr(v,'use'): v.use(i);s.p[n]=i;i+=1
            else: s.p[n]=v if np.isscalar(v) else tuple(np.asarray(v,'f4').T.ravel())
        s.v.render(moderngl.TRIANGLES,3)
hdr=tex(W,H);fb=ctx.framebuffer([hdr])
out_t=ctx.texture((W,H),3);out=ctx.framebuffer([out_t])
BL=[];w,h=W,H
for i in range(6):
    w,h=max(w//2,1),max(h//2,1);a=tex(w,h);b=tex(w,h);BL.append((a,ctx.framebuffer([a]),b,ctx.framebuffer([b])))
down=Pass('uniform sampler2D s;uniform vec2 px;void main(){vec4 c=vec4(0);for(int i=0;i<4;i++){vec2 d=vec2(i%2,i/2)*2.-1.;c+=min(texture(s,uv+d*px),vec4(40));}o=c/4.;}')
blur=Pass('''uniform sampler2D s,lo;uniform vec2 px;uniform float k;void main(){vec4 c=texture(s,uv)*.25;
for(int i=0;i<4;i++){float a=float(i)*1.5708;c+=texture(s,uv+vec2(cos(a),sin(a))*px*1.6)*.125;c+=texture(s,uv+vec2(cos(a+.785),sin(a+.785))*px*2.2)*.0625;}
o=c+k*texture(lo,uv);}''')
comp=Pass('''uniform sampler2D s,b;uniform float seed,expo,fade,bk;
float h(vec2 p){vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}
vec3 aces(vec3 x){return clamp((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),0.,1.);}
void main(){vec3 c=texture(s,uv).rgb+texture(b,uv).rgb*bk;vec2 q=uv-.5;c+=vec3(.0035,.005,.0095)*(1.3-length(q));c*=expo*(1.-.75*dot(q,q));
c=pow(aces(c*.9),vec3(1./2.2));c+=(h(gl_FragCoord.xy+seed*37.)+h(gl_FragCoord.yx+seed*91.)-1.)*.014;o=vec4(c*fade,1);}''')
def finish(seed=0,expo=1,fade=1,bk=.085):
    ctx.disable(moderngl.BLEND);src=hdr
    for a,fa,b,fb_ in BL: down(fa,s=src,px=(.5/a.width,.5/a.height));src=a
    lo=BL[-1][0]
    for i in range(len(BL)-1,-1,-1):
        a,fa,b,fb_=BL[i];blur(fb_,s=a,lo=lo,px=(1/a.width,1/a.height),k=0. if i==len(BL)-1 else 1.1);lo=b
    comp(out,s=hdr,b=lo,seed=float(seed%997),expo=float(expo),fade=float(fade),bk=float(bk))
def add(): ctx.enable(moderngl.BLEND);ctx.blend_equation=moderngl.FUNC_ADD;ctx.blend_func=(moderngl.ONE,moderngl.ONE_MINUS_SRC_ALPHA)
# ---------- 2-D pixel-space primitives (premultiplied; alpha 0 = additive). y down
SP=ctx.program(vertex_shader='''#version 330
in vec2 p;in vec4 c;in vec2 e;out vec4 C;out vec2 E;void main(){C=c;E=e;gl_Position=vec4(p.x/960.-1.,1.-p.y/540.,0,1);}''',
 fragment_shader='''#version 330
in vec4 C;in vec2 E;out vec4 o;uniform int mode;void main(){float f=1.;if(mode==1){float d=abs(E.x)*E.y;f=clamp(E.y-d+.0,0.,1.)*.0+smoothstep(E.y,E.y-1.2,d);}else if(mode==2){float r=length(E);f=exp(-r*r*4.5)*step(r,1.);}else if(mode==4){f=exp(-.5*dot(E,E));}else if(mode==3){f=smoothstep(1.,.9,length(E));}o=C*f;}''')
vb=ctx.buffer(reserve=8<<20,dynamic=True);va=ctx.vertex_array(SP,[(vb,'2f 4f 2f','p','c','e')])
def raw(v,mode):
    v=np.asarray(v,'f4').reshape(-1,8);SP['mode']=mode
    for i in range(0,len(v),240000):
        q=v[i:i+240000];vb.orphan(8<<20);vb.write(q.tobytes());va.render(moderngl.TRIANGLES,len(q))
def _tri(A,B): # A,B (...,n,8) strips -> triangles
    a0,a1,b0,b1=A[...,:-1,:],A[...,1:,:],B[...,:-1,:],B[...,1:,:];return np.stack([a0,b0,a1,a1,b0,b1],-2).reshape(-1,8)
def line(xy,col,wd=2.,a=0.):
    """xy (...,n,2) px; col rgb or (...,n,3); wd half-width px"""
    xy=np.asarray(xy,float);d=np.gradient(xy,axis=-2);n=np.stack([-d[...,1],d[...,0]],-1);n/=np.linalg.norm(n,axis=-1,keepdims=True)+1e-9
    wd=np.broadcast_to(np.maximum(np.asarray(wd,float),.9),xy.shape[:-1])+.6;col=np.broadcast_to(np.asarray(col,float),xy.shape[:-1]+(3,));al=np.broadcast_to(np.asarray(a,float),xy.shape[:-1])[...,None]
    def s(k): return np.concatenate([xy+n*(k*wd)[...,None],col,al,np.full_like(al,k),wd[...,None]],-1)
    raw(_tri(s(-1.),s(1.)),1)
def fill(top,bot,col,a=1.):
    col=np.broadcast_to(np.asarray(col,float),top.shape[:-1]+(3,));al=np.broadcast_to(np.asarray(a,float),top.shape[:-1])[...,None];z=np.zeros(top.shape[:-1]+(2,))
    raw(_tri(np.concatenate([top,col,al,z],-1),np.concatenate([bot,col,al,z],-1)),0)
CQ=np.array([[-1,-1],[1,-1],[-1,1],[-1,1],[1,-1],[1,1]],float)
def dots(xy,r,col,mode=2,a=0.):
    xy=np.atleast_2d(np.asarray(xy,float));n=len(xy);r=np.broadcast_to(np.asarray(r,float),(n,));col=np.broadcast_to(np.asarray(col,float),(n,3));a=np.broadcast_to(np.asarray(a,float),(n,))
    v=np.zeros((n,6,8));v[...,:2]=xy[:,None]+CQ*r[:,None,None];v[...,2:5]=col[:,None];v[...,5]=a[:,None];v[...,6:]=CQ;raw(v,mode)
def blob(x,y,sx,sy,col,a=0.):
    v=np.zeros((6,8));v[:,0]=x+CQ[:,0]*sx*4;v[:,1]=y+CQ[:,1]*sy*4;v[:,2:5]=col;v[:,5]=a;v[:,6:]=CQ*4;raw(v,4)
def arrow(p,d,col,wd=3.,head=16,a=0.):
    p=np.asarray(p,float);d=np.asarray(d,float);L=np.linalg.norm(d)
    if L<2: return
    u=d/L;hd=min(head,L*.6);n=np.array([-u[1],u[0]]);e=p+d;line(np.linspace(p,e-u*hd*.9,6),col,wd,a)
    v=np.zeros((3,8));v[:,:2]=[e,e-u*hd+n*hd*.55,e-u*hd-n*hd*.55];v[:,2:5]=col;v[:,5]=a;raw(v,0)
class Cam:
    def __init__(s,pos,tgt,fov=35,up=(0,1,0)):
        s.pos=np.array(pos,float);f=np.array(tgt,float)-s.pos;f/=np.linalg.norm(f);r=np.cross(f,up);r/=np.linalg.norm(r);s.R=np.array([r,np.cross(r,f),f]);s.f=540/np.tan(np.radians(fov/2))
    def __call__(s,P):
        q=(np.asarray(P,float)-s.pos)@s.R.T;z=np.maximum(q[...,2],.05);return np.stack([960+q[...,0]/z*s.f,540-q[...,1]/z*s.f],-1),z
    def px(s,z): return s.f/z
# ---------- text (drawn after tone mapping)
F=dict(i='inter-latin-400-normal',im='inter-latin-500-normal',ib='inter-latin-600-normal',c='cormorant-garamond-latin-500-normal',cb='cormorant-garamond-latin-600-normal',ci='cormorant-garamond-latin-500-italic',g='inter-greek-400-normal',x='inter-ext',d='dejavu')
_tc={}
TP=ctx.program(vertex_shader='#version 330\nin vec2 p;in vec2 t;out vec2 u;void main(){u=t;gl_Position=vec4(p.x/960.-1.,1.-p.y/540.,0,1);}',fragment_shader='#version 330\nin vec2 u;out vec4 o;uniform sampler2D s;uniform vec4 c;void main(){float a=texture(s,u).r;float g=texture(s,u).g;o=vec4(c.rgb*a*c.a,max(a,g*.55)*c.a);}')
tb=ctx.buffer(reserve=96,dynamic=True);ta=ctx.vertex_array(TP,[(tb,'2f 2f','p','t')])
QT=[]
def font(f,sz): return ImageFont.truetype(f'fonts/{F[f]}.ttf',sz)
def mktext(s,sz,f,tr):
    from PIL import ImageFilter
    ft=font(f,sz);sp=lambda c:'g' if 0x370<=ord(c)<0x400 else 'x' if c=='ħ' else 'd' if c=='≥' else ''
    fs=[font(sp(c),sz if sp(c)!='d' else int(sz*.85)) if sp(c) else ft for c in s];gf=ft if all(q is ft for q in fs) else None
    if tr: w=sum(q.getlength(c)+tr for q,c in zip(fs,s))-tr
    elif gf is ft: w=ft.getlength(s)
    else: w=sum(q.getlength(c) for q,c in zip(fs,s))
    m=int(sz*.6)+6;im=Image.new('L',(int(w)+2*m,int(sz*1.5)+2*m));d=ImageDraw.Draw(im);b=m+sz*1.05
    if not tr and gf is ft: d.text((m,b),s,font=ft,fill=255,anchor='ls')
    else:
        x=m
        for q,c in zip(fs,s): d.text((x,b),c,font=q,fill=255,anchor='ls');x+=q.getlength(c)+tr
    sh=im.filter(ImageFilter.GaussianBlur(sz*.16+2));a=np.stack([np.array(im),np.clip(np.array(sh)*1.6,0,255).astype('u1')],-1)
    t=ctx.texture(im.size,2,a.tobytes());t.filter=(moderngl.LINEAR,)*2;return t,w,m,b
def text(s,x,y,sz=30,f='i',col=(1,1,1),a=1.,anc='l',tr=0.):
    if a>.003: QT.append((s,x,y,sz,f,col,a,anc,tr))
def flush():
    out.use();add()
    for s,x,y,sz,f,col,a,anc,tr in QT:
        k=(s,sz,f,tr)
        if k not in _tc: _tc[k]=mktext(*k)
        t,w,m,b=_tc[k];x0=x-m-(0 if anc=='l' else w/2 if anc=='m' else w);y0=y-b;x1=x0+t.width;y1=y0+t.height
        tb.write(np.array([x0,y0,0,0,x1,y0,1,0,x0,y1,0,1,x1,y1,1,1],'f4').tobytes());t.use(0);TP['s']=0;TP['c']=tuple(col)+(float(min(a,1)),);ta.render(moderngl.TRIANGLE_STRIP,4)
    QT.clear()
def read(): return np.frombuffer(out.read(components=3,alignment=1),'u1').reshape(H,W,3)[::-1]
def ss(a,b,x): u=np.clip((x-a)/(b-a),0,1);return u*u*(3-2*u)
def win(t,a,b,i=.6,o=.6): return float(ss(a,a+i,t)*(1-ss(b-o,b,t)))
def kf(t,*k): # smooth keyframes (t,v)...
    ts=[q[0] for q in k];vs=[np.asarray(q[1],float) for q in k]
    if t<=ts[0]: return vs[0]
    for i in range(len(k)-1):
        if t<ts[i+1]: return vs[i]+(vs[i+1]-vs[i])*ss(ts[i],ts[i+1],t)
    return vs[-1]
CY=np.array([.16,.72,1.]);AM=np.array([1.,.50,.10]);GR=np.array([.05,1.,.22]);tCY=(.50,.86,1.);tAM=(1.,.74,.38);tW=(.93,.95,.98);tG=(.62,.67,.74)
_C=json.load(open('cues.json'));DUR=_C['dur'];C={}
for c in _C['cues']: C[(c['id'],c['i'])]=(c['t0'],c['t1'])
def q(id,i=0,e=0): return C[(id,i)][e]
# ---------- additions for this film
import cv2
FPS=24
_put=Pass('uniform sampler2D s;uniform vec3 k;void main(){vec2 u=vec2(uv.x,1.-uv.y);vec3 c=texture(s,u).rgb;o=vec4(c*k,1);}')
_bt={}
def bg(a,k=(1,1,1)):
    """full-frame linear image, a (H,W) or (H,W,3); added to hdr"""
    c=1 if a.ndim==2 else 3;t=_bt.get(c)
    if t is None: t=_bt[c]=tex(W,H,c,'f4');
    if c==1: t.swizzle='RRR1'
    t.write(np.ascontiguousarray(a,'f4').tobytes());add();ctx.blend_func=(moderngl.ONE,moderngl.ONE);_put(fb,s=t,k=np.array(k,float));add()
IP=ctx.program(vertex_shader='#version 330\nin vec2 p;in vec2 t;out vec2 u;void main(){u=t;gl_Position=vec4(p.x/960.-1.,1.-p.y/540.,0,1);}',fragment_shader='#version 330\nin vec2 u;out vec4 o;uniform sampler2D s;uniform float a;void main(){o=vec4(texture(s,u).rgb*a,a);}')
ib=ctx.buffer(reserve=96,dynamic=True);ia=ctx.vertex_array(IP,[(ib,'2f 2f','p','t')])
_x=np.linspace(0,8,8000);_y=np.clip(_x*.9*(2.51*_x*.9+.03)/(_x*.9*(2.43*_x*.9+.59)+.14),0,1)**(1/2.2);_m=np.searchsorted(_y,.985)
def lin(d): return np.interp(np.clip(d,0,.985),_y[:_m],_x[:_m])   # display value -> scene value (inverse tone map)
def hot(x): x=np.clip((np.clip(x,0,1)-.04)/.96,0,1)**1.18;return lin(np.stack([np.clip(2.1*x,0,1),np.clip(1.75*x-.36,0,1),np.clip(1.9*x-.95,0,1)],-1))
def pic(rgb,x,y,s,a=1.,h=None):
    """linear rgb (h,w,3) centred at x,y, width s px"""
    if a<=.002: return
    if h is None: h=s*rgb.shape[0]/rgb.shape[1]
    t=ctx.texture((rgb.shape[1],rgb.shape[0]),3,np.ascontiguousarray(rgb,'f4').tobytes(),dtype='f4');t.filter=(moderngl.LINEAR,)*2;x0,x1,y0,y1=x-s/2,x+s/2,y-h/2,y+h/2
    ib.write(np.array([x0,y0,0,0,x1,y0,1,0,x0,y1,0,1,x1,y1,1,1],'f4').tobytes());fb.use();add();t.use(0);IP['s']=0;IP['a']=float(a);ia.render(moderngl.TRIANGLE_STRIP,4);t.release()
def up(I,n): return np.maximum(cv2.resize(I.astype('f4'),(n,n),interpolation=cv2.INTER_CUBIC),0)
def frame_(x,y,s,a,col=(.35,.40,.5)): h=s/2;line(np.array([[x-h,y-h],[x+h,y-h]]),np.array(col)*a*.5,1.);line(np.array([[x-h,y+h],[x+h,y+h]]),np.array(col)*a*.5,1.);line(np.array([[x-h,y-h],[x-h,y+h]]),np.array(col)*a*.5,1.);line(np.array([[x+h,y-h],[x+h,y+h]]),np.array(col)*a*.5,1.)
def circ(x,y,r,col,wd=2.,dash=0,ph=0,ry=None,a0=0,a1=2*np.pi):
    ry=r if ry is None else ry
    if not dash: th=np.linspace(a0,a1,200);line(np.stack([x+r*np.cos(th),y+ry*np.sin(th)],1),col,wd);return
    th=(np.arange(dash)[:,None]+np.linspace(0,.55,8)[None])/dash*2*np.pi+ph;line(np.stack([x+r*np.cos(th),y+ry*np.sin(th)],-1),col,wd)
from PIL import Image as _I
_E=_I.open('cache/earth-blue-marble.jpg').convert('RGB');_et=ctx.texture(_E.size,3,_E.tobytes());_et.build_mipmaps();_et.filter=(moderngl.LINEAR_MIPMAP_LINEAR,moderngl.LINEAR);_et.repeat_x=True
_nk=_I.open('cache/night-sky.png').convert('RGB');_nt=ctx.texture(_nk.size,3,_nk.tobytes());_nt.filter=(moderngl.LINEAR,)*2;_nt.repeat_x=True
_gl=Pass('''uniform sampler2D s;uniform vec4 g;uniform vec2 ll;uniform float a;void main(){vec2 p=vec2(gl_FragCoord.x-g.x,gl_FragCoord.y-(1080.-g.y))/g.z;float r2=dot(p,p),r=sqrt(r2);
 float aa=1.5/g.z;vec3 c=vec3(0);float al=smoothstep(1.+aa,1.-aa,r);
 if(r<1.){float z=sqrt(1.-r2);float cl=cos(ll.y),sl=sin(ll.y);vec3 n=vec3(p.x,p.y*cl+z*sl,z*cl-p.y*sl);float lat=asin(clamp(n.y,-1.,1.)),lon=atan(n.x,n.z)+ll.x;
  vec2 t=vec2(lon/6.2831853+.5,.5-lat/3.14159265);vec2 dx=vec2(1./(6.283*g.z*max(z,.15)*max(cos(lat),.1)),1./(3.1416*g.z*max(z,.15)));vec3 e=pow(textureGrad(s,t,vec2(dx.x,0),vec2(0,dx.y)).rgb,vec3(2.2));
  vec3 L=normalize(vec3(-.55,.45,.72));float d=max(dot(vec3(p,z),L),0.);c=e*(.09+1.25*d)*g.w+vec3(.05,.13,.30)*pow(1.-z,3.)*(.3+d)*1.6*g.w;}
 float h=exp(-max(r-1.,0.)*26.)*step(1.,r);c=c*al+vec3(.03,.09,.22)*h*.55*g.w;o=vec4(c*a,al*a);}''')
def globe(x,y,r,lon,lat=0.,a=1.,bright=1.): add();_gl(fb,s=_et,g=np.array([x,y,r,bright],float),ll=np.radians([lon,lat]),a=float(a))
def site(lonlat,x,y,r,lon,lat):
    lo,la=np.radians(np.asarray(lonlat,float)).T;lo=lo-np.radians(lon);cl,sl=np.cos(np.radians(lat)),np.sin(np.radians(lat));X=np.cos(la)*np.sin(lo);Y=np.sin(la);Z=np.cos(la)*np.cos(lo);y2=Y*cl-Z*sl;z2=Y*sl+Z*cl
    return np.stack([x+r*X,y-r*y2],-1),z2
_sk=Pass('''uniform sampler2D s;uniform vec4 v;uniform float a;void main(){vec2 p=(gl_FragCoord.xy-vec2(960,540))/540.*v.z;vec3 d=normalize(vec3(p,1.));float c=cos(v.y),q=sin(v.y);d=vec3(d.x,d.y*c+d.z*q,d.z*c-d.y*q);vec2 t=vec2(atan(d.x,d.z)/6.2832+v.x,.5-asin(d.y)/3.14159);vec3 k=pow(textureLod(s,t,0.).rgb,vec3(1.9));o=vec4(k*a,0);}''')
def stars(a,u=.1,v=.3,z=.55): add();_sk(fb,s=_nt,v=np.array([u,v,z,0.]),a=float(a))
def clear(): fb.use();ctx.disable(moderngl.BLEND);fb.clear(0,0,0,1)
OR=np.array([1.,.40,.085])
