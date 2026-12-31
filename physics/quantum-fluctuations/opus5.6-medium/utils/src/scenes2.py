from scenes1 import *
# ---------- FIELD
FD=np.load('fields.npy');FT=[]
for f in FD[:12]:
    t_=c.texture((512,512),1,f.tobytes(),dtype='f4');t_.filter=(mg.LINEAR,mg.LINEAR);FT.append(t_)
ZM=np.load('zoom.npy');ZT=c.texture_array((1024,1024,9),1,ZM.tobytes(),dtype='f4');ZT.filter=(mg.LINEAR,mg.LINEAR);del ZM
MN=300;gx=np.linspace(-1,1,MN);mv=np.stack(np.meshgrid(gx,gx,indexing='xy'),-1).reshape(-1,2).astype('f4')
ii=np.arange(MN*MN).reshape(MN,MN);tri=np.stack([ii[:-1,:-1],ii[:-1,1:],ii[1:,:-1],ii[1:,:-1],ii[:-1,1:],ii[1:,1:]],-1).reshape(-1).astype('i4')
HF='''uniform float L,wv,wo,t,sa,sb,zk,za;uniform sampler2D A,B;uniform sampler2DArray Z;
float b3(sampler2D s,vec2 q){return texture(s,q).r;}
float ht(vec2 p){float h=0;if(wv>0)h+=wv*(.30*sin(p.x*2.2-t*2.6)+wo*(.17*sin(dot(p,vec2(1.3,2.0))-t*2.815)+.10*sin(dot(p,vec2(-2.4,3.1))-t*4.626)));
 if(sa>0||sb>0){vec2 q=p/L*.115+.5;h+=sa*b3(A,q)+sb*b3(B,q);}
 if(za>0){vec2 q=p/(23.*exp2(zk))+.5;float l=zk*4.,f=floor(l);h+=za*mix(texture(Z,vec3(q,f)).r,texture(Z,vec3(q,min(f+1.,8.))).r,l-f);}return h;}
'''
MS=c.program(vertex_shader='#version 330\nin vec2 p;uniform mat4 VP;'+HF+'''out vec3 w,n;void main(){vec2 q=p*L;float e=L/150.;float h=ht(q);w=vec3(q.x,h,q.y);n=normalize(vec3(ht(q-vec2(e,0))-ht(q+vec2(e,0)),2*e,ht(q-vec2(0,e))-ht(q+vec2(0,e))));gl_Position=VP*vec4(w,1);}''',
fragment_shader='''#version 330
in vec3 w,n;out vec4 o;uniform vec3 eye;uniform float L,hs,am,grid,op,flash;uniform vec2 gs;
void main(){vec3 N=normalize(n),V=normalize(eye-w);if(dot(N,V)<0)N=-N;vec3 Lg=normalize(vec3(-.55,.55,-.65));float d=max(dot(N,Lg),0);float s=pow(max(dot(N,normalize(Lg+V)),0),40.);float fr=pow(1-max(dot(N,V),0),4);
 float u=clamp(w.y/hs,-1.6,1.6);vec3 up=mix(vec3(.03,.05,.09),vec3(.9,.36,.07),smoothstep(-.1,1.5,u));up=mix(up,vec3(.01,.02,.06),smoothstep(0.,-1.4,u));vec3 cool=vec3(.03,.06,.12);
 vec3 al=mix(cool,up,am);vec3 c=al*(.12+1.5*d)+vec3(1,.9,.75)*s*.16+vec3(.15,.3,.6)*fr*.5+am*vec3(1,.4,.08)*smoothstep(.6,1.8,u)*.35;
 vec2 g=abs(fract(w.xz/gs-.5)-.5)*gs/fwidth(w.xz);c+=grid*mix(vec3(.2,.4,.8),vec3(1,.6,.3),am)*(1-smoothstep(.4,1.4,min(g.x,g.y)))*.35;c*=1+flash*2.;
 float ed=smoothstep(1.,.62,length(w.xz)/L);o=vec4(c*ed*op,1);}''')
mva=c.vertex_array(MS,[(c.buffer(mv.tobytes()),'2f','p')],c.buffer(tri.tobytes()))
SLAB=FS(CAMG+'''uniform float L,sg,a;void main(){vec3 rd=ray();gl_FragDepth=0.;float t0=(3.5*sg-eye.y)/rd.y,t1=(-3.5*sg-eye.y)/rd.y;if(rd.y>-.01){o=vec4(0);return;}float dt=(t1-t0)/16.,g=0;for(int i=0;i<16;i++){vec3 p=eye+rd*(t0+(float(i)+.5)*dt);g+=exp(-.5*p.y*p.y/(sg*sg))*dt*smoothstep(1.,.62,length(p.xz)/L);}g/=sg;o=vec4(a*(vec3(.06,.22,.75)*g*.10+vec3(.35,.6,1)*g*g*.006),0);}''')
def surf(cam,L=5.,op=1.,hs=.3,am=0,grid=1.,gs=.25,flash=0,A=0,B_=1,**k):
    state(False,True);FT[A].use(0);FT[B_].use(1);ZT.use(2);d=dict(Z=2,wo=1.,wv=0.,t=0.,sa=0.,sb=0.,zk=0.,za=0.);d.update({a:float(b) for a,b in k.items()})
    setu(MS,dict(VP=cam.VP,eye=cam.e,L=float(L),op=float(op),hs=float(hs),am=float(am),grid=float(grid),gs=(gs,gs),flash=float(flash),A=0,B=1,**d));mva.render(mg.TRIANGLES)
def samp(i,p,L):
    q=(p/L*.115+.5)%1*512-.5;a=np.floor(q).astype(int);f=q-a;F=FD[i];g=lambda dx,dy:F[(a[:,1]+dy)%512,(a[:,0]+dx)%512]
    return (g(0,0)*(1-f[:,0])+g(1,0)*f[:,0])*(1-f[:,1])+(g(0,1)*(1-f[:,0])+g(1,1)*f[:,0])*f[:,1]
NG=41;gg=np.linspace(-5,5,NG);GP=np.stack(np.meshgrid(gg,gg),-1).reshape(-1,2);GR=np.hypot(*GP.T);GP=GP[GR<4.6];GF=1-ss(3.,4.7,np.hypot(*GP.T))
def wave(p,t,wo=1.):return .30*np.sin(p[:,0]*2.2-t*2.6)+wo*(.17*np.sin(p@[1.3,2.0]-t*2.815)+.10*np.sin(p@[-2.4,3.1]-t*4.626))
LK=np.array([132.9,134.5,135.95,137.45,138.15,138.75,139.3]);SG=.17
def field(t,mont=False):
    if mont:
        cam=Cam((1.2,1.7,5.0-.2*(t-225)),(0,0,0),36);k=int((t-225.3)/.45)%6+2;f=np.exp(-((t-225.3)%.45)*6)
        surf(cam,sa=.24,A=k,hs=.24,am=1,gs=.25,flash=f*.4);state(True,False);SLAB(**cam.u_(),L=5.,sg=.24,a=.10);return
    q=key(t,[(109,(0,1.2,6.2,0,.1,0,36)),(117,(-1.6,2.0,5.6,0,0,0,36)),(122,(-.9,1.5,3.8,0,.62,.3,36)),(123.6,(-.9,1.45,3.8,0,.62,.3,36)),(131,(1.0,1.5,4.6,0,0,0,36)),(139.8,(1.5,1.9,5.0,0,0,0,36))])
    cam=Cam(q[:3],q[3:6],q[6]);wv=ss(110,112,t)*(1-ss(124.8,127.0,t));mb=ss(117.3,118.6,t);cl=ss(129.0,130.4,t)
    lk=LK[LK<=t];n=len(lk);am=0;A=B_=0;sa=sb=0;fl=0
    if n:
        u=ss(0,.22,t-lk[-1]);A=n;B_=n-1 if n>1 else 0;sa=SG*u;sb=SG*(1-u) if n>1 else 0;am=1 if n>1 else u;fl=np.exp(-(t-lk[-1])*5)
    op=ss(109,110.5,t)
    rt=RR.t;wo=1-ss(128.2,129.6,rt)
    surf(cam,wv=wv,wo=wo,t=rt,sa=sa,sb=sb,A=A,B_=B_,hs=SG,am=am,op=op*(1-.55*mb*(1-am)),gs=.25,flash=fl*.5,grid=1+.6*mb)
    h=wave(GP,rt,wo)*wv
    if n:h=h+samp(A,GP,5.)*sa+(samp(B_,GP,5.)*sb if n>1 else 0)
    if mb>0:
        vis=mb*(1-ss(130.0,130.9,t)) if not n else fl*.0
        p=np.c_[GP[:,0],h+.02,GP[:,1]]
        if vis>0:points(cam,p,np.array([.95,.42,.12])*GF[:,None],.085*vis+.0005,1)
    rb=ss(129.4,130.2,rt)*(1-ss(133.2,134.0,rt))
    if rb>0:   # one ripple is one oscillator: same height, same clock
        hp=.30*np.sin(-rt*2.6)*wv;x=np.linspace(-.30,.30,50);bx_,by_=1.22,.48
        poly(np.c_[bx_+x,by_+2.6*x*x],np.array([.5,.68,1.])*1.5*rb,4)
        u=hp/.30*.22;points(None,[[(bx_+u)*9/16,by_+2.6*u*u+.045,0]],(AM*3.*rb)[None],52,depth=False)
        text('one ripple = one marble in a bowl',0,.885,40,rb,TA)
    prov('computed: waves of a field, all moving at the speed of light',env(rt,116,133.6));prov('computed: electric field of empty space, averaged over small patches',env(t,132.9,140.4))
    if cl>0:state(True,False);SLAB(**cam.u_(),L=5.,sg=float(.02+(SG-.02)*cl),a=float(cl*(.42 if not n else .10)))
    text('light: a ripple in the field',0,.885,40,env(t,113.6,117.2),TB);text('a marble at every point, joined by springs',0,.885,40,env(rt,123.6,129.2),TA)
    text('all light removed',0,.885,40,env(t,125.6,128.0),(.9,.9,.88));text('calmest state: not zero, a cloud',0,.885,40,env(t,129.0,131.9),TB)
    if n:text(f'look {n}',0,.885,40,env(t,132.9,140.0,.2,.4),TA)
def zoomf(t):
    k=2.0*ss(140.7,144.3,t);cam=Cam((1.5,1.9,5.0),(0,0,0),36);w=2**k   # rms of the averaged field grows as 1/size^2
    surf(cam,za=.034*w*w,zk=k,hs=.40,am=1,gs=.25,grid=.5)
    v=5490*w*w;v=int(round(v,-2 if v<1e4 else -3));text(f'patch {1/w:.2f} µm    jitter ±{v:,} volts per meter',0,.885,38,env(t,140.5,144.9,.4,.5),TA)
    prov('computed: size of the jitter grows as 1 / (patch size)²',env(t,140.5,144.9))
# ---------- MYTH
MR=np.random.default_rng(5);PR=[(144.4+i*.21,MR.uniform(-1.35,1.35),MR.uniform(-.6,.6),MR.uniform(0,6.28)) for i in range(29)]
def circ(x,y,r,wob=0,ph=0,n=40):
    a=np.linspace(0,2*np.pi,n);rr=r*(1+wob*np.sin(3*a+ph)+wob*.6*np.sin(5*a-ph));return np.c_[x+rr*np.cos(a),y+rr*np.sin(a)]
def myth(t):
    s=ss(149.6,150.8,t);sc=1-.52*s;ox,oy=-.0*s,.0;tt=min(t,150.3);out=1-ss(150.9,151.7,t);SK=np.array([.85,.82,.75])
    f=lambda P_:P_*sc+[ox,oy]
    if out>0:
        for a,x,y,th in PR:
            u=(tt-a)/1.5
            if 0<u<1:
                d=.24*np.sin(np.pi*u)**.7;r=.062*min(1,np.sin(np.pi*u)*2.2);j=int(tt*8)
                for sg in(-1,1):
                    cx,cy=x+sg*d*np.cos(th),y+sg*d*np.sin(th);col=(AM*1.6 if sg>0 else BLU*1.8)*out
                    poly(f(circ(cx,cy,r,.05,j*1.7+x*9)),col,3.);h=r*.45
                    lines(f(np.array([[cx-h,cy]])),f(np.array([[cx+h,cy]])),col,3.)
                    if sg>0:lines(f(np.array([[cx,cy-h]])),f(np.array([[cx,cy+h]])),col,3.)
                if u>.8:
                    for q in range(6):
                        an=q*1.047;v=np.array([np.cos(an),np.sin(an)]);lines(f(np.array([[x,y]])+v*.05),f(np.array([[x,y]])+v*(.05+.1*(u-.8)*5)),SK*out,2.4)
        if s>0:
            b=np.array([[-1.6,-.82],[1.6,-.82],[1.6,.82],[-1.6,.82],[-1.6,-.82]]);w=np.array([[0,.015],[.01,0],[0,-.01],[-.012,.01],[0,.015]]);poly(f(b+w),SK*s*out,3.)
            text('cartoon',0,-.53,50,ss(149.9,150.6,t)*out,(.9,.87,.8))
    g=ss(151.2,152.4,t)
    if g>0:
        x=np.linspace(-.62,.62,80);k=int(79*g)+1;y0=-.42;yb=lambda x:y0+2.3*x*x;xx=np.c_[x,yb(x)]
        poly(xx[40-k//2:40+k//2+1],np.array([.5,.6,.75])*1.1,3.2)
        for n in range(4):
            y=y0+.115*(2*n+1)*1.0;w=np.sqrt((y-y0)/2.3);a=ss(151.8+.15*n,152.4+.15*n,t);on=n==0
            lines([[-w*a,y]],[[w*a,y]],(BLU*(1.4+1.0*ss(152.5,153.2,t)) if on else np.array([.3,.34,.4])*.9),4. if on else 2.4)
        a=ss(152.4,153.4,t);state(True,False);CL(a=(0,y0+.115,.158,.05),b=(9,9,1,1),k=float(.55*a),cut=0.)
        text('the lowest energy there is',.30,y0+.10,42,ss(153.0,153.8,t),TB,al='l')
        d=ss(156.2,157.0,t)
        if d>0:
            ya=y0-.06;yy=np.linspace(ya,ya-.22*d,2);lines([[0,yy[0]]],[[0,yy[1]]],AM*1.5*d,3.2)
            if d>.6:
                lines([[0,yy[1]]],[[-.03,yy[1]+.04]],AM*1.5,3.2);lines([[0,yy[1]]],[[.03,yy[1]+.04]],AM*1.5,3.2)
            q=ss(156.8,157.3,t);lines([[-.07*q,ya-.27]],[[.07*q,ya-.27]],AM*1.5*q,5.);text('nothing lower, so nothing to extract',.22,ya-.15,38,ss(156.7,157.5,t),TA,al='l')
# ---------- LIGO
sr=np.random.default_rng(8);ST=sr.normal(size=(5000,3));ST/=np.linalg.norm(ST,axis=1,keepdims=True);ST=ST[ST[:,1]>.0]*90;SB=(sr.pareto(1.6,len(ST))+.25).clip(0,7)*.17;SCOL=np.array([1,.93,.85])+sr.normal(size=(len(ST),1))*np.array([.12,0,-.14])
def stars(cam,a=1.,mn=1.8):points(cam,ST+cam.e,SCOL*(SB*a)[:,None],.34,0,True,mn)
gl=np.linspace(-14,14,57)
GA=[];GB=[]
_u=np.linspace(-14,14,57)
for g_ in gl:
    GA+= [np.c_[_u[:-1],0*_u[1:],0*_u[1:]+g_],np.c_[0*_u[1:]+g_,0*_u[1:],_u[:-1]]];GB+=[np.c_[_u[1:],0*_u[1:],0*_u[1:]+g_],np.c_[0*_u[1:]+g_,0*_u[1:],_u[1:]]]
GA=np.concatenate(GA);GB=np.concatenate(GB)
NT=900;tx=np.linspace(-1.5,1.5,NT);nz=np.random.default_rng(21).normal(size=(6000,));nz=np.convolve(nz,np.exp(-np.linspace(-2,2,5)**2),'same');nz/=nz.std()
def chirp(x):
    u=np.clip(.75-x,.004,None);am=np.where(x<.75,np.clip(u,.06,9)**-.25,0)*np.where(x<.75,1,0);return .062*am*np.sin(-26*u**.625*2.4)*ss(-1.2,-.6,x)
def ligo(t):
    rt=RR.t;prov('schematic. Squeezing results: LIGO, Physical Review X, 2023',env(t,167.4,181.5))
    q=key(t,[(158.4,(-7,6.5,9.5,2.2,0,-2.0,38)),(166.2,(-3.8,2.6,5.8,1.6,.5,-1.6,38)),(172,(-3.8,3.0,6.4,1.6,-.6,-1.6,38)),(182,(-3.2,2.8,6.0,1.6,-.6,-1.6,38))])
    cam=Cam(q[:3],q[3:6],q[6]);dim=1-.86*ss(166.2,167.4,t);stars(cam,.8*(.25+.75*dim))
    def rp(P_):
        r=np.hypot(P_[:,0]-6,P_[:,2]+16);P_=P_.copy();P_[:,1]=-.12+.10*np.sin(r*1.3-rt*4.2)*env(t,161.2,167.5,1.2,1.5);return P_
    a,b=rp(GA),rp(GB);d=np.linalg.norm(a-[0,0,-1],axis=1);cc=np.exp(-(d/8)**2)[:,None]*np.array([.10,.17,.30])*1.3*(.35+.65*dim);k=np.clip((a[:,1:2]+.12)*9,0,1);lines(a,b,cc*(1+2.5*k),1.7,cam)
    pu=.9+.1*np.sin(t*3);LZ=np.array([1,.16,.06])
    o=np.array([[0,.12,0]]);ex=np.array([[7.5,.12,0]]);ez=np.array([[0,.12,-7.5]])
    for e in(ex,ez):
        lines(o,e,LZ*2.6*pu*dim,5,cam);lines(o,e,LZ*.5*dim,20,cam)
        for w in(-.09,.09):
            off=np.array([[0,0,w]]) if e is ex else np.array([[w,0,0]])
            for y in(.03,.21):lines(o+off+[0,y-.12,0],e+off+[0,y-.12,0],np.array([.35,.4,.5])*dim,2,cam)
    bx=[]
    for ce,s in((np.array([0,.2,0]),.38),(ex[0]+[0,.08,0],.22),(ez[0]+[0,.08,0],.22)):
        c8=np.array([[x,y,z] for x in(-1,1) for y in(-.6,.6) for z in(-1,1)])*s+ce
        for i in range(8):
            for j in(1,2,4):
                if not i&j:bx.append((c8[i],c8[i|j]))
    bx=np.array(bx);lines(bx[:,0],bx[:,1],np.array([.6,.68,.8])*dim*1.1,2.6,cam)
    # black holes far away
    v=env(t,161.4,166.6,.8,.8)
    if v>0:
        u=(t-161.4)/4.8;R=.42*(1-u*.8)**.5+.04;ph=2+9*u+16*u**3;cen=cam.e+22*(cam.f+cam.r*.50*cam.tf+cam.u*(.70)*cam.tf)
        for s in(0,np.pi):
            p=cen+3.4*R*np.array([np.cos(ph+s),.35*np.sin(ph+s),0]);n=60;an=np.linspace(0,6.283,n);ring=p+.50*(np.outer(np.cos(an),cam.r)+np.outer(np.sin(an),cam.u));poly(ring,np.array([1,.62,.3])*(1.6+1.2*np.sin(an-ph))[:,None]*v,5,cam)
        text('4 km',.74,-.26,36,env(t,164.9,167.0,.4,.4),(.85,.87,.9));text('LIGO',-.0,-.80,46,env(t,160.0,163.4),(.95,.95,.92))
    # trace
    tr=ss(166.4,167.6,t)
    if tr>0:
        sq=ss(172.0,174.2,t);sg=.105*(1-sq)+.105/1.9*sq;y0=.36
        i0=(t-166)*30;i=int(i0);ns=nz[(np.arange(NT)*2+i*37)%6000]*sg   # fresh noise each frame, same signal
        n2=nz[(np.arange(NT)*2+(i//2)*911)%6000]*sg
        ch=chirp(tx)*1.35;m=tx<=(-1.5+3*ss(166.4,168.0,t));y=(y0+ch+n2)[m]
        poly(np.c_[tx[m],y],AM*.9,2.2)
        poly(np.c_[tx,y0+ch],BLU*2.4*(.0+1.*ss(173.4,175.0,t)),3.4)
        text('jitter of empty space',-1.48,.88,38,env(t,167.4,172,.5,.5),TA,al='l')
        text('a distant collision',.80,.76,38,ss(174.2,175.2,t),TB)
        a=ss(171.6,172.6,t)
        if a>0:
            s=.642*ss(172.6,174.8,t);h=.075;x=.62;yc=-.42;b0=.12;s1,s2=b0*np.exp(-s),b0*np.exp(s);pair((-x,yc),(x,yc),s1,s2,h,a*(1-ss(177.7,178.5,t)))
            z=a*(1-ss(177.7,178.5,t))
            for cx,s_ in((-x,s1),(x,s2)):
                for q in(-1,1):bracket(cx+q*(2.35*s_+.03),yc,.17,0,z,AM*1.3 if cx<0 else BLU*1.5)
            text('the part they need',-x,yc-.29,38,z,TA);text('the part they don’t',x,yc-.29,38,z,TB)
        e=ss(178.0,178.8,t)
        if e>0:
            k=np.arange(33);xx=(k-16)*.075;new=k>=20;pp=np.where(new,ss(0,.35,t-178.5-(k-20)*.075),ss(0,.4,t-178.0-k*.01))
            points(None,np.c_[xx*9/16,np.full(33,-.38),0*xx],np.where(new[:,None],BLU*2.6,AM*1.7)*pp[:,None],32,depth=False)
            text('up to 65% more neutron-star collisions',0,-.58,48,ss(178.8,179.6,t),(.95,.95,.92))
# ---------- COSMOS
CM=np.load('sky.npy');CM=(CM/CM.std()).astype('f4');C3=c.texture((4096,2048),1,CM.tobytes(),dtype='f4');C3.build_mipmaps();C3.filter=(mg.LINEAR_MIPMAP_LINEAR,mg.LINEAR)
CMB=FS(CAMG+'''uniform sampler2D m;uniform float R,fl,a,cn;uniform float ry;
vec3 ramp(float x){vec3 c=mix(vec3(.05,.16,.52),vec3(.50,.62,.74),smoothstep(-2.2,-.1,x));c=mix(c,vec3(.95,.66,.36),smoothstep(-.1,.9,x));return mix(c,vec3(.80,.20,.03),smoothstep(.9,2.4,x));}
void main(){vec3 rd=ray();float b=dot(eye,rd),k=b*b-dot(eye,eye)+R*R;vec3 c=vec3(0);if(k>0){k=sqrt(k);float t=-b-k;bool in_=false;if(t<0){t=-b+k;in_=true;}if(t>0){vec3 p=(eye+rd*t)/R;float s=sin(ry),q=cos(ry);p.xz=vec2(q*p.x-s*p.z,s*p.x+q*p.z);float x=textureLod(m,vec2(atan(p.z,p.x)/6.2831853+.5,acos(clamp(p.y,-1,1))/3.14159265),max(0.,log2(.56*t/R))).r;c=ramp(x*cn)*.62;float f=abs(dot((eye+rd*t)/R,rd));c*=in_?1.:.25+.85*f;c+=fl*vec3(1,.9,.75)*(in_?.4:1.);}}
 float dd=length(cross(eye,rd));c+=fl*vec3(1,.8,.55)*exp(-dd*dd/(R*R*3.))*.6;o=vec4(c*a,1);}''')
def cmb(t):
    lr=key(t,[(181.8,[-3.6]),(186.7,[-2.3]),(190.8,[1.2]),(196,[1.7]),(204,[2.0])])[0];R=float(np.exp(lr));cam=Cam((0,0,3.2),(0,0,0),50-22*float(ss(191.5,198.5,t)))
    state(False,False);C3.use(0);CMB(**cam.u_(),m=0,R=R,fl=float((.55+.12*np.sin(t*7)*np.sin(t*11.3))*(1-ss(187.6,190.6,t))*ss(182.2,183.4,t)),a=float(ss(182.2,183.0,t)*(1-.35*ss(191.5,193,t)-.27*ss(198,199.2,t)*(1-ss(201,201.6,t)))),cn=float(.8+.35*ss(192,199,t)),ry=float((t-182)*.02))
    prov('simulated sky, standard cosmology (Planck 2018 values)',env(t,190.5,202.6))
    text('inflation',0,-.80,46,env(t,186.9,189.7),(.95,.93,.88))
    text('warmer and cooler by a few parts in 100,000',0,0,60,env(t,198.6,201.5),(.98,.97,.94))
_nb={}
def nb(i):
    if i not in _nb:
        if len(_nb)>3:_nb.pop(next(iter(_nb)))
        X=np.load('nb_x.npy',mmap_mode='r');D=np.load('nb_d.npy',mmap_mode='r');_nb[i]=(X[i].astype('f4')/65535,D[i].astype('f4'))
    return _nb[i]
def dens():
    X,D=nb(40);return X[np.argsort(D)[-300:]].mean(0)
_c=None;JIT=np.random.default_rng(9).normal(size=(128**3,3)).astype('f4')*.0045
def web(t):
    global _c
    f=6+34*np.clip((t-202.2)/9.0,0,1)**.75;i=min(int(f),39);w=f-i;x0,d0=nb(i);x1,d1=nb(i+1);dx=x1-x0;dx-=np.round(dx);x=x0+dx*w;d=d0*(1-w)+d1*w
    if _c is None:
        X,D=nb(40);k=np.argsort(D)[-1];_c=X[k]
    x=x+JIT[:len(x)]*(1-ss(203,208.5,t));x=(x-_c+.5)%1-.5
    q=key(t,[(201.8,[.86,.32]),(208.5,[.74,.28]),(213.2,[.10,.16])]);R=q[0];an=.5+.055*(t-202)
    cam=Cam((R*np.sin(an),q[1]*R,R*np.cos(an)),(0,0,0),44,near=.004,far=6);r=np.linalg.norm(x-cam.e,axis=1);g=ss(202,210,t)
    # density -> glow
    u=np.clip(d*(1+2.2*(1-g)),-.7,2.0);b=10**(u*.62)*.0062;col=np.where((u>.55)[:,None],BLU*(1-np.clip((u-.55)/.9,0,1))[:,None]+np.array([1,.62,.3])*np.clip((u-.55)/.9,0,1)[:,None]*1.2,BLU)
    m=r>.03;fade=np.clip((r-.03)/.12,0,1)*np.clip(1.5-r*.55,.15,1.2)*np.clip((.56-np.linalg.norm(x,axis=1))/.16,0,1);m&=fade>.01;points(cam,x[m],(col*(b*fade)[:,None])[m]*(4.6-1.6*g)*(1-.4*ss(208.5,213,t)),.0021,0,False,1.9)
AGE=lambda a:2/3/np.sqrt(.6847)*np.arcsinh(np.sqrt(.6847/.3153)*a**1.5)*977.8/67.36
_web=web
def web(t):
    _web(t);f=6+34*np.clip((t-202.2)/9.0,0,1)**.75;g=float(AGE(.03*(1/.03)**(f/40)));w=env(t,202.7,212.4)
    text(f'{g:.1f} billion years after the start',0,.885,40,w,TB)
    prov('gravity simulation, 2 million particles, about 480 million light-years across',w)
def spiral(n,seed,arms=2,tw=3.2):
    r_=np.random.default_rng(seed);nb_=int(n*.28);r=r_.exponential(.30,n);r=np.where(r>1.3,r_.uniform(.05,.6,n),r);a=r_.integers(0,arms,n)*2*np.pi/arms+tw*np.log(r+.12)+r_.normal(size=n)*(.33+.10*(r<.25));z=r_.normal(size=n)*.018
    P_=np.c_[r*np.cos(a),z,r*np.sin(a)];C_=np.outer(np.exp(-r*4.5),[1,.62,.32])*1.4+np.outer(1-np.exp(-r*3),[.32,.55,1.])*.75
    df=r_.random(n)<.35;an=r_.uniform(0,6.28,n);P_[df]=np.c_[r*np.cos(an),z,r*np.sin(an)][df];C_[df]*=.55
    hii=(r_.random(n)<.012)&~df&(r>.25);C_[hii]=[2.6,.7,.9]
    P_[:nb_]=r_.normal(size=(nb_,3))*[.09,.06,.09];C_[:nb_]=[.9,.58,.30]
    return P_,C_,r
GAL=[spiral(110000,1),spiral(9000,2,3,2.6),spiral(9000,3,2,4.)]
def rot(ax,ay,s):
    a=np.array([[1,0,0],[0,np.cos(ax),-np.sin(ax)],[0,np.sin(ax),np.cos(ax)]]);b=np.array([[np.cos(ay),0,np.sin(ay)],[0,1,0],[-np.sin(ay),0,np.cos(ay)]]);return (a@b).T*s
g2=np.random.default_rng(4);FG=[(g2.uniform(-9,9),g2.uniform(-5,5),g2.uniform(-30,-9),g2.uniform(-1.4,1.4),g2.uniform(0,6),g2.integers(1,3),g2.uniform(.5,1.1)) for _ in range(46)]
bgp=np.c_[g2.uniform(-60,60,2600),g2.uniform(-34,34,2600),g2.uniform(-70,-45,2600)];bgc=np.array([1,.8,.62])+g2.normal(size=(2600,1))*np.array([.2,0,-.25]);bgb=(g2.pareto(1.5,2600)+.2).clip(0,8)*.16
def gal(t):
    prov('illustration',env(t,212.6,223.4))
    u=(t-212);cam=Cam((.25*np.sin(u*.05),.35+.02*u,1.9+.42*u),(0,-.02,0),42,near=.02)
    points(cam,bgp,bgc*bgb[:,None],.12,0,False,2.0)
    for x,y,z,a,b,k,s in FG:
        P_,C_,_=GAL[k];points(cam,P_@rot(a,b,s)+[x,y,z],C_*.10,.05*s,0,False,1.4)
    P_,C_,r=GAL[0];an=-.10*u;points(cam,P_@rot(.38,an,1.)+[0,0,0],C_*.11,.012,0,False,1.7)
# ---------- END
def ball_e(t):
    cam=Cam((.3,2.4-.05*(t-223),3.4-.15*(t-223)),(0,.15,0),34);bowl(cam,None,.1,0,1,(SX,SY),CY,1)
def endt(t):
    text('Nothing is ever perfectly still.',0,.03,84,env(t,235.6,239.3,.8,.7),(.95,.94,.9),300,2)

# ---------- SAMPLING THE VACUUM (real time)
def sampling(t):
    k=int(np.floor((t-173.5)/.5));u=(t-173.5)-.5*k;cam=Cam((1.0,1.7,5.2-.05*(t-171)),(.45,.75,0),36)
    kk=k%12 if k>=0 else 0;b=ss(0,.12,u) if k>0 else 1;surf(cam,sa=SG*b,sb=SG*(1-b),A=kk,B_=(kk-1)%12,hs=SG,am=1,gs=.25,op=.75*ss(170.9,172,t))
    if 0<=k<12 and u<.30:
        x=-4.2+8.4*u/.30
        lines([[x-.9,.32,0]],[[x,.32,0]],np.array([1,.25,.12])*2.2,26,cam);lines([[x-.6,.32,0]],[[x,.32,0]],np.array([1,.7,.5])*4,8,cam)
    a=ss(172.8,173.6,t);X=1.42;Y=.36;lines([[X,Y-.42]],[[X,Y+.42]],np.array([.4,.5,.65])*a,3);lines([[X-.05,Y]],[[X+.05,Y]],np.array([.4,.5,.65])*a,3)
    for i in range(12):
        s=t-(173.5+.5*i+.22)
        if s>0:points(None,[[X*9/16,float(samp(i,np.array([[0.,0.]]),5.)[0])*.17+Y,0]],(AM*(1.6+4*np.exp(-s*6)))[None],30+30*float(np.exp(-s*6)),depth=False)
    text('zero',X+.09,Y,30,a,(.7,.78,.88),al='l');text('readings',X,.885,34,a,TA)
    text('laser pulses sample empty space',-.1,.885,40,env(t,173,179.3),TA);prov('schematic of Riek et al., Science, 2015',env(t,172.8,179.4))
