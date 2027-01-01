# small mesh renderer on top of eng.py: tubes, balls, boxes, rods, a glossy table with true mirror image, volume view of the lattice
from eng import *
from eng import _tc
MS=ctx.renderbuffer((W,H),4,samples=4,dtype='f2');MD=ctx.depth_renderbuffer((W,H),samples=4);msf=ctx.framebuffer([MS],MD)
RT=tex(W,H);rf=ctx.framebuffer([RT]);MT=tex(W,H);mf=ctx.framebuffer([MT])
ENV='''uniform vec3 kc,rc;uniform float kg;
vec3 env(vec3 d,float r){vec3 c=mix(vec3(.010,.010,.013),vec3(.035,.042,.062),smoothstep(-.3,1.,d.y));
 vec3 L=normalize(vec3(-.55,.75,.45)),u=normalize(cross(L,vec3(0,1,0))),v=cross(u,L);float z=dot(d,L);if(z>0.){vec2 q=vec2(dot(d,u),dot(d,v))/z;float e=.02+r*.7;vec2 a=smoothstep(vec2(.50,.34)+e,vec2(.50,.34)-e,abs(q));c+=a.x*a.y*kc*(5./(1.+4.*r));}
 float s=smoothstep(.09+r*.5,0.,abs(dot(d,normalize(vec3(.92,.12,-.25)))-.86));c+=s*rc*(1.6/(1.+3.*r));return c*kg;}
'''
MP=ctx.program(vertex_shader='''#version 330
in vec3 p;in vec3 n;in vec2 t;uniform mat4 M;uniform mat3 Nm;uniform vec3 cp;uniform mat3 cr;uniform float cf,fy;out vec3 P,N;out vec2 T;
void main(){vec4 w=M*vec4(p,1);P=w.xyz;P.y*=fy;N=Nm*n;N.y*=fy;T=t;vec3 q=P-cp;vec3 v=cr*q;gl_Position=vec4(v.x*cf/960.,v.y*cf/540.,v.z*1.0004-.08,v.z);}''',
fragment_shader='#version 330\nin vec3 P,N;in vec2 T;out vec4 o;uniform vec3 cp,col,em;uniform float mt,ro,al,flow,tm,fy,fogd,rim;'+ENV+'''
void main(){if(fy<0.&&P.y>0.)discard;vec3 n=normalize(N),v=normalize(P-cp);if(dot(n,v)>0.)n=-n;float c=-dot(n,v);float fr=pow(1.-c,5.);vec3 r=reflect(v,n);r.y*=fy;vec3 m=n;m.y*=fy;
 vec3 L=normalize(vec3(-.55,.75,.45));vec3 df=col*(kc*max(dot(m,L)*.8+.2,0.)*.75+rc*max(dot(m,vec3(.92,.12,-.25)),0.)*.25+vec3(.03,.035,.05))*kg;
 vec3 F0=mix(vec3(.04),col,mt);vec3 F=F0+(1.-F0)*fr;vec3 k=df*(1.-mt)+env(r,ro)*F;float a=al;
 if(flow>0.){float s=T.x;float w=pow(.5+.5*sin(s*6.2832*3.-tm*4.+T.y*5.),6.)+.6*pow(.5+.5*sin(s*6.2832*5.+tm*2.7+T.y*9.),10.);float h=c*c;float lp=.5+.5*m.y;k=env(r,.12)*(.05+.7*fr)+col*(.035+.16*h+.10*lp)*flow+em*(.10+1.15*w)*pow(c,5.)*flow+col*pow(1.-c,3.)*.55*flow;}
 else {k+=em*mix(1.,c*c,.5);k+=rim*col*pow(1.-c,2.5);if(al<1.)a=al+(1.-al)*fr*.7;}
 k=min(k,vec3(6.));float fg=exp(-max(length(P-cp)-fogd,0.)*.05);o=vec4(k*a*fg,a);}''')
_vb={}
def mesh(k,v,i): 
    b=ctx.buffer(np.asarray(v,'f4').tobytes());x=ctx.buffer(np.asarray(i,'i4').tobytes());_vb[k]=ctx.vertex_array(MP,[(b,'3f 3f 2f','p','n','t')],x)
def grid(P,N,T): # (a,b,3)
    a,b=P.shape[:2];i=np.arange(a*b).reshape(a,b);f=np.stack([i[:-1,:-1],i[1:,:-1],i[:-1,1:],i[:-1,1:],i[1:,:-1],i[1:,1:]],-1).ravel();return np.concatenate([P,N,T],-1).reshape(-1,8),f
th,ph=np.meshgrid(np.linspace(0,np.pi,33),np.linspace(0,2*np.pi,49),indexing='ij');S_=np.stack([np.sin(th)*np.cos(ph),np.cos(th),np.sin(th)*np.sin(ph)],-1);Z2=np.zeros(S_.shape[:2]+(2,))
mesh('ball',*grid(S_,S_,Z2))
def _join(L):
    V=[];I=[];n=0
    for v,i in L: V.append(v);I.append(i+n);n+=len(v)
    return np.concatenate(V),np.concatenate(I)
def boxgrid(hx,hy,hz,r):
    L=[];h=np.array([hx,hy,hz])
    def ax1(H): a=np.linspace(0,1,6);return np.r_[-H+r*a,H-r*a[::-1]]
    for ax in range(3):
        for s in(-1,1):
            u,v=np.meshgrid(ax1(h[(ax+1)%3]),ax1(h[(ax+2)%3]),indexing='ij');c=np.zeros(u.shape+(3,));c[...,ax]=s*h[ax];c[...,(ax+1)%3]=u;c[...,(ax+2)%3]=v
            core=np.clip(c,-(h-r),h-r);g=c-core;N=g/np.linalg.norm(g,axis=-1,keepdims=True);L.append(grid(core+N*r,N,np.zeros(u.shape+(2,))))
    return _join(L)
def lathe(pts,n=64): # profile (radius,height) with sharp facets allowed
    pts=np.array(pts,float);L=[];a=np.linspace(0,2*np.pi,n+1)
    for (r0,y0),(r1,y1) in zip(pts[:-1],pts[1:]):
        nr=np.array([y1-y0,r0-r1]);nr=nr/(np.linalg.norm(nr)+1e-9);R=np.array([r0,r1])[:,None];Y=np.array([y0,y1])[:,None]
        P=np.stack([R*np.cos(a),Y+0*a,R*np.sin(a)],-1);N=np.stack([nr[0]*np.cos(a)+0*R,nr[1]+0*a+0*R,nr[0]*np.sin(a)+0*R],-1);L.append(grid(P,N,np.zeros((2,n+1,2))))
    return _join(L)
mesh('rod',*lathe([(0,-.5),(1,-.5),(1,.5),(0,.5)]))
dvb=ctx.buffer(reserve=40<<20,dynamic=True);dib=ctx.buffer(reserve=16<<20,dynamic=True);dva=ctx.vertex_array(MP,[(dvb,'3f 3f 2f','p','n','t')],dib)
def tubes(C,r,ns=10):
    """C (k,n,3) curves, r scalar or (k,n): mesh of round tubes (parallel frames)"""
    C=np.asarray(C,float);k,n=C.shape[:2];T=np.gradient(C,axis=1);T/=np.linalg.norm(T,axis=-1,keepdims=True)+1e-9;U=np.zeros_like(C);u=np.cross(T[:,0],[.31,.87,.38]);u/=np.linalg.norm(u,axis=-1,keepdims=True)
    for j in range(n):
        u=u-(u*T[:,j]).sum(-1,keepdims=True)*T[:,j];u/=np.linalg.norm(u,axis=-1,keepdims=True)+1e-9;U[:,j]=u
    B=np.cross(T,U);a=np.linspace(0,2*np.pi,ns+1);r=np.broadcast_to(np.asarray(r,float),(k,n));Nn=U[:,:,None]*np.cos(a)[:,None]+B[:,:,None]*np.sin(a)[:,None];P=C[:,:,None]+Nn*r[:,:,None,None]
    t=np.stack(np.broadcast_arrays(np.linspace(0,1,n)[None,:,None],(np.arange(k)*.618%1)[:,None,None]+0*a),-1);v=np.concatenate([P,Nn,t],-1).reshape(-1,8).astype('f4')
    i=np.arange(k*n*(ns+1)).reshape(k,n,ns+1);f=np.stack([i[:,:-1,:-1],i[:,1:,:-1],i[:,:-1,1:],i[:,:-1,1:],i[:,1:,:-1],i[:,1:,1:]],-1).ravel().astype('i4');return v,f
def rot(ax,an):
    ax=np.array(ax,float);ax/=np.linalg.norm(ax);K=np.array([[0,-ax[2],ax[1]],[ax[2],0,-ax[0]],[-ax[1],ax[0],0]]);return np.eye(3)+np.sin(an)*K+(1-np.cos(an))*K@K
def M4(p=(0,0,0),s=1.,R=np.eye(3)): m=np.eye(4);m[:3,:3]=np.asarray(R)*np.asarray(s,float);m[:3,3]=p;return m
def rodM(a,b,r): # unit rod from a to b
    a,b=np.array(a,float),np.array(b,float);d=b-a;L=np.linalg.norm(d);y=d/L;x=np.cross(y,[.3,.1,.95]);x/=np.linalg.norm(x);z=np.cross(x,y);return M4((a+b)/2,(r,L,r),np.stack([x,y,z],1))
class Scene:
    def __init__(s,cam,key=(1.,.93,.84),cool=(.45,.65,1.),kg=1.,tm=0.,fog=200.): s.c=cam;s.L=[];s.T=[];s.u=dict(kc=key,rc=cool,kg=float(kg),tm=float(tm),fogd=float(fog))
    def add(s,k,M,col,em=(0,0,0),mt=0.,ro=.3,al=1.,flow=0.,rim=0.): (s.L if al>=1 else s.T).append((k,M,tuple(map(float,col)),tuple(map(float,em)),float(mt),float(ro),float(al),float(flow),float(rim)));return s
    def tube(s,C,r,col,em=(0,0,0),ns=10,**k): return s.add(tubes(C,r,ns),np.eye(4),col,em,**k)
    def ball(s,p,r,col,**k): return s.add('ball',M4(p,r),col,**k)
    def rod(s,a,b,r,col,**k): return s.add('rod',rodM(a,b,r),col,**k)
    def _go(s,fy):
        c=s.c;MP['cp']=tuple(c.pos);MP['cr']=tuple(c.R.T.ravel());MP['cf']=float(c.f);MP['fy']=float(fy)
        for k,v in s.u.items():
            if k in MP: MP[k]=v
        msf.use();msf.clear(0,0,0,0,depth=1.);ctx.enable(moderngl.DEPTH_TEST);ctx.enable(moderngl.BLEND);ctx.blend_func=(moderngl.ONE,moderngl.ONE_MINUS_SRC_ALPHA)
        for j,q_ in enumerate(s.L+sorted(s.T,key=lambda q:-np.linalg.norm(q[1][:3,3]-c.pos))):
            k,M,col,em,mt,ro,al,flow,rim=q_;msf.depth_mask=j<len(s.L)
            MP['M']=tuple(M.T.ravel());MP['Nm']=tuple(np.linalg.inv(M[:3,:3]).ravel());MP['col']=col;MP['em']=em;MP['mt']=mt;MP['ro']=ro;MP['al']=al;MP['flow']=flow;MP['rim']=rim
            if isinstance(k,str): _vb[k].render()
            else: dvb.orphan();dvb.write(k[0].tobytes());dib.orphan();dib.write(k[1].tobytes());dva.render(vertices=len(k[1]))
        msf.depth_mask=True;ctx.disable(moderngl.DEPTH_TEST)
    def draw(s,floor=None,g=1.,glows=()):
        """floor: None or dict(y=0 plane) pool=light pool centre x,z,radius; col"""
        if floor is not None:
            s._go(-1.);ctx.copy_framebuffer(mf,msf);ctx.disable(moderngl.BLEND);f=dict(pool=(0,0,7),col=(.055,.045,.042),refl=.55,ao=np.zeros((8,4)));f.update(floor);ao=np.zeros((8,4));A=np.array(f['ao'],float).reshape(-1,4)[:8];ao[:len(A)]=A
            if 'ao' in FL.p: FL.p['ao'].write(ao.astype('f4').tobytes())
            fb.use();add();FL(fb,m=MT,pool=f['pool'],col=f['col'],refl=float(f['refl']),kg=float(s.u['kg']),kc=s.u['kc'],g=float(g),cp=s.c.pos,cr=s.c.R.T,cf=float(s.c.f))
        for p,R,c in glows: xy,z=s.c(np.array(p,float));blob(xy[0],xy[1],R*s.c.f/z*.5,R*s.c.f/z*.5,np.array(c,float))
        s._go(1.);ctx.copy_framebuffer(rf,msf);fb.use();add();BLT(fb,s=RT,g=float(g))
BLT=Pass('uniform sampler2D s;uniform float g;void main(){o=texture(s,uv)*g;}')
FL=Pass('''uniform sampler2D m;uniform vec3 pool,col,kc,cp;uniform mat3 cr;uniform float cf,refl,kg,g;uniform vec4 ao[8];
float h(vec2 p){return fract(sin(dot(p,vec2(12.98,78.23)))*43758.5);}float vn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
void main(){vec2 q=(uv-.5)*vec2(1920,1080);vec3 d=normalize(cr[0]*q.x+cr[1]*q.y+cr[2]*cf);if(d.y>-1e-3){o=vec4(0);return;}float s=-cp.y/d.y;vec3 p=cp+d*s;
 float gr=.8+.25*vn(p.xz*vec2(1.2,26.))+.15*vn(p.xz*vec2(5.,120.));float r=length((p.xz-pool.xy))/pool.z;vec3 c=col*gr*kc*kg*exp(-r*r)*1.2;
 float k=1.;for(int i=0;i<8;i++)if(ao[i].z>0.){vec2 e=(p.xz-ao[i].xy)/ao[i].zw;k*=1.-.75*exp(-dot(e,e)*1.6);}c*=k;
 float fr=.06+.94*pow(1.-max(-d.y,0.),4.);vec3 R=vec3(0);float w=0.;for(int i=0;i<9;i++){vec2 e=vec2(i%3-1,i/3-1)*vec2(2.2,3.4)/vec2(1920,1080);R+=texture(m,uv+e).rgb;w+=1.;}
 c+=R/w*refl*(.35+fr);o=vec4(c*exp(-max(s-14.,0.)*.09)*g,g);}''')
# flat lettering lying on a surface
DP=ctx.program(vertex_shader='#version 330\nin vec4 p;in vec2 t;out vec2 u;void main(){u=t;gl_Position=p;}',fragment_shader='#version 330\nin vec2 u;out vec4 o;uniform sampler2D s;uniform vec4 c;void main(){float a=texture(s,u).r*c.a;o=vec4(c.rgb*a,a);}')
db=ctx.buffer(reserve=96,dynamic=True);da=ctx.vertex_array(DP,[(db,'4f 2f','p','t')])
def decal(cam,s,p,ux,uy,h,col=(1,1,1),a=1.,f='ib'):
    k=(s,160,f,0.);
    if k not in _tc: _tc[k]=mktext(*k)
    t=_tc[k][0];w=h*t.width/t.height;p,ux,uy=[np.array(z,float) for z in(p,ux,uy)];v=[]
    for sx,sy in((-.5,.5),(.5,.5),(-.5,-.5),(.5,-.5)):
        z=(p+ux*w*sx+uy*h*sy-cam.pos)@cam.R.T;v+=[z[0]*cam.f/960,z[1]*cam.f/540,0,z[2],sx+.5,.5-sy]
    db.write(np.array(v,'f4').tobytes());fb.use();add();t.use(0);DP['s']=0;DP['c']=tuple(col)+(float(a),);da.render(moderngl.TRIANGLE_STRIP,4)
