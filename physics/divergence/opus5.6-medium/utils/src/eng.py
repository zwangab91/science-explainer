import moderngl, numpy as np, os, sys
HERE=os.path.dirname(os.path.abspath(__file__))+'/'
from PIL import Image, ImageDraw, ImageFont
W=int(os.environ.get('RW',1920)); H=int(os.environ.get('RH',1080)); SS=H/1080
ctx=moderngl.create_context(standalone=True,backend='egl')
V=lambda *a:np.array(a,dtype='f8')
def norm(a): a=np.asarray(a,'f8'); return a/np.maximum(np.linalg.norm(a,axis=-1,keepdims=True),1e-12)
def ease(t,a,b):
    x=np.clip((t-a)/max(b-a,1e-6),0,1); return x*x*x*(x*(6*x-15)+10)
def lin(t,a,b): return float(np.clip((t-a)/max(b-a,1e-6),0,1))
def win(t,a,b,f=.5): return float(ease(t,a,a+f)*(1-ease(t,b-f,b)))
def mix(a,b,x): return np.asarray(a)*(1-x)+np.asarray(b)*x
def lookat(eye,at,up=(0,0,1)):
    f=norm(np.asarray(at)-eye); s=norm(np.cross(f,up)); u=np.cross(s,f)
    M=np.eye(4); M[0,:3]=s;M[1,:3]=u;M[2,:3]=-f; M[:3,3]=-M[:3,:3]@np.asarray(eye); return M
def persp(fov,asp,n,f):
    y=1/np.tan(np.radians(fov)/2); return np.array([[y/asp,0,0,0],[0,y,0,0],[0,0,(f+n)/(n-f),2*f*n/(n-f)],[0,0,-1,0]])
def ortho(r,n,f): return np.array([[1/r,0,0,0],[0,1/r,0,0],[0,0,-2/(f-n),-(f+n)/(f-n)],[0,0,0,1]])
class Cam:
    def __init__(s,eye,at,fov=35,near=.1,far=200,asp=None):
        s.eye=np.asarray(eye,'f8'); s.at=np.asarray(at,'f8'); s.V=lookat(s.eye,s.at); s.fov=fov
        s.P=persp(fov,asp or W/H,near,far); s.VP=s.P@s.V
    def proj(s,p):
        q=s.VP@np.append(p,1); return (q[0]/q[3]*.5+.5, .5-q[1]/q[3]*.5, q[3])
b=lambda M:np.asarray(M,'f4').T.tobytes()

# ---------- shaders
COMMON='''#version 330
uniform vec3 eye; uniform vec3 skyLo,skyHi,sunDir,sunCol; uniform float stars; uniform float fogD,fogH; uniform vec3 fogC; uniform float time;
uniform vec3 lampP,lampC; uniform float lampR;
float h13(vec3 p){p=fract(p*.1031);p+=dot(p,p.zyx+31.32);return fract((p.x+p.y)*p.z);}
float h12(vec2 p){vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}
uniform float wat; uniform vec3 absb, scat;
float caus1(vec2 p,float t){ vec2 i=p; float c=0.; for(int n=0;n<4;n++){ float q=t*(1.-3.5/float(n+1)); i=p+vec2(cos(q-i.x)+sin(q+i.y),sin(q-i.y)+cos(q+i.x)); c+=1./length(vec2(p.x/(sin(i.x+q)/.005),p.y/(cos(i.y+q)/.005))); } c/=4.; c=1.17-pow(c,1.4); return pow(abs(c),8.); }
float caus(vec3 p){ vec2 q=(p.xy-sunDir.xy/sunDir.z*p.z)*.95; q=mat2(.8,.6,-.6,.8)*q+.25*sin(q.yx*.9+time*.3); return min(caus1(mod(q,6.2832)-250.,time*.55+23.),4.); }
vec3 sky(vec3 d,float rough){
  if(wat>.5){ return mix(scat*.35,scat*2.6,smoothstep(-.5,.9,d.z)); }
  float u=d.z; vec3 c=mix(skyLo,skyHi,smoothstep(-.05-rough*.5,.55+rough*.3,u)); c*=mix(1.,.45,smoothstep(0.,-.6,u));
  float s=max(dot(d,sunDir),0.); float e=mix(900.,6.,sqrt(rough)); c+=sunCol*(pow(s,e)*mix(1.6,.25,sqrt(rough))+pow(s,8.)*.05);
  return c;}
vec3 fog(vec3 c,vec3 p){ if(wat>.5){ vec3 r=p-eye; float d=length(r); vec3 T=exp(-absb*d); return c*T+sky(r/d,1.)*(1.-T); } vec3 r=p-eye; float d=length(r); float k=fogD*d*exp(-max(p.z,0.)*fogH); float f=1.-exp(-k); vec3 fc=fogC+sunCol*.05*pow(max(dot(r/d,sunDir),0.),6.); return mix(c,fc,f);}
'''
SHADE='''
uniform sampler2D shadow; uniform mat4 SM; uniform float shK, shSoft;
float shad(vec3 p,vec3 n){ if(shK<=0.)return 1.; vec4 q=SM*vec4(p+n*.02,1); vec3 u=q.xyz*.5+.5; if(any(lessThan(u,vec3(0)))||any(greaterThan(u,vec3(1))))return 1.;
  float a=6.283*h12(gl_FragCoord.xy); float s=0.; for(int i=0;i<14;i++){ float r=sqrt((float(i)+.5)/14.)*shSoft; float t=a+float(i)*2.39996; float d=texture(shadow,u.xy+r*vec2(cos(t),sin(t))).r; s+=step(u.z-.0015,d);} return mix(1.,s/14.,shK);}
vec3 brdf(vec3 N,vec3 Vv,vec3 L,vec3 alb,float ro,float me){ vec3 Hh=normalize(L+Vv); float nl=max(dot(N,L),0.),nv=max(dot(N,Vv),1e-3),nh=max(dot(N,Hh),0.),vh=max(dot(Vv,Hh),0.);
  float a=ro*ro,a2=a*a; float D=a2/(3.1416*pow(nh*nh*(a2-1.)+1.,2.)); float k=(ro+1.)*(ro+1.)/8.; float G=nl/(nl*(1.-k)+k)*nv/(nv*(1.-k)+k);
  vec3 F0=mix(vec3(.04),alb,me); vec3 F=F0+(1.-F0)*pow(max(1.-vh,0.),5.); return ((1.-F)*(1.-me)*alb/3.1416+D*G*F/(4.*nl*nv+1e-3))*nl;}
vec3 lit(vec3 p,vec3 N,vec3 alb,float ro,float me,float sh,float ao){ vec3 Vv=normalize(eye-p);
  vec3 c=brdf(N,Vv,sunDir,alb,ro,me)*sunCol*3.1416*sh*(wat>.5?.42+1.25*caus(p):1.);
  vec3 amb=mix(skyLo,skyHi,N.z*.5+.5)*1.1+skyLo*.15; c+=amb*alb*(1.-me)*ao;
  vec3 R=reflect(-Vv,N); float fr=pow(clamp(1.-dot(N,Vv),0.,1.),5.); vec3 F=mix(vec3(.04),alb,me)+(1.-ro)*fr*.6; c+=sky(R,ro)*F*ao;
  vec3 l=lampP-p; float d2=dot(l,l); c+=brdf(N,Vv,normalize(l),alb,ro,me)*lampC*3.1416/(d2+.02)*smoothstep(lampR,lampR*.2,sqrt(d2)); return c;}
'''
FSQ='#version 330\nin vec2 p; out vec2 uv; void main(){uv=p*.5+.5; gl_Position=vec4(p,1.,1.);}'
quad=ctx.buffer(np.array([-1,-1,3,-1,-1,3],'f4'))
class Prog:
    def __init__(s,vs,fs): s.p=ctx.program(vertex_shader=vs,fragment_shader=fs)
    def set(s,**k):
        for n,v in k.items():
            if n in s.p:
                u=s.p[n]
                if isinstance(v,np.ndarray) and v.ndim==2: u.write(b(v))
                elif np.ndim(v)==0: u.value=v
                else: u.value=tuple(np.asarray(v,'f8').tolist())
        return s
def fsprog(fs): p=Prog(FSQ,fs); p.vao=ctx.vertex_array(p.p,[(quad,'2f','p')]); return p

# ---------- meshes
def lathe(prof,n=40):
    prof=np.array(prof,'f8'); a=np.linspace(0,2*np.pi,n+1); T=[]
    d=np.diff(prof,axis=0); nn=np.stack([d[:,1],-d[:,0]],1); nn/=np.maximum(np.linalg.norm(nn,axis=1,keepdims=True),1e-9)
    for i in range(len(prof)-1):
        for j in range(n):
            q=[]
            for (r,z),k in ((prof[i],j),(prof[i],j+1),(prof[i+1],j+1),(prof[i+1],j)):
                c,s=np.cos(a[k]),np.sin(a[k]); q.append([r*c,r*s,z,nn[i,0]*c,nn[i,0]*s,nn[i,1]])
            T+=[q[0],q[1],q[2],q[0],q[2],q[3]]
    return np.array(T,'f4')
def sphere(n=36,m=20):
    a=np.linspace(-np.pi/2,np.pi/2,m+1); M=lathe([(np.cos(x),np.sin(x)) for x in a],n); M[:,3:]=M[:,:3]; return M
def rbox(bev=.04):
    # beveled unit cube centred at 0
    T=[]; e=.5; i=.5-bev
    def quadf(P):
        P=[np.array(p,'f8') for p in P]; n=np.cross(P[1]-P[0],P[2]-P[0]); n/=np.linalg.norm(n); c=sum(P)/len(P)
        if n@c<0: n=-n; P=P[::-1]
        for k in range(1,len(P)-1):
            for p in (P[0],P[k],P[k+1]): T.append([*p,*n])
    for ax in range(3):
        o=[k for k in range(3) if k!=ax]
        for s in (-1,1):
            P=[]
            for u,v in((-1,-1),(1,-1),(1,1),(-1,1)):
                q=[0,0,0]; q[ax]=s*e; q[o[0]]=u*i; q[o[1]]=v*i; P.append(q)
            quadf(P)
        for u in(-1,1):
            for v in(-1,1):
                P=[]
                for (w,k) in((-1,0),(1,0),(1,1),(-1,1)):
                    q=[0,0,0]; q[ax]=w*i; q[o[0]]=u*(e if k==0 else i); q[o[1]]=v*(i if k==0 else e); P.append(q)
                quadf(P)
    for sx in(-1,1):
        for sy in(-1,1):
            for sz in(-1,1): quadf([(sx*e,sy*i,sz*i),(sx*i,sy*e,sz*i),(sx*i,sy*i,sz*e)])
    return np.array(T,'f4')
def torus(R,r,n=120,m=20):
    T=[]; P=np.zeros((n+1,m+1,6))
    A,B=np.meshgrid(np.linspace(0,2*np.pi,n+1),np.linspace(0,2*np.pi,m+1),indexing='ij')
    P[...,0]=(R+r*np.cos(B))*np.cos(A);P[...,1]=(R+r*np.cos(B))*np.sin(A);P[...,2]=r*np.sin(B);P[...,3]=np.cos(B)*np.cos(A);P[...,4]=np.cos(B)*np.sin(A);P[...,5]=np.sin(B)
    a,b_,c,d=P[:-1,:-1],P[1:,:-1],P[1:,1:],P[:-1,1:]
    return np.stack([a,b_,c,a,c,d],2).reshape(-1,6).astype('f4')
MVS=COMMON+'''
in vec3 p,n; in vec4 m0,m1,m2,m3,col; in vec4 mat; uniform mat4 VP; out vec3 P,N; flat out vec4 C; flat out vec4 M;
void main(){ mat4 m=mat4(m0,m1,m2,m3); P=(m*vec4(p,1)).xyz; mat3 q=mat3(m); vec3 s=vec3(dot(q[0],q[0]),dot(q[1],q[1]),dot(q[2],q[2])); N=q*(n/max(s,1e-9)); C=col; M=mat; gl_Position=VP*vec4(P,1);}'''
MFS=COMMON+SHADE+'''
in vec3 P,N; flat in vec4 C; flat in vec4 M; layout(location=0) out vec4 o; layout(location=1) out vec4 g;
void main(){ if(C.a<1.&&h12(gl_FragCoord.xy+.5)>C.a) discard; vec3 n=normalize(N); float sh=shad(P,n); vec3 c=lit(P,n,C.rgb,M.x,M.y,sh,1.)+C.rgb*M.z*(.55+.45*abs(dot(n,normalize(eye-P)))); c=mix(fog(c,P),c,M.w); o=vec4(c,1); g=vec4(1./gl_FragCoord.w,M.z>.3?1.:0.,0,1);}'''
meshP=Prog(MVS,MFS)
shP=Prog('#version 330\nin vec3 p; in vec4 m0,m1,m2,m3; uniform mat4 VP; void main(){gl_Position=VP*mat4(m0,m1,m2,m3)*vec4(p,1);}','#version 330\nvoid main(){}')
class Mesh:
    def __init__(s,v,cap=6000):
        s.n=len(v); s.vb=ctx.buffer(v.astype('f4')); s.ib=ctx.buffer(reserve=cap*96); s.cap=cap
        s.va=ctx.vertex_array(meshP.p,[(s.vb,'3f 3f','p','n'),(s.ib,'4f 4f 4f 4f 4f 4f/i','m0','m1','m2','m3','col','mat')])
        s.vs=ctx.vertex_array(shP.p,[(s.vb,'3f 12x','p'),(s.ib,'4f 4f 4f 4f 32x/i','m0','m1','m2','m3')])
CUBE=Mesh(rbox(.03)); CUBE2=Mesh(rbox(.012)); SPH=Mesh(sphere()); CYL=Mesh(lathe([(0,0),(1,0),(1,1),(0,1)],20)); CONE=Mesh(lathe([(0,0),(1,0),(0,1)],20))
def xf(pos=(0,0,0),scale=1,rot=None):
    M=np.eye(4); R=np.eye(3) if rot is None else rot; M[:3,:3]=R*np.broadcast_to(np.asarray(scale,'f8'),(3,)); M[:3,3]=pos; return M
def rotz(a): c,s=np.cos(a),np.sin(a); return np.array([[c,-s,0],[s,c,0],[0,0,1.]])
def rotx(a): c,s=np.cos(a),np.sin(a); return np.array([[1.,0,0],[0,c,-s],[0,s,c]])
def roty(a): c,s=np.cos(a),np.sin(a); return np.array([[c,0,s],[0,1.,0],[-s,0,c]])
def basis(d):
    d=norm(d); a=np.where(np.abs(d[...,2:3])>.95,V(1,0,0),V(0,0,1)); x=norm(np.cross(a,d)); y=np.cross(d,x); return np.stack([x,y,d],-1)
class Batch:
    """collects instances for a frame"""
    def __init__(s): s.d={}
    def add(s,mesh,M,col,alpha=1,rough=.5,metal=0,emit=0,nofog=0):
        M=np.asarray(M,'f8'); M=M[None] if M.ndim==2 else M; n=len(M); a=np.zeros((n,24),'f4')
        a[:,:16]=np.transpose(M,(0,2,1)).reshape(n,16); a[:,16:19]=col; a[:,19]=alpha; a[:,20]=rough;a[:,21]=metal;a[:,22]=emit;a[:,23]=nofog
        s.d.setdefault(mesh,[]).append(a)
    def arrows(s,P,D,r,col,**k):
        """P (n,3) tails, D (n,3) vectors, r shaft radius (n or scalar)"""
        P=np.atleast_2d(P);D=np.atleast_2d(D);L=np.linalg.norm(D,axis=1); ok=L>1e-3
        if not ok.any(): return
        P,D,L=P[ok],D[ok],L[ok]; r=np.broadcast_to(np.asarray(r,'f8'),ok.shape)[ok]; r=np.minimum(r,L*.12)
        for kk in ('emit','alpha'):
            if np.ndim(k.get(kk,0)): k[kk]=k[kk][ok]
        if np.ndim(col)==2: col=col[ok]
        R=basis(D); hl=np.minimum(r*6,L*.5); n=len(L)
        M=np.zeros((n,4,4));M[:,3,3]=1
        A=M.copy();A[:,:3,:3]=R*np.stack([r,r,L-hl*.95],1)[:,None,:];A[:,:3,3]=P; s.add(CYL,A,col,**k)
        A=M.copy();A[:,:3,:3]=R*np.stack([r*2.7,r*2.7,hl],1)[:,None,:];A[:,:3,3]=P+norm(D)*(L-hl)[:,None]; s.add(CONE,A,col,**k)
    def tube(s,P,r,col,**k):
        P=np.asarray(P);D=np.diff(P,axis=0);L=np.linalg.norm(D,axis=1);R=basis(D);n=len(L);A=np.zeros((n,4,4));A[:,3,3]=1
        A[:,:3,:3]=R*np.stack([np.full(n,r),np.full(n,r),L*1.05],1)[:,None,:];A[:,:3,3]=P[:-1]; s.add(CYL,A,col,**k)
    def upload(s):
        s.n={}
        for m,l in s.d.items():
            a=np.concatenate(l)[:m.cap]; m.ib.orphan(); m.ib.write(a.tobytes()); s.n[m]=len(a)
# ---------- terrain
TVS=COMMON+'''
in vec2 p; uniform mat4 VP; uniform sampler2D ht; uniform float ext,zs; uniform vec3 off; out vec3 P; out vec2 uv;
void main(){ uv=p; float h=textureLod(ht,uv,0.).r; P=vec3((p*2.-1.)*ext,h*zs)+off; gl_Position=VP*vec4(P,1);}'''
TFS=COMMON+SHADE+'''
in vec3 P; in vec2 uv; uniform sampler2D ht,bake,det; uniform float ext,zs,heat,reveal,contour; uniform vec3 off; uniform int pal; uniform vec2 focus;
layout(location=0) out vec4 o; layout(location=1) out vec4 g;
vec3 hm(float x){ x=clamp(x,0.,1.); return mix(mix(vec3(.03,.05,.22),vec3(.42,.05,.36),smoothstep(0.,.4,x)),mix(vec3(.95,.25,.12),vec3(1.,.85,.35),smoothstep(.7,1.,x)),smoothstep(.35,.72,x)); }
void main(){ float e=1./1024.; vec3 hg=texture(ht,uv).rgb; vec2 G=hg.gb*zs; vec4 bk=texture(bake,uv); float h=hg.r; vec3 d1=texture(det,uv*23.).rgb-.5, d2=texture(det,uv*71.).rgb-.5;
 float dst=length(P-eye); G+=(d1.xy*.9+d2.xy*.7*smoothstep(14.,3.,dst))*(1.-heat)*(pal==0?.6:.8); vec3 N=normalize(vec3(-G,1)); float sl=N.z; vec3 alb; float ro=.9;
 if(pal==0){ float mc=texture(det,uv*4.).b-.5; vec3 rock=mix(vec3(.075,.072,.085),vec3(.17,.155,.16),clamp(mc*.9+.5+d1.z*.35+d2.z*.35,0.,1.)); vec3 grass=mix(vec3(.028,.05,.045),vec3(.05,.075,.05),clamp(mc+.5+d2.z*.5,0.,1.)); alb=mix(rock,grass,smoothstep(.70,.88,sl+d1.z*.06)*smoothstep(1.6,.8,h+mc*.6)); float sn=smoothstep(.60,.76,sl+mc*.12+d1.z*.07)*smoothstep(1.25,1.95,h+mc*.6+d1.z*.12); alb=mix(alb,vec3(.60,.65,.74),sn); ro=mix(.95,.7,sn);}
 else { vec3 rock=mix(vec3(.10,.09,.085),vec3(.25,.22,.19),clamp(d1.z+.5+d2.z*.7,0.,1.)); vec3 grass=mix(vec3(.022,.045,.022),vec3(.075,.095,.035),clamp(d2.z*.9+d1.z*.7+.5,0.,1.)); alb=mix(rock,grass,smoothstep(.12,.4,h+d1.z*.25)*smoothstep(.6,.85,sl)); alb*=mix(.35,1.,smoothstep(-.02,.12,h)); }
 float ao=mix(bk.g,1.,heat); float sh=mix(bk.r,1.,heat)*shad(P,N); vec3 c=lit(P,N,alb,ro,0.,sh,ao);
 float hh=bk.b; float hs=hh/3.0; vec3 hc=hm(hs*1.05); float cl=abs(fract(hh*5.)-.5); float w=fwidth(hh*5.); float ln=1.-smoothstep(0.,1.5*w,.5-cl);
 c=mix(c,hc*.8+hc*ln*.35,heat); c+=vec3(1.,.72,.35)*ln*contour*.25;
 float dd=length(P.xy-focus); float hide=smoothstep(reveal*.55,reveal,dd); vec3 f=fog(c,P); f=mix(f,fogC,hide*(1.-heat));
 o=vec4(f,1); g=vec4(1./gl_FragCoord.w,0,0,1);}'''
BFS=COMMON+SHADE+'''
in vec3 P; in vec2 uv; uniform sampler2D bh,bg_,bc; uniform float ext,zs; uniform vec4 glowA,glowB,pit; uniform vec3 colA,colB; uniform vec4 zone; uniform float zoneK,dim;
layout(location=0) out vec4 o; layout(location=1) out vec4 g;
void main(){ vec2 G=texture(bg_,uv).rg; vec4 c4=texture(bc,uv); vec3 alb=c4.rgb*c4.rgb*.85; float ao=c4.a; float r=length(P.xy-pit.xy);
 if(pit.z>0.&&r<pit.z) discard;
 vec3 N=normalize(vec3(-G,1)); float sh=shad(P,N); vec3 c=lit(P,N,alb,.75,0.,sh,ao);
 vec3 l; float d2; l=glowA.xyz-P; d2=dot(l,l); c+=alb*colA*glowA.w*max(dot(N,normalize(l)),0.)*ao/(d2+.03); l=glowB.xyz-P; d2=dot(l,l); c+=alb*colB*glowB.w*max(dot(N,normalize(l)),0.)*ao/(d2+.03);
 vec2 zz=step(zone.xy,P.xy)*step(P.xy,zone.zw); c*=mix(1.,mix(.22,1.,zz.x*zz.y),zoneK); c*=dim;
 o=vec4(fog(c,P),1); g=vec4(1./gl_FragCoord.w,0,0,1);}'''
bedP=Prog(TVS.replace('sampler2D ht','sampler2D bh').replace('texture2D','texture').replace('textureLod(ht','textureLod(bh'),BFS)
terP=Prog(TVS,TFS)
_g=None
def grid(n):
    x=np.linspace(0,1,n,dtype='f4'); X,Y=np.meshgrid(x,x,indexing='xy'); v=np.stack([X,Y],-1).reshape(-1,2)
    i=np.arange(n*n,dtype='i4').reshape(n,n); a,b_,c,d=i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]
    return ctx.buffer(v),ctx.buffer(np.stack([a,b_,c,a,c,d],-1).reshape(-1))
GV,GI=grid(int(os.environ.get('GR','400'))); WV_,WI_=grid(130)
def ftex(a,rep=False,mip=False):
    a=np.asarray(a,'f4'); a=a[...,None] if a.ndim==2 else a; t=ctx.texture((a.shape[1],a.shape[0]),a.shape[2],a.tobytes(),dtype='f4'); t.filter=(moderngl.LINEAR,moderngl.LINEAR)
    if mip: t.build_mipmaps(); t.filter=(moderngl.LINEAR_MIPMAP_LINEAR,moderngl.LINEAR); t.anisotropy=float(os.environ.get('AN','1'))
    t.repeat_x=t.repeat_y=rep; return t
def fnoise(n,beta,seed,lo=1):
    r=np.random.default_rng(seed); f=np.fft.fftfreq(n)*n; k=np.hypot(*np.meshgrid(f,f)); k[0,0]=1; A=np.where(k>=lo,k**(-beta),0); A[0,0]=0
    z=np.fft.ifft2(np.fft.fft2(r.normal(size=(n,n)))*A).real; return z/z.std()
_d=fnoise(1024,1.35,5,6); _dx=np.roll(_d,-1,1)-np.roll(_d,1,1); _dy=np.roll(_d,-1,0)-np.roll(_d,1,0)
DET=ftex(np.stack([_dx/_dx.std()*.16+.5,_dy/_dx.std()*.16+.5,_d*.2+.5],-1),True,True)
_w=fnoise(512,1.9,9,5); _wx=np.roll(_w,-1,1)-np.roll(_w,1,1); _wy=np.roll(_w,-1,0)-np.roll(_w,1,0); _f=fnoise(512,1.0,11,10)
WTEX=ftex(np.stack([_wx/_wx.std(),_wy/_wx.std(),_f],-1),True,True)
class Bed:
    def __init__(s):
        q=np.load(HERE+'a/bed.npz'); s.h=q['h'].astype('f4'); s.ext=12.; n=len(s.h)
        def tx(a,dt,c):
            t=ctx.texture((n,n),c,np.ascontiguousarray(a).tobytes(),dtype=dt); t.build_mipmaps(); t.filter=(moderngl.LINEAR_MIPMAP_LINEAR,moderngl.LINEAR); t.repeat_x=t.repeat_y=False; return t
        s.bh=tx(q['h'],'f2',1); s.bg=tx(q['g'],'f2',2); s.bc=tx(np.concatenate([q['c'],q['ao'][...,None]],-1),'f1',4)
        s.va=ctx.vertex_array(bedP.p,[(GV,'2f','p')],GI); s.vb=ctx.vertex_array(bedP.p,[(WV_,'2f','p')],WI_)
    def z(s,x,y): n=len(s.h); i=np.clip(((np.asarray(y)+12)/24*n).astype(int),0,n-1); j=np.clip(((np.asarray(x)+12)/24*n).astype(int),0,n-1); return s.h[i,j]
# water plants: swaying ribbons
PVS=COMMON+'''
in vec2 p; in vec4 a,bb; uniform mat4 VP; out vec3 P,N; out vec2 q; flat out float sd;
void main(){ float y=p.y,h=a.w; float w=bb.x*(1.-pow(y,2.2))*(.55+.45*smoothstep(0.,.25,y)); float an=bb.y; vec2 d=vec2(cos(an),sin(an)); vec2 sw=vec2(sin(time*.7+bb.z+y*2.6),cos(time*.55+bb.z*1.7+y*2.2))*.16*y*y*h+bb.w*y*y*h*vec2(cos(bb.z*3.),sin(bb.z*3.)); 
 P=a.xyz+vec3(sw,y*h*(1.-.12*y))+vec3(d*p.x*w,0.); N=normalize(vec3(-d.y,d.x,.15)+vec3(d,0)*p.x*.7); q=p; sd=bb.z; gl_Position=VP*vec4(P,1);}'''
PFS=COMMON+SHADE+'''
in vec3 P,N; in vec2 q; flat in float sd; layout(location=0) out vec4 o; layout(location=1) out vec4 g;
void main(){ vec3 n=normalize(N); vec3 v=normalize(eye-P); if(dot(n,v)<0.) n=-n; float k=fract(sd*3.17); vec3 alb=mix(vec3(.05,.13,.03),vec3(.13,.19,.04),k)*(.75+.35*smoothstep(.0,.25,abs(q.x)))*mix(.5,1.3,q.y);
 float ca=.42+1.25*caus(P); vec3 c=alb*sunCol*(abs(dot(n,sunDir))*.5+.35)*ca*mix(.25,1.,q.y)+alb*scat*3.*mix(.3,1.,q.y); c+=sunCol*.05*pow(max(dot(reflect(-sunDir,n),v),0.),12.)*ca; o=vec4(fog(c,P),1); g=vec4(1./gl_FragCoord.w,0,0,1);}'''
plP=Prog(PVS,PFS)
class Plants:
    def __init__(s,A):
        A=np.asarray(A,'f4'); s.n=len(A); k=14; T=[]
        for i in range(k):
            y0,y1=i/k,(i+1)/k; T+=[(-1,y0),(1,y0),(1,y1),(-1,y0),(1,y1),(-1,y1)]
        s.va=ctx.vertex_array(plP.p,[(ctx.buffer(np.array(T,'f4')),'2f','p'),(ctx.buffer(A.tobytes()),'4f 4f/i','a','bb')])
class Terrain:
    def __init__(s,h,ext,sun,pal=0):
        from scipy.ndimage import gaussian_filter as gf, zoom, map_coordinates
        s.h=h; s.ext=ext; s.pal=pal; n=len(h); gy,gx=np.gradient(h,2*ext/n); s.tex=ftex(np.stack([h,gx,gy],-1))
        k=n//2; H2=h[::2,::2]; cell=2*ext/k; sh=np.ones_like(H2); L=norm(sun); step=cell*1.0; hl=np.hypot(L[0],L[1]); Y,X=np.mgrid[0:k,0:k].astype('f4'); mx=-1e9*np.ones_like(H2)
        for i in range(1,160):
            d=i*1.0*(1+i*.01); q=map_coordinates(H2,[Y+L[1]/hl*d,X+L[0]/hl*d],order=1,mode='nearest'); mx=np.maximum(mx,(q-H2-L[2]/hl*d*cell)/(d*cell*.05+.02))
        sh=1-np.clip(mx+.5,0,1); ao=np.ones_like(H2)
        for sg in (3,9,27): ao-=np.clip((gf(H2,sg)-H2)/(sg*cell)*.55,-.1,.33)
        s.bake=ftex(np.stack([sh,np.clip(ao,.15,1.1),gf(h,16)[::2,::2]],-1))
        s.va=ctx.vertex_array(terP.p,[(GV,'2f','p')],GI)
# ---------- water
WVS=COMMON+'''
in vec2 p; uniform mat4 VP; uniform vec2 wext; uniform float dip,core; out vec3 P; void main(){ P=vec3((p*2.-1.)*wext,0); float r=length(P.xy); P.z=-dip*(r<core?1.-.5*r*r/(core*core):.5*core*core/(r*r)); gl_Position=VP*vec4(P,1);}'''
WFS=COMMON+SHADE+'''
in vec3 P; uniform sampler2D wt; uniform int mode; uniform float U,hw,dip,core; uniform vec3 deep; uniform float foam; layout(location=0) out vec4 o; layout(location=1) out vec4 g;
vec2 vel(vec2 q){ if(mode==0) return vec2(U*max(1.-q.y*q.y/(hw*hw),0.),0.); float r=length(q)+1e-4; float s=r<core?r/(core*core):1./r; return vec2(-q.y,q.x)/r*s*U; }
vec3 smp(vec2 q){ return texture(wt,q*.13).rgb+ .6*texture(wt,q*.31+.37).rgb; }
void main(){ vec2 q=P.xy; vec3 n=vec3(0); float T=mode==0?.9:1.5; for(int k=0;k<2;k++){ float ph=time/T+.5*float(k); float f=fract(ph); float w=1.-abs(2.*f-1.); vec2 a;
   if(mode==0) a=q-vel(q)*(f-.5)*T; else { float r=length(q)+1e-4; float om=length(vel(q))/r; float an=-om*(f-.5)*T; a=mat2(cos(an),sin(an),-sin(an),cos(an))*q; }
   n+=w*smp(a+float(k)*3.7+floor(ph)*vec2(1.7,.9)); }
  float sp=length(vel(q)); float amp=.05+.05*sp; float r2=dot(q,q); vec2 dg=r2<core*core?dip*q/(core*core):dip*q*core*core/(r2*r2);
  vec3 N=normalize(vec3(-n.xy*amp-dg,1)); vec3 Vv=normalize(eye-P); float fr=.03+.97*pow(clamp(1.-dot(N,Vv),0.,1.),5.); float sh=shad(P,vec3(0,0,1));
  vec3 R=reflect(-Vv,N); R.z=abs(R.z); vec3 c=deep*(.6+.5*n.z*.3)*mix(.55,1.,sh); c=mix(c,sky(R,.12),fr); float s=pow(max(dot(N,normalize(Vv+sunDir)),0.),420.); c+=sunCol*s*.75*sh;
  float fo=smoothstep(.9,2.6,n.z+n.x*.3)*smoothstep(.05,.8,sp)*foam; c+=vec3(.35,.5,.55)*fo*.09;
  vec3 l=lampP-P; c+=lampC*.12*pow(max(dot(N,normalize(Vv+normalize(l))),0.),60.)/(dot(l,l)+.1);
  o=vec4(fog(c,P),1); g=vec4(1./gl_FragCoord.w,0,0,1);}'''
watP=Prog(WVS,WFS); watV=ctx.vertex_array(watP.p,[(WV_,'2f','p')],WI_)
# ---------- background, glow, post
bgP=fsprog(COMMON+'''in vec2 uv; uniform mat4 iVP; layout(location=0) out vec4 o; layout(location=1) out vec4 g; void main(){ vec4 a=iVP*vec4(uv*2.-1.,1,1); vec3 d=normalize(a.xyz/a.w-eye); vec3 c=sky(d,.35);
 if(stars>0.){ vec3 q=d*170.; vec3 i=floor(q); float h=h13(i+7.); if(h>.9955){ vec3 cc=i+.5+(vec3(h13(i+1.),h13(i+2.),h13(i+3.))-.5)*.6; float r=length(cross(d,normalize(cc)))*170.; c+=stars*smoothstep(.30,.0,r)*1.6*mix(vec3(.6,.75,1.),vec3(1.,.85,.7),h13(i+4.))*(.4+2.*h13(i+5.))*smoothstep(-.02,.2,d.z); } }
 float f=exp(-max(d.z,0.)*7.)*step(0.0001,fogD); c=mix(c,fogC,f*.8); o=vec4(c,1); g=vec4(1e4,1,0,1);}''')
SVS='''#version 330
in vec2 p; in vec4 a,c,k; in vec4 cb; uniform mat4 VP; uniform vec2 res; out vec2 q; flat out float L; flat out vec4 C; out float dep; flat out float hard;
void main(){ vec4 A=VP*vec4(a.xyz,1),B=VP*vec4(c.xyz,1); C=cb; hard=k.x; if(A.w<.02||B.w<.02){gl_Position=vec4(2,2,2,1);return;} vec2 sa=(A.xy/A.w*.5+.5)*res,sb=(B.xy/B.w*.5+.5)*res; float ra=a.w,rb=c.w; if(k.y>.5){ra=a.w*res.y/A.w*k.z;rb=c.w*res.y/B.w*k.z;} float r=max(max(ra,rb),1.0); C.a*=min(1.,max(ra,rb)/1.0);
 vec2 d=sb-sa; L=length(d); vec2 u=L>1e-3?d/L:vec2(1,0); vec2 v=vec2(-u.y,u.x); float s=p.x>0.?1.:0.; vec2 pp=mix(sa,sb,s)+u*p.x*r+v*p.y*r; q=vec2((p.x>0.?L/r:0.)+p.x,p.y); L/=r; float w=mix(A.w,B.w,s); dep=w; gl_Position=vec4(pp/res*2.-1.,0,1);}'''
SFS='''#version 330
in vec2 q; flat in float L; flat in vec4 C; in float dep; flat in float hard; uniform sampler2D gd; uniform float useD; uniform vec2 res; uniform vec3 fw; out vec4 o;
void main(){ float d=length(vec2(q.x-clamp(q.x,0.,L),q.y)); if(d>1.)discard; float a=hard>.5?1.-smoothstep(1.-1.5/max(1.5,1./fwidth(q.y)),1.,d):exp(-d*d*4.5)*(1.-d*d); if(useD>0.){ float z=texelFetch(gd,ivec2(gl_FragCoord.xy),0).r; a*=smoothstep(-.02,.12,z-dep+.05); } o=vec4(C.rgb*C.a*a,a*C.a);}'''
segP=Prog(SVS,SFS); segQ=ctx.buffer(np.array([-1,-1,1,-1,1,1,-1,-1,1,1,-1,1],'f4')); SEGCAP=60000; segB=ctx.buffer(reserve=SEGCAP*64)
segV=ctx.vertex_array(segP.p,[(segQ,'2f','p'),(segB,'4f 4f 4f 4f/i','a','c','cb','k')])
class Glow:
    def __init__(s): s.l=[]
    def add(s,A,B,r,col,alpha=1.,hard=0,world=1,r2=None):
        A=np.atleast_2d(A);B=np.atleast_2d(B);n=len(A); a=np.zeros((n,16),'f4'); a[:,:3]=A;a[:,3]=r;a[:,4:7]=B;a[:,7]=r if r2 is None else r2;a[:,8:11]=col;a[:,11]=alpha;a[:,12]=hard;a[:,13]=world; s.l.append(a)
    def pts(s,P,r,col,alpha=1.,**k): s.add(P,P,r,col,alpha,**k)
    def line(s,P,r,col,alpha=1.,**k):
        P=np.asarray(P); n=len(P)-1; q=lambda x,d:x if np.ndim(x)<=d else np.asarray(x)[:n]
        s.add(P[:-1],P[1:],q(r,0),q(col,1),q(alpha,0),**k)
def T2(w,h,c,dt='f2',f=moderngl.LINEAR):
    t=ctx.texture((w,h),c,dtype=dt); t.filter=(f,f); t.repeat_x=t.repeat_y=False; return t
msC=ctx.renderbuffer((W,H),4,samples=4,dtype='f2'); msG=ctx.renderbuffer((W,H),4,samples=4,dtype='f4'); msD=ctx.depth_renderbuffer((W,H),samples=4); MS=ctx.framebuffer([msC,msG],msD)
tC=T2(W,H,4); tG=T2(W,H,4,'f4',moderngl.NEAREST); RS=ctx.framebuffer([tC,tG]); tA=T2(W,H,4); FA=ctx.framebuffer([tA]); tB=T2(W,H,4); FB=ctx.framebuffer([tB])
tAO=T2(W//2,H//2,1); FAO=ctx.framebuffer([tAO]); tO=ctx.texture((W,H),4); FO=ctx.framebuffer([tO])
SMN=2048; tS=ctx.depth_texture((SMN,SMN)); tS.compare_func=''; tS.filter=(moderngl.NEAREST,)*2; tS.repeat_x=tS.repeat_y=False; FS_=ctx.framebuffer(depth_attachment=tS)
mips=[]; w_,h_=W,H
for i in range(7):
    w_,h_=max(w_//2,2),max(h_//2,2); t=T2(w_,h_,4); mips.append((t,ctx.framebuffer([t])))
aoP=fsprog('''#version 330
in vec2 uv; uniform sampler2D gd; uniform vec2 tanf; uniform float rad; out float o; float h12(vec2 p){vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}
vec3 pos(vec2 u){ float d=texture(gd,u).r; vec3 r=vec3((u*2.-1.)*tanf,-1.); return r*d; }
void main(){ vec3 p=pos(uv); if(-p.z>900.){o=1.;return;} vec2 e=1./vec2(textureSize(gd,0)); vec3 a=pos(uv+vec2(e.x,0))-p,b=p-pos(uv-vec2(e.x,0)),c=pos(uv+vec2(0,e.y))-p,d=p-pos(uv-vec2(0,e.y)); vec3 dx=abs(a.z)<abs(b.z)?a:b,dy=abs(c.z)<abs(d.z)?c:d; vec3 n=normalize(cross(dx,dy)); float s=0.,t0=6.283*h12(gl_FragCoord.xy); vec2 rr=rad/(-p.z)/(2.*tanf); rr=min(rr,vec2(.12));
 for(int i=0;i<12;i++){ float r=(float(i)+.5)/12.,t=t0+float(i)*2.4; vec3 v=pos(uv+rr*r*vec2(cos(t),sin(t)))-p; float l=length(v); s+=max(dot(v/l,n)-.08,0.)*smoothstep(rad*1.5,rad*.3,l);} o=clamp(1.-s/12.*2.0,0.,1.);}''')
apP=fsprog('''#version 330
in vec2 uv; uniform sampler2D c,ao,gd; uniform float k; out vec4 o; void main(){ vec2 e=1./vec2(textureSize(ao,0)); float s=0.; for(int i=-1;i<=2;i++)for(int j=-1;j<=2;j++) s+=texture(ao,uv+(vec2(i,j)-.5)*e).r; s/=16.; float em=texture(gd,uv).g; o=vec4(texture(c,uv).rgb*mix(1.,s,k*(1.-em)),1); }''')
tV=T2(W//4,H//4,4); FV=ctx.framebuffer([tV])
volP=fsprog(COMMON+'''in vec2 uv; uniform mat4 iVP; uniform sampler2D gd; uniform float top; out vec4 o; float hh(vec2 p){vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}
void main(){ vec4 a=iVP*vec4(uv*2.-1.,1,1); vec3 d=normalize(a.xyz/a.w-eye); float D=min(texture(gd,uv).r*1.05,16.); if(d.z>.01) D=min(D,(top-eye.z)/d.z); D=max(D,0.); float s=0.; float j=hh(gl_FragCoord.xy); const int n=18; for(int i=0;i<n;i++){ float r=D*(float(i)+j)/float(n); vec3 p=eye+d*r; float c=caus(p*vec3(.6,.6,1.)); s+=max(c-.12,0.)*exp(-r*.13)*smoothstep(-.3,2.,p.z+.8); } s*=D/float(n); o=vec4(scat*s*(1.+2.*pow(max(dot(d,sunDir),0.),3.)),1);}''')
vblP=fsprog('''#version 330
in vec2 uv; uniform sampler2D c; out vec4 o; void main(){ vec2 e=1./vec2(textureSize(c,0)); vec3 s=vec3(0); float w=0.; for(int i=-3;i<=3;i++)for(int j=-3;j<=3;j++){ float k=exp(-float(i*i+j*j)*.16); s+=texture(c,uv+vec2(i,j)*e).rgb*k; w+=k;} o=vec4(s/w,1);}''')
tV2=T2(W//4,H//4,4); FV2=ctx.framebuffer([tV2])
cpP=fsprog('''#version 330
in vec2 uv; uniform sampler2D c; uniform float k; out vec4 o; void main(){ o=vec4(texture(c,uv).rgb*k,1); }''')
dofP=fsprog('''#version 330
in vec2 uv; uniform sampler2D c,gd; uniform float foc,ap,mx; uniform vec2 res; out vec4 o; float h12(vec2 p){vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}
float coc(float d){return min(abs(1./foc-1./max(d,.01))*ap*foc,mx);}
void main(){ float d0=texture(gd,uv).r,c0=coc(d0); vec4 s=vec4(texture(c,uv).rgb,1.); float t0=h12(gl_FragCoord.xy)*6.283; for(int i=0;i<28;i++){ float r=sqrt((float(i)+.5)/28.)*mx,t=t0+float(i)*2.39996; vec2 u=uv+r*vec2(cos(t),sin(t))/res; float d=texture(gd,u).r,cc=coc(d); if(d>d0) cc=min(cc,c0*1.5); float w=smoothstep(r-1.,r+1.,cc)/(1.+cc*.3); s+=vec4(min(texture(c,u).rgb,vec3(12.)),1.)*w;} o=vec4(s.rgb/s.a,1);}''')
dnP=fsprog('''#version 330
in vec2 uv; uniform sampler2D c; uniform float th; out vec4 o; void main(){ vec2 e=1./vec2(textureSize(c,0)); vec3 s=texture(c,uv).rgb*.25; for(int i=0;i<4;i++){ vec2 d=vec2(i<2?1:-1,i%2==0?1:-1); s+=texture(c,uv+d*e).rgb*.125+texture(c,uv+(i<2?vec2(d.y,0):vec2(0,d.y))*2.*e).rgb*.0625;} if(th>0.){ s=min(s,vec3(30)); float l=max(s.r,max(s.g,s.b)); s*=smoothstep(th*.5,th*2.,l);} o=vec4(s,1);}''')
upP=fsprog('''#version 330
in vec2 uv; uniform sampler2D c; uniform float k; out vec4 o; void main(){ vec2 e=1./vec2(textureSize(c,0)); vec3 s=vec3(0); for(int i=-1;i<=1;i++)for(int j=-1;j<=1;j++) s+=texture(c,uv+vec2(i,j)*e).rgb*float((2-abs(i))*(2-abs(j))); o=vec4(s/16.*k,1);}''')
fiP=fsprog('''#version 330
in vec2 uv; uniform sampler2D c,bl; uniform float bloom,expo,fade,seed,vig,sat; uniform vec2 res; out vec4 o; float h12(vec2 p){vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}
vec3 aces(vec3 x){ return clamp((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),0.,1.);}
void main(){ vec2 d=uv-.5; vec3 x=texture(c,uv).rgb; x=x+texture(bl,uv).rgb*bloom; x*=expo*(1.-vig*dot(d,d)*1.5); float l=dot(x,vec3(.2126,.7152,.0722)); x=max(mix(vec3(l),x,sat),0.); x=aces(x*.8); x=pow(x,vec3(1./2.2)); x*=fade; x+=(h12(gl_FragCoord.xy+seed)-.5)*.022*clamp(1.-.5*l,.2,1.); o=vec4(x,1);}''')
txP=Prog('#version 330\nin vec2 p; uniform vec4 rc; out vec2 uv; void main(){uv=p; vec2 q=rc.xy+p*rc.zw; gl_Position=vec4(q.x*2.-1.,1.-q.y*2.,0,1);}','#version 330\nin vec2 uv; uniform sampler2D c; uniform vec3 col; uniform float a; out vec4 o; void main(){vec2 s=texture(c,uv).rg; o=vec4(col*s.r*a,(s.r+(1.-s.r)*s.g*.6)*a);}')
txV=ctx.vertex_array(txP.p,[(ctx.buffer(np.array([0,0,1,0,0,1,1,1],'f4')),'2f','p')])
clP=Prog('#version 330\nin vec2 p; uniform vec4 rc; out vec2 uv; void main(){uv=p; vec2 q=rc.xy+p*rc.zw; gl_Position=vec4(q.x*2.-1.,1.-q.y*2.,0,1);}','#version 330\nin vec2 uv; uniform sampler2D c; uniform float a; out vec4 o; void main(){float d=mix(.35,1.,smoothstep(.0,.26,uv.y)*smoothstep(1.,.80,uv.y)); o=vec4(texture(c,uv).rgb*d,a);}')
clV=ctx.vertex_array(clP.p,[(ctx.buffer(np.array([0,0,1,0,0,1,1,1],'f4')),'2f','p')])
_tc={}
def ttex(txt,size,font,wght,track):
    k=(txt,size,font,wght,track)
    if k not in _tc:
        from PIL import ImageFilter
        if font=='Corm' and len(txt)<6 and any(ch.isdigit() for ch in txt): font,wght,size='Inter',500,size*.80
        nm=('cormorant-garamond-latin-%s-normal' if font=='Corm' else 'inter-latin-%s-normal')%('600' if font=='Corm' or wght>=600 else '500' if wght>=500 else '400')
        if any(ord(ch)>0x24f and ch not in '−×–’' for ch in txt): nm='dejavu'
        f=ImageFont.truetype(HERE+f'fonts/{nm}.ttf',max(6,int(round(size*SS))))
        tr=track*size*SS; pad=int(size*SS*.6)
        if tr: w=sum(f.getlength(c)+tr for c in txt)-tr
        else: w=f.getlength(txt)
        a,d=f.getmetrics(); im=Image.new('L',(int(w)+2*pad,a+d+2*pad)); dr=ImageDraw.Draw(im); x=pad
        if tr:
            for c in txt: dr.text((x,pad),c,255,font=f); x+=f.getlength(c)+tr
        else: dr.text((pad,pad),txt,255,font=f)
        sh=im.filter(ImageFilter.GaussianBlur(size*SS*.16)); A=np.stack([np.asarray(im),np.minimum(np.asarray(sh)*1.3,255).astype('u1')],-1)
        t=ctx.texture(im.size,2,A.tobytes(),alignment=1); _tc[k]=(t,im.size[0]/W,im.size[1]/H)
    return _tc[k]
class Frame:
    """everything a scene needs to say about one frame"""
    def __init__(s,cam,**e):
        s.cam=cam; s.B=Batch(); s.G=Glow(); s.G2=Glow(); s.T=[]; s.terr=[]; s.water=None; s.bed=None; s.plants=None; s.vol=0.; s.extra=None; s.clip=None
        s.env=dict(skyLo=(.05,.07,.12),skyHi=(.01,.015,.035),sunDir=norm(V(.4,-.5,.6)),sunCol=(1.6,1.5,1.35),stars=0.,fogD=0.,fogH=0.,fogC=(.05,.07,.12),lampP=(0,0,-99),lampC=(0,0,0),lampR=1.,time=0.,wat=0.,absb=(.1,.04,.035),scat=(.01,.06,.07))
        s.env.update(e); s.sh=None; s.shK=1.; s.shSoft=.004; s.ao=.8; s.aor=.5; s.dof=None; s.bloom=.55; s.expo=1.; s.fade=1.; s.vig=.8; s.sat=1.05; s.vp=None
    def text(s,txt,x,y,size=44,col=(1,1,1),a=1.,font='Inter',w=500,track=0,anchor='c'):
        if a>.003: s.T.append((txt,x,y,size,col,a,font,w,track,anchor))
def draw3d(fr):
    c=fr.cam; e=dict(fr.env); e.update(eye=c.eye,VP=c.VP); fr.B.upload(); ctx.enable(moderngl.DEPTH_TEST); ctx.disable(moderngl.BLEND); ctx.disable(moderngl.CULL_FACE)
    SM=np.eye(4)
    if fr.sh is not None:
        ce,ra=fr.sh; L=norm(fr.env['sunDir']); SM=ortho(ra,.1,4*ra+.1)@lookat(np.asarray(ce)+L*2*ra,ce,(0,0,1) if abs(L[2])<.98 else (1,0,0)); FS_.use(); FS_.viewport=(0,0,SMN,SMN); FS_.clear(depth=1.); shP.set(VP=SM)
        for m,n in fr.B.n.items(): m.vs.render(instances=n)
    e.update(SM=SM,shK=fr.shK if fr.sh is not None else 0.,shSoft=fr.shSoft,shadow=3); tS.use(3)
    MS.use(); vp=fr.vp or (0,0,W,H); MS.viewport=vp
    ctx.disable(moderngl.DEPTH_TEST); bgP.set(iVP=np.linalg.inv(c.VP),**e).vao.render(); ctx.enable(moderngl.DEPTH_TEST)
    for tr,k in fr.terr:
        tr.tex.use(0);tr.bake.use(1);DET.use(2); kk=dict(zs=1.,heat=0.,reveal=1e3,contour=0.,off=(0,0,0),focus=(0,0)); kk.update(k); terP.set(ht=0,bake=1,det=2,ext=tr.ext,pal=tr.pal,**e).set(**kk); tr.va.render()
    if fr.bed is not None:
        q=fr.bed[0]; q.bh.use(0);q.bg.use(1);q.bc.use(2); kk=dict(zs=1.,off=(0,0,0),glowA=(0,0,9,0),glowB=(0,0,9,0),colA=(0,0,0),colB=(0,0,0),pit=(0,0,0,0),zone=(-99,-99,99,99),zoneK=0.,dim=1.); kk.update(fr.bed[1]); bedP.set(bh=0,bg_=1,bc=2,ext=q.ext,**e).set(**kk); q.va.render()
        kk['pit']=(0,0,0,0)
        for ox,oy in((0,24.),(24.,0),(-24.,0),(24.,24.),(-24.,24.)): kk['off']=(ox,oy,0); bedP.set(**kk); q.vb.render()   # the bed goes on beyond the first tile
    if fr.extra is not None: fr.extra(fr,e)
    if fr.plants is not None: plP.set(**e); fr.plants.va.render(instances=fr.plants.n)
    if fr.water: WTEX.use(0); kk=dict(wt=0,dip=0.,core=1.,foam=1.,deep=(.01,.05,.065)); kk.update(fr.water); watP.set(**e).set(**kk); watV.render()
    meshP.set(**e)
    for m,n in fr.B.n.items(): m.va.render(instances=n)
def segs(G,VP,fbo,vp,useD,scale,add=True):
    if not G.l: return
    a=np.concatenate(G.l)[:SEGCAP]; a[:,14]=scale; segB.orphan(); segB.write(a.tobytes()); fbo.use(); fbo.viewport=vp; ctx.enable(moderngl.BLEND); ctx.disable(moderngl.DEPTH_TEST)
    ctx.blend_func=(moderngl.ONE,moderngl.ONE) if add else (moderngl.ONE,moderngl.ONE_MINUS_SRC_ALPHA); tG.use(1)
    segP.set(VP=VP,res=(vp[2],vp[3]),gd=1,useD=useD); segV.render(instances=len(a)); ctx.disable(moderngl.BLEND)
def render(frs,seed=0):
    """frs: Frame or list of frames (split screen: each with .vp)"""
    frs=frs if isinstance(frs,list) else [frs]; m=frs[0]; MS.use(); MS.viewport=(0,0,W,H); MS.clear(0,0,0,1,depth=1.)
    for f in frs: draw3d(f)
    for q in (MS,RS,FA,FB,FO): q.viewport=(0,0,W,H)
    ctx.copy_framebuffer(RS,MS)
    ctx.disable(moderngl.DEPTH_TEST); src=tC
    if m.ao>0 and len(frs)==1:
        FAO.use(); tG.use(1); ty=np.tan(np.radians(m.cam.fov)/2); aoP.set(gd=1,tanf=(ty*W/H,ty),rad=m.aor).vao.render(); FA.use(); tC.use(0); tAO.use(2); apP.set(c=0,ao=2,gd=1,k=m.ao).vao.render(); src,dst=tA,FA
    else: FA.use(); tC.use(0); apP.set(c=0,ao=0,gd=1,k=0.).vao.render(); src=tA; dst=FA
    if m.vol>0:
        ctx.disable(moderngl.BLEND); FV.use(); FV.viewport=(0,0,W//4,H//4); tG.use(1); volP.set(gd=1,iVP=np.linalg.inv(m.cam.VP),eye=m.cam.eye,top=9.,**m.env).vao.render(); FV2.use(); FV2.viewport=(0,0,W//4,H//4); tV.use(0); vblP.set(c=0).vao.render()
        FA.use(); FA.viewport=(0,0,W,H); ctx.enable(moderngl.BLEND); ctx.blend_func=moderngl.ONE,moderngl.ONE; tV2.use(0); cpP.set(c=0,k=float(m.vol)).vao.render(); ctx.disable(moderngl.BLEND)
        if src is not tA: src=tA
    if m.dof: FB.use(); FB.viewport=(0,0,W,H); src.use(0); tG.use(1); dofP.set(c=0,gd=1,foc=m.dof[0],ap=m.dof[1]*SS,mx=12.*SS,res=(W,H)).vao.render(); src=tB
    for f in frs: segs(f.G,f.cam.VP,FB if src is tB else FA,f.vp or (0,0,W,H),1.,f.cam.P[1,1]*.5)
    p=src
    for i,(t,f) in enumerate(mips): f.use(); p.use(0); dnP.set(c=0,th=.55 if i==0 else 0.).vao.render(); p=t
    ctx.enable(moderngl.BLEND); ctx.blend_func=moderngl.ONE,moderngl.ONE
    for i in range(len(mips)-1,0,-1): mips[i-1][1].use(); mips[i][0].use(0); upP.set(c=0,k=.85).vao.render()
    ctx.disable(moderngl.BLEND); FA.viewport=(0,0,W,H); FO.use(); FO.viewport=(0,0,W,H); src.use(0); mips[0][0].use(1); fiP.set(c=0,bl=1,bloom=m.bloom*.35,expo=m.expo,fade=m.fade,seed=float(seed%97)*3.1,vig=m.vig,sat=m.sat,res=(W,H)).vao.render()
    for f in frs:
        if f.clip:
            ctx.enable(moderngl.BLEND); ctx.blend_func=moderngl.SRC_ALPHA,moderngl.ONE_MINUS_SRC_ALPHA; FO.use(); FO.viewport=(0,0,W,H)
            for i,k,a in f.clip:
                if a<=.003: continue
                im=np.asarray(Image.open(HERE+f'a/pair/{k}_{int(np.clip(i,0,79)):02d}.jpg').convert('RGB')); t=ctx.texture((im.shape[1],im.shape[0]),3,im.tobytes(),alignment=1); t.use(0); clP.set(c=0,rc=(k/3.,0.,1/3.,1.),a=float(a)*f.fade); clV.render(moderngl.TRIANGLE_STRIP); t.release()
            ctx.disable(moderngl.BLEND)
    PX=np.array([[2/1920,0,0,-1],[0,-2/1080,0,1],[0,0,1,0],[0,0,0,1.]])
    for f in frs:
        for a in f.G2.l: a[:,3]*=SS; a[:,7]*=SS
        segs(f.G2,PX,FO,(0,0,W,H),0.,1.,False)
    ctx.enable(moderngl.BLEND); ctx.blend_func=moderngl.ONE,moderngl.ONE_MINUS_SRC_ALPHA; FO.use()
    for f in frs:
        for (txt,x,y,size,col,a,font,w,track,an) in f.T:
            t,tw,th=ttex(txt,size,font,w,track); t.use(0); x0=x-tw/2 if an=='c' else (x-size*.6/1920 if an=='l' else x-tw+size*.6/1920); txP.set(c=0,rc=(x0,y-th/2,tw,th),col=col,a=a*f.fade); txV.render(moderngl.TRIANGLE_STRIP)
    ctx.disable(moderngl.BLEND); return FO.read(components=3,alignment=1)
def toimg(d): return Image.frombytes('RGB',(W,H),d).transpose(Image.FLIP_TOP_BOTTOM)
