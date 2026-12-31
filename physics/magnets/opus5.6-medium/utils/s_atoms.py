from gfx import *
F0,F1=28.6,54.2
rng=np.random.default_rng(4)
P=[]
S=2.25
for i in range(-8,9):
    for j in range(-2,7):
        for k in range(-4,5):
            for h in(0,.5):P.append(((i+h)*S,(j+h)*S,(k+h-.25)*S))
P=np.array(P);N=len(P)
D0=rng.normal(size=(N,3));D0/=np.linalg.norm(D0,axis=1,keepdims=True)
w1,w2=rng.normal(size=(2,N,3));f1,f2=rng.uniform(1.3,3.6,(2,N,1));p1,p2=rng.uniform(0,6.3,(2,N,1))
C=np.argmin(np.linalg.norm(P-np.array((0,0,-.25*S)),axis=1));PC=P[C]
dist=np.linalg.norm(P-PC,axis=1);NB=(dist>.01)&(dist<S*.9)
_pb=Prog('''void main(){vec3 V=normalize(eye-wp),N=normalize(wn);float hl=e.y;vec3 c0=pbr(N,V,vec3(.30,.34,.44),.85,.3,1.);
 float fr=pow(1.-max(dot(N,V),0.),2.5);c0+=c.rgb*(fr*.45+.02)*e.x;c0*=e.z;F=fin(c0);}''')
_pa=Prog('''void main(){vec3 V=normalize(eye-wp),N=normalize(wn);vec3 c0=pbr(N,V,c.rgb,.35,.28,1.)*.62+c.rgb*.20*e.x;c0*=e.z;F=fin(c0);}''')
bl=Inst(_pb,*ball(.36,12),N);ar=Inst(_pa,*lathe([(0,-.86),(.085,-.86),(.085,.46),(.24,.46),(0,1.0)],20,20),N)
qi=np.tile((0,0,0,1.),(N,1));ov=Ov()
def dirs(t,mode):
    jig=lambda a:w1*a*np.sin(t*f1+p1)+w2*a*np.sin(t*f2+p2)
    if mode=='rand':return D0+jig(.55)
    r=dist[:,None]
    al=np.clip((t-40.6-(P[:,:1]+20)*.03)/.9,0,1);al=al*al*(3-2*al)
    sc=smooth((t-45.6)/.9)
    sp=np.clip((t-49.9-r*.22)/.8,0,1);sp=sp*sp*(3-2*sp)
    D1=np.roll(D0,7,0)
    a=al*(1-sc)+sp
    base=D0*(1-sc)+D1*sc+jig(.5)
    base/=np.linalg.norm(base,axis=1,keepdims=True)
    up=np.array((0,0,1.))+jig(.05)
    v=base*(1-a)+up*a*1.02+np.array((.35,.1,0))*np.sin(a*math.pi)
    return v
def draw(t,mode='main',hot=0.):
    v=dirs(t,mode);v/=np.linalg.norm(v,axis=1,keepdims=True)
    g=np.clip(.5+.75*v[:,2:],0,1);col=np.ones((N,4));col[:,:3]=BLUE*(1-g)+GOLD*g+(4*g*(1-g))*np.array((.16,.02,.10))
    pos=P.copy();amp=.03+.13*hot
    pos+=amp*np.stack([np.sin(t*9*f1[:,0]+p1[:,0]),np.sin(t*8*f2[:,0]+p2[:,0]),np.cos(t*7*f1[:,0]+p2[:,0])],1)
    ex=np.ones((N,4));foc=0
    if mode=='main':
        foc=smooth((t-47.9)/1.0)*(1-smooth((t-51.2)/1.2))
        dim=np.where((np.arange(N)==C)|NB,1.,1-.86*foc);ex[:,2]=dim
        ex[:,3]=np.where((np.arange(N)==C)|NB,1,1-.999*foc*(np.abs(P[:,0]-PC[0]+.0)<6.5)*(P[:,1]<PC[1]+.9*S)*(np.abs(P[:,2]-PC[2])<4.5))
        ex[:,0]=np.where((np.arange(N)==C)|NB,1+.5*foc,1)
    # camera
    if mode=='main':
        d=smooth((t-F0)/4.);R=30-15.5*d-5.0*smooth((t-46.8)/2.2)+7.5*smooth((t-51.)/3.)
        a=-.5+.030*(t-F0)+.0;z=2.2+1.3*math.sin((t-F0)*.12)
        eye=np.array((R*math.sin(a),-R*math.cos(a),z));tg=PC*1.
    else:
        R=13.5-.25*(t-151);a=.35-.03*(t-151);eye=np.array((R*math.sin(a),-R*math.cos(a),1.5));tg=PC*1.
    bl.set(qi,pos,col,ex);ar.set(zto(v),pos,col,ex)
    # keep the lens clear
    near=np.linalg.norm(pos-eye,axis=1)<4.5
    if near.any():
        k=~near;ex2=ex[k];bl.set(qi[k],pos[k],col[k],ex2);ar.set(zto(v)[k],pos[k],col[k],ex2)
    scene([bl,ar],eye,tg,36,fogc=(.004+.05*hot,.006+.008*hot,.016),fogd=.15,fog0=max(R-1.,5),warm=hot*.9,t=t)
    return v,R
def frame(t):
    v,R=draw(t);ov.clear();m=v.mean(0)[2];fd=win(t,36.0,47.6,.6)
    if fd>0:
        x0,y0=160,930;L=620
        gr=cairo.LinearGradient(0,760,0,1080);gr.add_color_stop_rgba(0,0,0,0,0);gr.add_color_stop_rgba(1,0,.005,.02,.92*fd);ov.c.set_source(gr);ov.c.rectangle(0,760,W,320);ov.c.fill()
        ov.text(x0,y0-38,'TOTAL PULL',24,UID,fd,0,track=4)
        ov.rrect(x0,y0-6,L,12,6,(.3,.36,.5),.45*fd)
        q=max(.012,abs(np.linalg.norm(v.mean(0))));ov.rrect(x0,y0-6,max(14,L*min(1,q)),12,6,UIG,fd)
        ov.text(x0+L+28,y0+12,'almost zero' if q<.12 else '' if q<.8 else 'a magnet',34,UIG if q>.8 else UIW,fd,0)
    return post(focus=R,dof=26,maxr=13,bloom=.05,expo=.95,ov=ov.done(),seed=int(t*24),fade=1)
def frame_hot(t):
    v,R=draw(t,'rand',.8);return post(focus=R,dof=26,maxr=13,bloom=.06,expo=.95,seed=int(t*24))
def frame_agree(t):
    v,R=draw(t-169.6);return post(focus=R,dof=26,maxr=13,bloom=.05,expo=.95,seed=int(t*24))
