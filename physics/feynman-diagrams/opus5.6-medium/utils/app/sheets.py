from eng import *
from script import L as _L
import pickle
# ---- multisampled 3-D target with depth
_c=ctx.renderbuffer((W,H),4,samples=4,dtype='f2');_d=ctx.depth_renderbuffer((W,H),samples=4);ms=ctx.framebuffer([_c],_d)
class ZCam(Cam):
    def __init__(s,pos,tgt,fov=35,up=(0,0,1)):
        super().__init__(pos,tgt,fov,up)
def arr(a,layers_shape,mip=True):
    t=ctx.texture_array(layers_shape,1,a.tobytes());t.build_mipmaps();t.filter=(moderngl.LINEAR_MIPMAP_LINEAR,moderngl.LINEAR);t.anisotropy=8.;return t
_hi=np.load('cache/hi.npy');THI=arr(_hi[:, ::-1],(816,576,len(_hi)))
_lo=np.load('cache/lo.npy');n_=len(_lo);LN=-(-n_//64);_a=np.zeros((LN*64,144,208),'u1');_a[:n_]=_lo[:,::-1];_a=_a.reshape(LN,8,8,144,208).transpose(0,1,3,2,4).reshape(LN,1152,1664).copy();TLO=arr(_a,(1664,1152,LN));del _a,_lo,_hi
def T_(n): a=np.load(f'cache/{n}.npy').astype('f2');t=ctx.texture((2048,2048),3,a.tobytes(),dtype='f2');t.build_mipmaps();t.filter=(moderngl.LINEAR_MIPMAP_LINEAR,moderngl.LINEAR);t.anisotropy=8.;t.repeat_x=t.repeat_y=True;return t
WAL=T_('walnut');MAP=T_('maple')
LIT='''uniform vec4 lamp;uniform vec3 lcol,amb;uniform float mode;
vec3 lit(vec3 p){ if(mode<.5){vec3 d=lamp.xyz-p;float r2=dot(d,d);float c=d.z/sqrt(r2);return amb+lcol*pow(c,2.2)*lamp.w*lamp.w/r2;}
 float s=0.;for(int i=-2;i<=2;i++)for(int j=0;j<2;j++){vec3 d=vec3(float(i)*6.,float(j)*8.-4.,8.)-p;float r2=dot(d,d);s+=d.z*d.z/(r2*r2);}return amb+lcol*s*16.;}
'''
GR=ctx.program(vertex_shader='#version 330\nin vec2 p;uniform mat4 M;uniform float ext;out vec3 w;void main(){w=vec3(p*ext,0);gl_Position=M*vec4(w,1);}',fragment_shader='#version 330\nin vec3 w;out vec4 o;uniform sampler2D s;uniform vec3 cp;uniform float ts;'+LIT+'''
float ln(float d,float k){float a=fwidth(d);return smoothstep(k+a,k-a*.2,abs(d))*min(1.,k/a*1.0+.25);}
float bx(vec2 p,vec2 c,vec2 h){vec2 q=abs(p-c)-h;return max(q.x,q.y);}
void main(){vec3 c=texture(s,w.xy/ts).rgb;vec3 V=normalize(cp-w);vec3 sp=vec3(0);
 if(mode>.5){float out_=bx(w.xy,vec2(0),vec2(14.,7.5));vec3 wh=vec3(.72);
  float ax=abs(w.x);vec2 q=vec2(14.-ax,w.y);  // distance from baseline
  if(out_>0.)c=mix(c*.8,vec3(.030,.055,.13),smoothstep(0.,.02,out_)*step(out_,2.0));
  float kx=bx(vec2(q.x,q.y),vec2(2.9,0),vec2(2.9,2.45));if(kx<0.)c=mix(c,vec3(.035,.065,.15),.92);
  float l=ln(out_,.03);l=max(l,ln(w.x,.025)*step(abs(w.y),7.5));l=max(l,ln(length(w.xy)-1.8,.025));l=max(l,ln(kx,.025));
  l=max(l,ln(length(q-vec2(5.8,0))-1.8,.025)*step(5.8,q.x));
  l=max(l,ln(length(q-vec2(1.575,0))-6.75,.025)*step(2.99,q.x)*step(0.,q.x));l=max(l,ln(abs(q.y)-6.6,.025)*step(q.x,2.99)*step(0.,q.x));
  c=mix(c,wh,l);
  vec3 R=reflect(-V,vec3(0,0,1));for(int i=-2;i<=2;i++)for(int j=0;j<2;j++){vec3 L=vec3(float(i)*6.,float(j)*8.-4.,8.)-w;float t=L.z/R.z;vec2 h=R.xy*t-L.xy;sp+=vec3(1.,.93,.8)*exp(-dot(h*h,vec2(.35,.9)))*(.05+.6*pow(1.-V.z,4.))*1.6;}
  float f=exp(-max(length(w.xy*vec2(.6,1.))-9.,0.)*.22);c*=f;sp*=f;
 } else {vec3 L=normalize(lamp.xyz-w);vec3 hh=normalize(L+V);sp=lcol*pow(max(hh.z,0.),60.)*.10*lamp.w*lamp.w/dot(lamp.xyz-w,lamp.xyz-w);}
 o=vec4(c*lit(w)+sp,1);}''')
_g=ctx.buffer(np.array([-1,-1,1,-1,-1,1,1,1],'f4').tobytes());GV=ctx.vertex_array(GR,[(_g,'2f','p')])
SVS='''#version 330
in vec2 p;in vec3 c;in vec4 q;in vec4 d; // centre; yaw,tiltx,tilty,id ; hiflag,glow,alpha,scale
uniform mat4 M;uniform vec2 dim;uniform float shadow;out vec3 w;out vec2 u;flat out vec4 D;flat out float I;out vec3 n;out vec2 e;
void main(){float k=shadow>.5?(1.12+c.z*5.):1.;vec2 a=p*dim*.5*d.w;float S=min(c.z*.9,.6*dim.x);if(shadow>.5)a+=sign(p)*(.0035+S*.55);
 vec3 v=vec3(a,0);float cx=cos(q.y),sx=sin(q.y),cy=cos(q.z),sy=sin(q.z),cz=cos(q.x),sz=sin(q.x);
 mat3 R=mat3(cz,sz,0,-sz,cz,0,0,0,1)*mat3(1,0,0,0,cx,sx,0,-sx,cx)*mat3(cy,0,-sy,0,1,0,sy,0,cy);
 w=R*v+c;n=R*vec3(0,0,1);if(shadow>.5){w.xy+=vec2(.25,-.3)*c.z;w.z=.0004;}
 u=p*.5+.5;e=(dim*.5*d.w+.0035+S*.55)/(dim*.5*d.w);D=d;I=q.w;gl_Position=M*vec4(w,1);}'''
SHP=ctx.program(vertex_shader=SVS,fragment_shader='#version 330\nin vec3 w;in vec2 u;flat in vec4 D;flat in float I;in vec3 n;in vec2 e;out vec4 o;uniform sampler2DArray hi,lo;uniform vec2 dim;uniform vec3 cp;uniform float inkk;'+LIT+'''
float h1(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233)))*43758.5453);}
void main(){float a;if(D.x>.5)a=texture(hi,vec3(u,I)).r;else if(D.x<-.5)a=0.;else{float l=floor(I/64.);float k=I-l*64.;vec2 g=vec2(mod(k,8.),floor(k/8.));vec2 uu=clamp(u,.01,.99);a=textureGrad(lo,vec3((g+uu)/8.,l),dFdx(u)/8.,dFdy(u)/8.).r;}
 a=clamp(a*inkk,0.,1.);float r=h1(vec2(I,3.));vec3 pap=vec3(.80,.755,.655)*(.93+.10*r);
 float edge=min(min(u.x,1.-u.x)*dim.x,min(u.y,1.-u.y)*dim.y);pap*=.86+.14*smoothstep(0.,.0022+fwidth(u.x)*dim.x*.8,edge);
 vec3 N=normalize(n);if(N.z<0.)N=-N;vec3 c=mix(pap,vec3(.014,.018,.05),a*.95)*lit(w)*(.35+.65*N.z);o=vec4(c*(1.+D.y)*D.z,D.z);}''')
SHS=ctx.program(vertex_shader=SVS.replace('v=vec3(a,0)','v=vec3(a,0)'),fragment_shader='''#version 330
in vec3 w;in vec2 u;flat in vec4 D;in vec2 e;out vec4 o;uniform float sk;void main(){vec2 q=abs(u*2.-1.)*e;vec2 m=(1.-smoothstep(vec2(1.)-(e-1.),e,q));o=vec4(0,0,0,m.x*m.y*sk*D.z);}''')
MAXN=13000;_iv=ctx.buffer(reserve=MAXN*44,dynamic=True)
SV=ctx.vertex_array(SHP,[(_g,'2f','p'),(_iv,'3f 4f 4f/i','c','q','d')]);SS=ctx.vertex_array(SHS,[(_g,'2f','p'),(_iv,'3f 4f 4f/i','c','q','d')])
def setu(p,**k):
    for n,v in k.items():
        if n in p: p[n]=float(v) if np.isscalar(v) else tuple(np.asarray(v,'f4').ravel())
def Mx(cam,near=.02,far=120.):
    f=cam.f;R=cam.R;V=np.eye(4);V[0,:3]=R[0];V[1,:3]=R[1];V[2,:3]=R[2];V[:3,3]=-R@cam.pos
    P=np.zeros((4,4));P[0,0]=f/960;P[1,1]=f/540;P[2,2]=(far+near)/(far-near);P[2,3]=-2*far*near/(far-near);P[3,2]=1;return (P@V).T
DIM=(.21,.148)
def scene(cam,ground='desk',C=None,Q=None,D=None,lamp=(.0,.25,.75,.75),lcol=(.98,.76,.50),amb=(.040,.048,.072),dim=DIM,g=1.,hoops=False,sk=.62,near=.02):
    M=Mx(cam,near);court=ground=='court';lc=np.array(lcol)*g;am=np.array(amb)*g
    ms.use();ms.clear(0,0,0,1,depth=1.);ctx.enable(moderngl.DEPTH_TEST);ctx.disable(moderngl.BLEND);ctx.disable(moderngl.CULL_FACE)
    com=dict(M=M,lamp=lamp,lcol=lc,amb=am,mode=1. if court else 0.,cp=cam.pos,dim=dim)
    setu(GR,**com,ext=40. if court else 9.,ts=2.07 if court else 1.3);(MAP if court else WAL).use(0);GR['s']=0
    ms.depth_mask=True;GV.render(moderngl.TRIANGLE_STRIP)
    if C is not None and len(C):
        n=len(C);_iv.orphan(MAXN*44);_iv.write(np.concatenate([C,Q,D],1).astype('f4').tobytes())
        ctx.enable(moderngl.BLEND);ctx.blend_func=(moderngl.ONE,moderngl.ONE_MINUS_SRC_ALPHA);setu(SHS,**com,shadow=1.,sk=sk);ms.depth_mask=False;ctx.depth_func='<=';SS.render(moderngl.TRIANGLE_STRIP,4,instances=n);ms.depth_mask=True
        setu(SHP,**com,shadow=0.,inkk=1.);THI.use(1);TLO.use(2);SHP['hi']=1;SHP['lo']=2;SV.render(moderngl.TRIANGLE_STRIP,4,instances=n)
    if hoops: hoop(M,g)
    ctx.disable(moderngl.DEPTH_TEST);ctx.copy_framebuffer(fb,ms);fb.use();add()
# ---- simple solid geometry for the two baskets
HP_=ctx.program(vertex_shader='#version 330\nin vec3 p;in vec3 n;in vec3 c;uniform mat4 M;out vec3 N;out vec3 C;void main(){N=n;C=c;gl_Position=M*vec4(p,1);}',fragment_shader='#version 330\nin vec3 N;in vec3 C;out vec4 o;uniform float g;void main(){float l=.18+.8*max(normalize(N).z,0.)+.25*abs(N.x)+.15*abs(N.y);o=vec4(C*l*g,1);}')
def _box(c,d,col):
    v=[]
    for ax in range(3):
        for s in(-1,1):
            u,w=(ax+1)%3,(ax+2)%3
            for a,b in((-1,-1),(1,-1),(-1,1),(-1,1),(1,-1),(1,1)):
                p=[0]*3;p[ax]=s;p[u]=a;p[w]=b;n=[0]*3;n[ax]=s;v.append([c[i]+p[i]*d[i]/2 for i in range(3)]+n+list(col))
    return v
_v=[]
for s in(-1,1):
    _v+=_box((s*15.6,0,1.5),(.22,.22,3.),(.05,.07,.12))+_box((s*14.3,0,3.35),(2.6,.12,.12),(.05,.07,.12))+_box((s*12.8,0,3.42),(.05,1.8,1.05),(.75,.78,.8))+_box((s*12.76,0,3.2),(.05,.6,.04),(.6,.1,.03))+_box((s*12.76,0,3.62),(.05,.6,.04),(.6,.1,.03))
    for i in range(24):
        a=i*np.pi/12;_v+=_box((s*(12.43)+.225*np.cos(a),.225*np.sin(a),3.05),(.045,.045,.03),(1.1,.22,.04))
_hb=ctx.buffer(np.array(_v,'f4').tobytes());HV=ctx.vertex_array(HP_,[(_hb,'3f 3f 3f','p','n','c')])
def hoop(M,g): setu(HP_,M=M,g=1.1*g);HV.render(moderngl.TRIANGLES)
