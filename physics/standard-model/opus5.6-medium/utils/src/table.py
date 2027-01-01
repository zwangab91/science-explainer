import numpy as np
from eng import *
def _t(n,mip=True):
    a=np.load(f'cache/{n}.npy');t=ctx.texture((a.shape[1],a.shape[0]),4,a.tobytes(),dtype='f2');t.build_mipmaps();t.filter=(moderngl.LINEAR_MIPMAP_LINEAR,moderngl.LINEAR);return t
WD,TOP,LIN=_t('wood'),_t('top'),_t('lid');TOP.repeat_x=TOP.repeat_y=LIN.repeat_x=LIN.repeat_y=False
TB=Pass(open('table.glsl').read())
CX=[-10.4,-6.2,-2.0,3.6,9.7];RZ=[-6.7,-2.72,1.26,5.24];SY=5.6;MR=1.25
#      A colour, glow, B colour, blades, clearness of core (density)
def K(a,g,b,n,cl): return dict(a=a,g=g,b=b,n=n,cl=cl)
COR,BLU,AMB=(1.,.13,.05),(.04,.20,1.),(1.,.62,.05)
KIND=dict(up=K(COR,.10,(1.,.55,.30),3,1.),down=K(BLU,.10,(.35,.80,1.),3,1.),e=K(AMB,.14,(1.,.92,.45),3,1.),nue=K((.55,.78,.80),.02,(.9,1.,1.),2,.16),
 charm=K((.70,.05,.03),.03,(1.,.42,.22),5,1.6),strange=K((.03,.10,.60),.03,(.28,.60,1.),5,1.6),mu=K((.72,.38,.02),.04,(1.,.80,.30),5,1.6),num=K((.50,.75,.78),.01,(.85,1.,1.),4,.16),
 top=K((.42,.015,.012),.02,(.95,.34,.18),8,2.6),bottom=K((.015,.04,.36),.02,(.22,.45,.95),8,2.6),tau=K((.45,.20,.01),.02,(.95,.66,.20),8,2.6),nut=K((.45,.72,.76),.01,(.8,1.,1.),7,.16),
 g=K((.02,.75,.22),.14,(.55,1.,.45),4,1.),ph=K((1.,.93,.72),0.50,(1.,.97,.86),6,3.),W=K((.60,.06,.95),.16,(.95,.55,1.),3,1.),Z=K((.95,.06,.50),.12,(1.,.60,.80),3,1.),H=K((.62,.72,1.),.05,(1.,.78,.90),7,1.4))
SLOT={k:(c,r) for c,col in enumerate([['up','down','e','nue'],['charm','strange','mu','num'],['top','bottom','tau','nut'],['g','ph','W','Z']]) for r,k in enumerate(col)}
def slot(k): return np.array([9.7,SY,-.1]) if k=='H' else np.array([CX[SLOT[k][0]],SY,RZ[SLOT[k][1]]])
rg=np.random.default_rng(3);TILT={k:rg.normal(size=3)*[1,.55,1]+[0,.35,0] for k in KIND}
def look(pos,tgt,roll=0):
    z=np.array(pos,float)-np.array(tgt,float);z/=np.linalg.norm(z);x=np.cross([0,1,0],z);x/=np.linalg.norm(x);y=np.cross(z,x)
    if roll: x,y=x*np.cos(roll)+y*np.sin(roll),y*np.cos(roll)-x*np.sin(roll)
    return np.stack([x,y,z],1)
acc=tex(W,H,4,'f4');accf=ctx.framebuffer([acc]);one=tex(W,H,4,'f4');onef=ctx.framebuffer([one])
cp=Pass('uniform sampler2D s;uniform float k;void main(){vec4 a=texture(s,uv);o=vec4(min(a.rgb,vec3(30.))*k,a.a*k);}')
DOF=Pass('''uniform sampler2D s;uniform float zf,ap,mx;float ign(vec2 p){return fract(52.9829189*fract(dot(p,vec2(.06711056,.00583715))));}
float coc(float z){return clamp(ap*abs(1.-zf/z),0.,mx);}
void main(){vec4 c=texture(s,uv);float r0=coc(c.a);vec3 a=c.rgb;float w=1.;float R=max(r0,.0);float rm=max(R,mx*.0);
 for(int i=0;i<12;i++)rm=max(rm,0.);
 if(ap<.01){o=vec4(c.rgb,1);return;}
 float S=mx;for(int i=0;i<36;i++){float f=sqrt((float(i)+.5)/36.);float t=float(i)*2.39996;vec2 d=vec2(cos(t),sin(t))*f;float rr=max(R,min(S*.35,S));vec4 q=texture(s,uv+d*rr/vec2(1920,1080));float rq=coc(q.a);float rad=f*rr;float k=smoothstep(rad-1.,rad+1.,q.a>c.a?min(rq,R):rq);k/=max(rq*rq,1.);float k0=1./max(R*R,1.);a+=q.rgb*k/k0*.999;w+=k/k0;}
 o=vec4(a/w,1);}''')
U0=dict(lid=1.85,drw=0.,apv=1.,key=1.,amb0=1.,AP=(-20.6,3.15,5.2),AR=0.)
def table(pos,tgt,fov=30,ms=(),time=0,aa=2,ap=0.,zf=None,mx=16.,roll=0,**k):
    """ms: list of (kind,pos,r) ; leaves linear picture in hdr"""
    u=dict(U0);u.update(k);Rm=look(pos,tgt,roll);F_=1/np.tan(np.radians(fov/2));ms=list(ms)[:20];n=len(ms)
    a=np.zeros((20,4),'f4');b=a.copy();c=a.copy();d=a.copy();d[:,1]=1
    for i,m in enumerate(ms):
        kd=KIND[m[0]] if isinstance(m[0],str) else m[0];a[i]=[*m[1],m[2]];b[i]=[*kd['a'],kd['g']*(m[3] if len(m)>3 else 1)];c[i]=[*kd['b'],kd['n']];d[i]=[*(TILT.get(m[0],(0,1,.3)) if isinstance(m[0],str) else (0.2,1,.3)),kd['cl']]
    p=TB.p
    for nme,v in(('mp',a),('ma',b),('mb',c),('mc',d)):
        if nme in p: p[nme].write(v.tobytes())
    ctx.disable(moderngl.BLEND);J=[(0,0)] if aa==1 else [(-.25,-.25),(.25,.25)] if aa==2 else [(-.375,-.125),(.125,-.375),(.375,.125),(-.125,.375)]
    p['nm']=n;accf.use();accf.clear()
    for j in J:
        TB(onef,C=tuple(map(float,pos)),R=Rm.T if False else Rm,F=float(F_),jit=j,wd=WD,top=TOP,lin=LIN,**{q:(tuple(map(float,v)) if hasattr(v,'__len__') else float(v)) for q,v in u.items()})
        accf.use();ctx.enable(moderngl.BLEND);ctx.blend_func=(moderngl.ONE,moderngl.ONE);cp(accf,s=one,k=1./len(J));ctx.disable(moderngl.BLEND)
    zf=zf or np.linalg.norm(np.array(pos,float)-tgt);DOF(fb,s=acc,zf=float(zf),ap=float(ap),mx=float(mx))
    return Proj(pos,Rm,F_)
class Proj:
    def __init__(s,pos,R,F): s.p=np.array(pos,float);s.R=R;s.F=F
    def __call__(s,P): q=(np.asarray(P,float)-s.p)@s.R;z=np.maximum(-q[...,2],.05);return np.stack([960+q[...,0]/z*s.F*540,540-q[...,1]/z*s.F*540],-1),z
