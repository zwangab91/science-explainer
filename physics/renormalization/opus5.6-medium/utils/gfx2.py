from core import *
from core import _bq,_tri
from sims import *
import moderngl,json
def arrows(p,d,col,wd=2.5,a=1.,head=12.,mn=1.5):
    p=np.asarray(p,float);d=np.asarray(d,float);L=np.linalg.norm(d,axis=1);ok=L>mn;p,d,L=p[ok],d[ok],L[ok]
    if not len(p):return
    n0=len(ok);w_=lambda v,k:np.broadcast_to(np.asarray(v,float),(n0,k) if k>1 else (n0,))[ok]
    col=w_(col,3);a=w_(a,1);u=d/L[:,None];n=np.stack([-u[:,1],u[:,0]],1);h=np.minimum(head,L*.55)[:,None];wd=np.minimum(wd,.35*L)[:,None];p=p-d/2;e=p+d;b=e-u*h
    v=np.zeros((len(p),9,8));q=[p-n*wd,b-n*wd,p+n*wd,p+n*wd,b-n*wd,b+n*wd,e,b+n*h*.6,b-n*h*.6]
    for i,x in enumerate(q):v[:,i,:2]=x
    v[...,2:5]=(col*a[:,None])[:,None];v[...,5]=a[:,None];raw(v,0)
TILE=Pass('''uniform sampler2D s;uniform vec4 v,b;uniform vec2 n;uniform float k,sc,near,gap;uniform vec3 ca,cb;
void main(){vec2 p=gl_FragCoord.xy;p.y=1080.-p.y;vec2 w=v.xy+(p-v.zw)*near;vec2 u=(w-b.xy)/b.zw;if(u.x<0.||u.y<0.||u.x>=n.x||u.y>=n.y)discard;vec2 f=fract(u);float g=texelFetch(s,ivec2(u),0).r;if(gap<0.)g=texture(s,u/n).r;float a=clamp(abs(g)*sc,0.,1.);
 vec3 c=mix(vec3(.003,.005,.010),g>0.?ca:cb,a);float e=max(gap,0.);c*=1.-.55*(1.-smoothstep(0.,e+.001,min(min(f.x,1.-f.x),min(f.y,1.-f.y))))*step(.001,e);o=vec4(c*k,k);}''')
cAM=np.array([.50,.20,.03]);cBL=np.array([.03,.19,.50])
class View:
    """cx,cy world centre (y up), w world width over px pixels centred at (X,Y)"""
    def __init__(s,cx,cy,w,X=960,Y=540,px=1920): s.cx,s.cy,s.k,s.X,s.Y=cx,cy,px/w,X,Y
    def __call__(s,x,y): return np.stack([s.X+(np.asarray(x,float)-s.cx)*s.k,s.Y-(np.asarray(y,float)-s.cy)*s.k],-1)
def tiles(V,A,x0,y0,bx,by,k,sc,gap=.04):
    """A[j,i] signed, tile origin x0,y0 world (y up)"""
    ny,nx=A.shape;t=ctx.texture((nx,ny),1,A.astype('f4').tobytes(),dtype='f4');t.filter=(moderngl.NEAREST,)*2 if gap>=0 else (moderngl.LINEAR,)*2;t.repeat_x=t.repeat_y=False
    # world y up: shader w.y = cy' in flipped coordinates -> use negative y
    fb.use();add();TILE(fb,s=t,v=(V.cx,-V.cy,V.X,V.Y),near=1/V.k,b=(x0,-(y0),bx,-by),n=(nx,ny),k=float(k),sc=float(sc),gap=float(gap),ca=tuple(cAM),cb=tuple(cBL));t.release()
# ---------- dye
class Dye:
    """streak lines from both shoulders of the post. frames at 30 fps over [t0,t0+n/30], speed: units of D/U per second"""
    def __init__(s,name,F,T0,rate,n,pre=11.,per=26,seed=1,rel=.56,band=.035):
        import os;f=f'cache/dye_{name}.npz';s.rate,s.T0,s.n=rate,T0,n
        if not os.path.exists(f):
            r=np.random.default_rng(seed);dt=rate/30;m=int(pre/dt);X=np.zeros((0,2));out=[];side=np.zeros(0);ix=[]
            for i in range(-m,n):
                t=T0+i*dt;V=F.vel(t);k=per
                new=np.concatenate([np.stack([r.uniform(-.05,.05,k),sg*(rel+r.normal(0,band,k))],1) for sg in(1,-1)]);X=np.concatenate([X,new]);side=np.concatenate([side,np.repeat([1.,-1.],k)])
                V2=F.vel(t+dt/2);a=F.samp(V,X);X=X+dt*F.samp(V2,X+a*dt/2);X+=r.normal(0,.0012,X.shape)
                ok=X[:,0]<10.2;X,side=X[ok],side[ok]
                if i>=0:out.append(np.concatenate([X,side[:,None]],1).astype('f2'));ix.append(len(X))
            np.savez(f,X=np.concatenate(out),n=ix)
        z=np.load(f);s.X=z['X'];s.i=np.concatenate([[0],np.cumsum(z['n'])])
    def draw(s,V,fr,k=1.,r=None):
        fr=int(np.clip(fr,0,s.n-1));P=s.X[s.i[fr]:s.i[fr+1]].astype(float);xy=V(P[:,0],P[:,1]);r=max(2.4,V.k*.022) if r is None else r;fd=ss(-.1,.5,P[:,0])*.7+.3
        c=np.where(P[:,2:3]>0,[[1.,.44,.08]],[[.10,.52,1.]]);dots(xy,r*1.5,c*(.55*k*fd)[:,None]);
def disc(V,k=1.):
    x,y=V(0,0);R=V.k*.5;q=k*k;dots([[x,y]],R+3,[[.55*q,.62*q,.72*q]],3,k);dots([[x,y]],R*.97,[[.075*q,.09*q,.12*q]],3,k);dots([[x-R*.25,y-R*.3]],R*.9,[[.05*q,.06*q,.075*q]],2)
# ---------- molecules with true depth
_md=ctx.depth_renderbuffer((W,H));_mt=tex(W,H);_mz=tex(W,H,1,'f4');mfb=ctx.framebuffer([_mt,_mz],_md)
MP=ctx.program(vertex_shader='''#version 330
in vec2 q;in vec4 pos;in vec4 col;out vec2 E;flat out vec4 P;flat out vec4 C;uniform float F;uniform vec2 ofs;
void main(){P=pos;C=col;float r=pos.w*1.12;vec2 p=pos.xy+q*r;E=q*1.12;float z=pos.z;gl_Position=vec4((p*F/z*vec2(1./960.,1./540.)+ofs)*z,0.,z);}''',
fragment_shader='''#version 330
in vec2 E;flat in vec4 P;flat in vec4 C;layout(location=0) out vec4 o;layout(location=1) out vec4 oz;uniform vec2 zr;uniform float expo;
void main(){float r2=dot(E,E);if(r2>1.)discard;vec3 n=vec3(E,sqrt(1.-r2));float z=P.z-n.z*P.w;gl_FragDepth=clamp((z-.02)/12.,0.,1.);
 vec3 L=normalize(vec3(-.5,.75,.6)),L2=normalize(vec3(.8,-.3,.3));float d=max(0.,dot(n,L)*.7+.3);float f=pow(1.-n.z,3.);float sp=pow(max(0.,dot(reflect(vec3(0,0,-1),n),L)),45.);
 vec3 c=C.rgb*(.10+1.05*d*d)+C.rgb*vec3(.4,.7,1.)*max(0.,dot(n,L2))*.4+vec3(.35,.6,.9)*f*.35+vec3(1)*sp*.55;c*=mix(1.,.45,smoothstep(.75,1.,sqrt(r2))*.8);
 float fg=smoothstep(zr.x,zr.y,z);c=mix(c,vec3(.010,.045,.075),fg);o=vec4(c*expo,1);oz=vec4(z);}''')
_mbi=ctx.buffer(reserve=4<<20,dynamic=True);_mv=ctx.vertex_array(MP,[(_bq,'2f','q'),(_mbi,'4f 4f/i','pos','col')])
DOF=Pass('''uniform sampler2D s,z;uniform float foc,ap,k;void main(){vec4 c=vec4(0);float w=0.;float z0=texture(z,uv).r;float c0=min(ap*abs(1./max(z0,.05)-1./foc),26.);
 for(int i=0;i<40;i++){float a=float(i)*2.39996,r=sqrt((float(i)+.5)/40.)*max(c0,min(ap*.25,14.));vec2 d=vec2(cos(a),sin(a))*r;vec2 u=uv+d/vec2(1920.,1080.);float zz=texture(z,u).r;float cz=min(ap*abs(1./max(zz,.05)-1./foc),26.);float m=(zz<z0-.02||r<=c0+.6)?smoothstep(r-1.2,r+.4,max(cz,.8)):0.;if(i==0)m=1.;vec4 q=texture(s,u);c+=q*m;w+=m;}o=c/w*k;}''')
def mols(P,cam,k=1.,zr=(1.6,4.6),foc=1.5,ap=16.,expo=1.,ofs=(0,0),rect=None,hi=None):
    """P (m,3 atoms,3)"""
    q=(P.reshape(-1,3)-cam.pos)@cam.R.T;n=len(q)//3;r=np.tile([.150,.098,.098],n);c=np.tile([[.80,.05,.035],[.80,.83,.88],[.80,.83,.88]],(n,1))
    ok=(q[:,2]>.18)&(q[:,2]<zr[1]*1.03);d=np.concatenate([q,r[:,None],c,np.ones((len(q),1))],1)[ok].astype('f4')
    mfb.use();ctx.disable(moderngl.BLEND);ctx.enable(moderngl.DEPTH_TEST);_mt_c=(.010*expo,.045*expo,.075*expo,1);mfb.clear(*_mt_c,depth=1.);_mfix();MP['F']=cam.f;MP['zr']=zr;MP['expo']=expo;MP['ofs']=ofs
    _mbi.orphan(4<<20);_mbi.write(d.tobytes());_mv.render(moderngl.TRIANGLES,6,instances=len(d));ctx.disable(moderngl.DEPTH_TEST)
    fb.use();add()
    if rect:fb.scissor=rect
    DOF(fb,s=_mt,z=_mz,foc=foc,ap=ap,k=float(k));fb.scissor=None
_ff=ctx.framebuffer([_mz])
def _mfix(): # far depth where empty
    _ff.use();_ff.clear(9.,0,0,0);mfb.use()
def band(x,y,w,h,col=(0,0,0),a=.5):
    t=np.array([[x,y],[x+w,y]],float);raw(_tri(*[np.concatenate([p,np.tile([*[c*a for c in col],a,0,0],(2,1))],1) for p in(t,t+[0,h])]),0)
