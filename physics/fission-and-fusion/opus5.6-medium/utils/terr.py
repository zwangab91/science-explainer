# The valley: height = measured mass per particle (AME2020) above iron-56. x = nuclear width A^(1/3), y = proton share off the floor.
from core import *
import phys
from scipy.interpolate import PchipInterpolator as PI
SX,SH,KY=24.,5.,250.;mFe=phys.m(56,26)
D=phys.D;AM=270
flo=np.zeros(AM+1);Zs=np.zeros(AM+1);aa=23.7;ac=.711
zf=lambda A:A/2/(1+ac/(4*aa)*A**(2/3))
for A in range(1,AM+1):
    k=[(phys.m(a,z),z) for (a,z) in D if a==A] if A<5 or True else 0
    k=sorted(k)[0];flo[A]=k[0]-mFe;Zs[A]=k[1]
Zs[9:]+= 0
xs=lambda A:SX*np.asarray(A,float)**(1/3)
_ZI=PI(np.arange(1,AM+1),Zs[1:]);_FI=PI(xs(np.arange(1,AM+1)),flo[1:])
def floor(x): return _FI(np.clip(x,xs(1),xs(AM)))*SH
def pos(A,Z): # world position of a real nucleus
    return np.array([float(xs(A)),(Z-Zs[A])/A*KY,(phys.m(A,Z)-mFe)*SH])
# grid
NX,NY=1400,420;X0,X1,Y0,Y1=xs(1)-34,xs(AM),-13.,86.
gx=np.linspace(X0,X1,NX);gy=np.linspace(Y0,Y1,NY)
def build():
    from scipy.ndimage import gaussian_filter,zoom
    r=np.random.default_rng(4)
    a=np.clip((gx/SX),1,None)**3;H=np.zeros((NY,NX))
    # residuals of measured isobars about floor+parabola, bilinear in (A, Z)
    AI=np.arange(1,AM+1);res=np.zeros((AM+1,NY))
    for A in AI:
        z=[(Z,phys.m(A,Z)-mFe) for (q,Z) in D if q==A];z.sort();y=np.array([(Z-Zs[A])/A*KY for Z,_ in z]);h=np.array([v for _,v in z])
        rr=h-flo[A]-4*aa*(y/KY)**2
        if A<16: res[A]=0;continue
        res[A]=np.interp(gy,y,rr)*np.exp(-np.clip(np.maximum(gy-y.max(),y.min()-gy),0,None)/12)
    res=gaussian_filter(res,(1.2,2))
    for j in range(NY): H[j]=np.interp(a,AI,res[1:,j])
    H=H+floor(gx)[None]/SH+4*aa*(gy[:,None]/KY)**2;H*=SH
    def fb(b,o,nx=NX,ny=NY):
        s=np.zeros((NY,NX));am=1
        for i in range(o):
            n=r.random((int(NY/b)+3,int(NX/b)+3));s+=am*(zoom(n,b,order=3)[:NY,:NX]-.5);b=max(b/2,2);am*=.5
        return s
    n1=1-2*np.abs(fb(90,5));n2=fb(40,5)
    away=np.clip((np.abs(gy)[:,None]-7)/45,0,1)
    H+=away*(n1*9*away+n2*4)+n2*.22*np.clip(np.abs(gy)[:,None]/5,0,1)   # decorative rock texture, none on the floor
    H=np.where(H>30,30+26*np.tanh((H-30)/42)*(1+.22*n2+.15*n1),H)
    L=np.clip((xs(1)-gx)/34,0,1)[None];H+=L**1.2*(n1*3+.5)*np.clip(1.2*L,0,1)
    return H
import os
if os.path.exists('cache/terr.npy'): HG=np.load('cache/terr.npy')
else: HG=build();np.save('cache/terr.npy',HG)
def hz(x,y):
    i=np.clip((np.asarray(x)-X0)/(X1-X0)*(NX-1),0,NX-1.001);j=np.clip((np.asarray(y)-Y0)/(Y1-Y0)*(NY-1),0,NY-1.001);a,b=i.astype(int),j.astype(int);u,v=i-a,j-b
    return (HG[b,a]*(1-u)+HG[b,a+1]*u)*(1-v)+(HG[b+1,a]*(1-u)+HG[b+1,a+1]*u)*v
def vis(cam,P,eps=.5): # which points are not hidden by the ground
    P=np.atleast_2d(P);c=cam.pos;t=np.linspace(.02,.985,90)[:,None,None];Q=c+(P[None]-c)*t;In=(Q[...,1]>Y0)&(Q[...,0]>X0)&(Q[...,0]<X1);return ~((hz(Q[...,0],Q[...,1])>Q[...,2]+eps)&In).any(0)
BASE=-16.
ht=ctx.texture((NX,NY),1,HG.astype('f4').tobytes(),dtype='f4');ht.filter=(moderngl.LINEAR,)*2;ht.repeat_x=ht.repeat_y=False
# tiling rock texture: albedo noise + slope
def rock():
    r=np.random.default_rng(9);n=1024;f=np.fft.fftfreq(n)*n;k=np.hypot(*np.meshgrid(f,f));k[0,0]=1
    def g(p,lo,hi): F=np.fft.fft2(r.normal(size=(n,n)))*k**-p*(k>lo)*np.exp(-(k/hi)**2);x=np.fft.ifft2(F).real;return x/x.std()
    a=g(1.5,3,300);b=1-np.abs(g(1.7,3,300));b/=b.std();h=.5*a+.8*b;dx=(np.roll(h,-1,1)-np.roll(h,1,1));dy=(np.roll(h,-1,0)-np.roll(h,1,0));return np.stack([dx,dy,h,g(1.,3,400)],-1).astype('f2')
rk=ctx.texture((1024,1024),4,rock().tobytes(),dtype='f2');rk.build_mipmaps();rk.filter=(moderngl.LINEAR_MIPMAP_LINEAR,moderngl.LINEAR);rk.anisotropy=8
TPG=ctx.program(vertex_shader='''#version 330
in vec3 p;uniform sampler2D ht;uniform vec4 ext;uniform mat3 R;uniform vec3 cp;uniform float f;out vec3 W;out float side;
void main(){vec3 w=p;side=0.;if(p.z>.5&&p.z<1.5)w.z=texture(ht,(p.xy-ext.xz)/(ext.yw-ext.xz)*(1.-1./vec2(1400,420))+.5/vec2(1400,420)).r;else if(p.z>1.5){w.z=texture(ht,(p.xy-ext.xz)/(ext.yw-ext.xz)*(1.-1./vec2(1400,420))+.5/vec2(1400,420)).r;side=1.;}else{w.z=-60.;side=1.;}
W=w;vec3 q=R*(w-cp);gl_Position=vec4(q.x*f/960.,q.y*f/540.,(q.z*1.0002-1.),q.z);}''',fragment_shader='''#version 330
in vec3 W;in float side;out vec4 o;uniform sampler2D ht,rk,bt;uniform vec4 ext;uniform vec3 cp,sun,sc,amb,fogc,fogw;uniform float fd,mist,glow,t,cut;
float H(vec2 p){return texture(ht,(p-ext.xz)/(ext.yw-ext.xz)*(1.-1./vec2(1400,420))+.5/vec2(1400,420)).r;}
void main(){vec2 e=vec2(.16,0);vec3 n;vec3 al;float d=length(W-cp);if(W.y<cut-.05)discard;float sh=1.;
 if(side>.5){vec2 q=W.xz;vec4 k=texture(rk,q*vec2(.021,.05));vec4 k2=texture(rk,q*vec2(.09,.14));float dep=H(W.xy)-W.z;
  n=normalize(vec3(k.x*.35+k2.x*.3,-1.,k.y*.35+k2.y*.3));float st=sin(dep*1.3+k.z*.9)*.5+.5;al=mix(vec3(.040,.031,.030),vec3(.082,.056,.044),st)*(.8+.18*k2.z);al=mix(vec3(.05,.045,.03),al,smoothstep(.15,.6,dep));}
 else{vec4 bk=texture(bt,(W.xy-ext.xz)/(ext.yw-ext.xz));n=normalize(bk.xyz);sh=bk.w;float sl=n.z;vec4 k=texture(rk,W.xy*.028),k2=texture(rk,W.xy*.13+.3),kv=texture(rk,vec2(W.x+W.y,W.z)*vec2(.05,.05));
  float steep=smoothstep(.86,.62,sl+.05*k.z);
  n=normalize(n+vec3((k.xy*.35+k2.xy*.30)*mix(.55,1.,steep),0)+steep*vec3(kv.x,kv.x,kv.y)*.45);
  vec3 grass=mix(vec3(.045,.066,.028),vec3(.115,.105,.045),clamp(.5+.28*k.w+.2*k2.w,0.,1.));vec3 rock=mix(vec3(.075,.064,.060),vec3(.19,.16,.145),clamp(.5+.25*kv.z+.2*k2.z,0.,1.));
  al=mix(grass,rock,steep);float sn=smoothstep(24.,33.,W.z+2.2*k.z)*smoothstep(.45,.72,sl+.05*k2.z);al=mix(al,vec3(.50,.54,.62),sn);
  al=mix(al,vec3(.18,.15,.10),.55*smoothstep(1.3,.2,abs(W.y)+.25*k2.z)*(1.-steep));
}
 float df=max(dot(n,sun),0.)*sh;vec3 c=al*(df*sc+amb*(.55+.45*n.z)+vec3(.10,.07,.05)*max(dot(n,vec3(-sun.x,-.7,.2)),0.));
 float fg=1.-exp(-pow(d/fd,1.6));vec3 v=normalize(W-cp);float sg=pow(max(dot(v,sun),0.),6.);vec3 fc=mix(fogc,fogw,sg);
 c=mix(c,fc,fg);float lo=smoothstep(-6.,-24.,W.z+1.5*sin(W.x*.11+t*.13)+1.2*sin(W.x*.27-t*.09))*mist;c=mix(c,fogc*.75,lo);o=vec4(c,1);}''')
BAKE=Pass("""uniform sampler2D ht;uniform vec4 ext;uniform vec3 sun;
float H(vec2 p){return texture(ht,(p-ext.xz)/(ext.yw-ext.xz)*(1.-1./vec2(1400,420))+.5/vec2(1400,420)).r;}
void main(){vec2 p=mix(ext.xz,ext.yw,uv);vec2 e=vec2(.13,0);vec3 n=normalize(vec3(H(p-e.xy)-H(p+e.xy),H(p-e.yx)-H(p+e.yx),2.*e.x));float sh=1.,tt=.4;vec3 W=vec3(p,H(p));
for(int i=0;i<110;i++){vec3 q=W+sun*tt;if(q.y<ext.z||q.y>ext.w||q.x<ext.x||q.x>ext.y)break;float g=q.z-H(q.xy);sh=min(sh,.5+g*7./tt);if(sh<0.)break;tt+=clamp(g*.5,.35,4.);}o=vec4(n,clamp(sh,0.,1.));}""")
bt=ctx.texture((2100,840),4,dtype='f2');bt.filter=(moderngl.LINEAR,)*2;bt.repeat_x=bt.repeat_y=False;btf=ctx.framebuffer([bt]);_bs=[None]
def bake(s):
    k=tuple(np.round(s,4))
    if _bs[0]!=k: ctx.disable(moderngl.BLEND);BAKE(btf,ht=ht,ext=(X0,X1,Y0,Y1),sun=s);_bs[0]=k
def mesh():
    st=2;ix=np.r_[np.arange(0,NX-1,2),NX-1];iy=np.r_[np.arange(0,NY-1,2),NY-1];X,Y=np.meshgrid(gx[ix],gy[iy]);v=np.stack([X,Y,np.ones_like(X)],-1).reshape(-1,3);nx,ny=len(ix),len(iy)
    a=(np.arange(ny-1)[:,None]*nx+np.arange(nx-1)).ravel();idx=np.stack([a,a+1,a+nx,a+nx,a+1,a+nx+1],1).ravel()
    def wall(px,py): t=np.stack([px,py,np.full(len(px),2.)],-1);b=np.stack([px,py,np.zeros(len(px))],-1);return np.concatenate([t,b])
    for w in(wall(gx,np.full(NX,Y0)),wall(gx,np.full(NX,-2.5)),wall(np.full(NY,X1),gy),wall(np.full(NY,X0),gy)):
        o=len(v);m=len(w)//2;a=o+np.arange(m-1);idx=np.concatenate([idx,np.stack([a,a+1,a+m,a+m,a+1,a+m+1],1).ravel()]);v=np.concatenate([v,w])
    return v.astype('f4'),idx.astype('i4')
v_,i_=mesh();CUTS=(-13.,-2.5)
tva=ctx.vertex_array(TPG,[(ctx.buffer(v_.tobytes()),'3f','p')],ctx.buffer(i_.tobytes()))
msf=ctx.framebuffer([ctx.renderbuffer((W,H),4,samples=4,dtype='f2')],ctx.depth_renderbuffer((W,H),samples=4))
SKY=Pass('''uniform mat3 R;uniform float f,star,t;uniform vec3 sun,fogc,fogw,zen,sc;
float h(vec3 p){p=fract(p*.1031);p+=dot(p,p.zyx+31.32);return fract((p.x+p.y)*p.z);}
void main(){vec2 s=(uv-.5)*vec2(1920,1080);vec3 v=normalize(R[0]*s.x+R[1]*s.y+R[2]*f);float e=max(v.z,0.);vec3 c=mix(fogc,zen,1.-exp(-e*3.6));float sd=max(dot(v,sun),0.);c=mix(c,fogw,pow(sd,6.)*exp(-e*2.5)*.9);c+=sc*(pow(sd,900.)*1.2+pow(sd,60.)*.05);
 vec3 q=v*230.;vec3 i=floor(q);float r=h(i);if(r>.9965){vec3 g=fract(q)-.5;c+=star*vec3(.9,.95,1.)*exp(-dot(g,g)*26.)*(r-.9965)*600.*smoothstep(.02,.35,v.z);}
 c=mix(c,fogc*.75,smoothstep(.02,-.22,v.z));o=vec4(c,1);}''')
DUSK=dict(sun=(.80,-.36,.34),sc=(2.5,1.40,.70),amb=(.085,.13,.27),fogc=(.060,.075,.14),fogw=(.85,.34,.13),zen=(.006,.012,.042),star=.9,fd=620.)
class C3(Cam): # z up
    def __init__(s,pos,tgt,fov=35): super().__init__(pos,tgt,fov,(0,0,1))
def terrain(cam,t=0,mist=1.,cut=-2.5,**k):
    q={**DUSK,**k};s=np.array(q['sun'],float);s/=np.linalg.norm(s);R=cam.R;bake(s)
    ctx.disable(moderngl.BLEND);(lambda *a,**k:0)(fb,R=R.T,f=float(cam.f),star=q['star'],t=0.,sun=s,fogc=q['fogc'],fogw=q['fogw'],zen=q['zen'],sc=q['sc'])
    msf.use();msf.clear(depth=1.0)
    SKY(msf,R=R.T,f=float(cam.f),star=q['star'],t=0.,sun=s,fogc=q['fogc'],fogw=q['fogw'],zen=q['zen'],sc=q['sc'])
    ctx.enable(moderngl.DEPTH_TEST)
    P=TPG;ht.use(0);rk.use(1);bt.use(2)
    for n,v in dict(ht=0,rk=1,bt=2,ext=(X0,X1,Y0,Y1),R=tuple(R.T.ravel()),cp=tuple(cam.pos),f=float(cam.f),sun=tuple(s),sc=q['sc'],amb=q['amb'],fogc=q['fogc'],fogw=q['fogw'],fd=q['fd'],mist=mist,t=t,cut=cut).items():
        if n in P: P[n]=v
    msf.depth_mask=True;msf.use();tva.render(moderngl.TRIANGLES);ctx.disable(moderngl.DEPTH_TEST);ctx.copy_framebuffer(fb,msf);fb.use();add()
STAB=[(a,z) for a in range(1,239) for z in [min((phys.m(a,z),z) for (q,z) in D if q==a)[1]]]
BEAD=np.array([pos(a,z) for a,z in STAB])
if __name__=='__main__':
    import time;S=Image.new('RGB',(1920,1620));print('H,U',pos(1,1),pos(4,2),pos(56,26),pos(235,92),pos(141,56),pos(92,36),HG.max())
    V=[((92,-150,46),(88,8,14),36),((92,-90,16),(80,20,14),45),((120,-4,11),(30,2,14),45),((36,-34,52),(60,6,8),45),((160,-26,14),(120,0,4),40),((60,-60,14),(38,0,18),45)]
    for i,(a,b,f) in enumerate(V):
        t0=time.time();begin();c=C3(a,b,f);terrain(c);ctx.finish();t1=time.time();k=vis(c,BEAD);t2=time.time();balls(c,BEAD[k]+[0,0,.3],.32,(1.,.62,.22),emit=.5);finish(i);im=read();print(t1-t0,t2-t1,time.time()-t2);S.paste(Image.fromarray(im).resize((960,540),Image.LANCZOS),(i%2*960,i//2*540))
    S.save('/tmp/terr.jpg')
