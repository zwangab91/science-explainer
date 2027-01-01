import numpy as np,soundfile as sf,json
from scipy.signal import butter,sosfilt,sosfiltfilt,fftconvolve,resample_poly
SR=48000;C_=json.load(open('cues.json'));T=C_['dur'];N=int(T*SR);r=np.random.default_rng(8)
TONES=[];mus=np.zeros((N,2),np.float32);fx=np.zeros((N,2),np.float32);send=np.zeros((N,2),np.float32)
def flt(x,f,k='low',o=2): return sosfilt(butter(o,np.asarray(f)/(SR/2),k,output='sos'),x,axis=0)
def add(b,t,x,g=1.,pan=0.,rv=0.):
    i=int(t*SR); x=np.asarray(x,np.float32)
    if x.ndim==1: x=np.stack([x*np.cos((pan+1)*np.pi/4),x*np.sin((pan+1)*np.pi/4)],1)*1.2
    n=min(len(x),N-i)
    if n<=0:return
    b[i:i+n]+=x[:n]*g
    if rv: send[i:i+n]+=x[:n]*g*rv
def tt(d): return np.arange(int(d*SR))/SR
def env(d,a,rl):
    t=tt(d); return np.clip(t/a,0,1)**.7*np.clip((d-t)/rl,0,1)**1.3
def hz(m): return 440*2**((m-69)/12)
def pad(t,d,notes,g=.05,bright=900,a=2.2,rl=2.6):
    x=tt(d);L=np.zeros(len(x));R=np.zeros(len(x))
    for n in notes:
        for k in range(4):
            f=hz(n)*(1+r.uniform(-.0035,.0035));p=r.uniform(0,6.28);v=0
            for h in range(1,9): v=v+np.sin(2*np.pi*f*h*x+p*h)/h**1.35*(1 if h*f<9000 else 0)
            w=r.uniform(.15,.85); L+=v*w;R+=v*(1-w)
    s=np.stack([L,R],1)/len(notes)**.6; lo=flt(s,bright*.45);hi=flt(s,bright*1.6)
    m=(.5+.5*np.sin(2*np.pi*x/d*1.-1.4))[:,None]; add(mus,t,(lo*(1-m)+hi*m)*env(d,a,rl)[:,None],g,rv=.5)
def bell(t,n,g=.06,pan=0,dec=1.6,b=mus,ratio=3.,idx=1.4):
    x=tt(dec*3);f=hz(n);v=np.sin(2*np.pi*f*x+idx*np.exp(-x*6)*np.sin(2*np.pi*f*ratio*x))*np.exp(-x/dec*1.6)*np.clip(x/.004,0,1); add(b,t,v,g,pan,.7)
def pluck(t,f,g=.2,dec=2.2,pan=0,b=fx):
    x=tt(dec);v=sum(np.sin(2*np.pi*f*h*x)*np.exp(-x*(1.6+h*.9))/h for h in range(1,8)); add(b,t,v*np.clip(x/.003,0,1)*np.clip((dec-x)/.2,0,1),g,pan,.5)
def sub(t,d,n,g=.12,a=1.5,rl=2): x=tt(d);f=hz(n);add(mus,t,(np.sin(2*np.pi*f*x)+.25*np.sin(4*np.pi*f*x))*env(d,a,rl),g)
def boom(t,g=.6,f0=95,f1=32,d=3.):
    x=tt(d);f=f1+(f0-f1)*np.exp(-x*9);v=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-x*1.9)*np.clip(x/.002,0,1);add(fx,t,np.tanh(v*1.6),g,rv=.25)
    n=r.standard_normal((int(.5*SR),2))*np.exp(-tt(.5)*18)[:,None];add(fx,t,flt(n,2600),g*.28,rv=.6)
def whoosh(t,d,f0,f1,g=.2,peak=.7,pan0=0,pan1=0):
    n=r.standard_normal(int(d*SR));x=np.linspace(0,1,len(n));out=np.zeros(len(n));B=48;L=len(n)//B;w=np.hanning(2*L)
    for k in range(B-1):
        c=f0*(f1/f0)**((k+1)/B);s=n[k*L:(k+2)*L]*w[:len(n[k*L:(k+2)*L])];out[k*L:k*L+len(s)]+=flt(s,[c*.7,min(c*1.4,22000)],'band')
    e=np.where(x<peak,(x/peak)**2,((1-x)/(1-peak))**1.5);p=(pan0+(pan1-pan0)*x+1)*np.pi/4;v=out*e*2
    add(fx,t,np.stack([v*np.cos(p),v*np.sin(p)],1),g,rv=.3)
def riser(t,d,n0,n1,g=.08):
    x=tt(d);u=x/d;f=hz(n0+(n1-n0)*u**2);v=sum(np.sin(2*np.pi*np.cumsum(f*(1+.004*k))/SR*h)/h for k in(-1,0,1) for h in(1,2,3));add(fx,t,v*u**2*np.clip((d-x)/.05,0,1),g,rv=.4)


C={(c['id'],c['i']):(c['t0'],c['t1']) for c in C_['cues']}
def q(id,i=0,e=0): return C[(id,i)][e]
def bells(a,b,st,ns,g=.016,dec=1.): 
    for i,z in enumerate(np.arange(a,b,st)): bell(z,ns[i%len(ns)],g,np.sin(i*1.7)*.6,dec)
def wind(t,d,g,f=(300,1800),a=1.,rl=1.):
    n=r.standard_normal((int(d*SR),2));add(fx,t,flt(n,f,'band',1)*env(d,a,rl)[:,None],g,rv=.3)
def clink(t,g=.05,pan=0.,k=1.):
    d=.5;x=tt(d);b=r.uniform(.94,1.07)*k;v=sum(a*np.sin(2*np.pi*f*b*x+r.uniform(0,6))*np.exp(-x*dd) for f,a,dd in((3150,.6,16),(5230,1,13),(7420,.7,19),(9980,.45,26),(12350,.25,34)));v+=np.sin(2*np.pi*210*x)*np.exp(-x*60)*1.2;add(fx,t,v*np.clip(x/.0006,0,1),g,pan,.35)
def land(t,g=.05,pan=0.):
    clink(t,g,pan)
    s=0.
    for k in range(1,7): s=k*np.pi/22;clink(t+s,g*np.exp(-s*7)*.7,pan,1.02)

def tick(t,g,pan=0,f=2600,d=.06): x=tt(d);b=r.uniform(.9,1.12);add(fx,t,(np.sin(2*np.pi*f*b*x)+.6*np.sin(2*np.pi*f*2.63*b*x)+.3*np.sin(2*np.pi*f*.41*b*x))*np.exp(-x*75)*np.clip(x/.0008,0,1),g,pan,.35)
def knock(t,g,pan=0,f=900): x=tt(.09);b=r.uniform(.85,1.2);add(fx,t,(np.sin(2*np.pi*f*b*x)*np.exp(-x*70)+.5*np.sin(2*np.pi*f*2.4*b*x)*np.exp(-x*110)+.7*np.sin(2*np.pi*190*b*x)*np.exp(-x*55))*np.clip(x/.0006,0,1),g,pan,.25)
# --- opening: one ball
S0,SL=.9,.1
a=np.fromfile('cache/s1.bin','f4').reshape(-1,3);v=np.diff(a[:,:2],axis=0)*480;dv=np.hypot(*np.diff(v,axis=0).T);last=-1
for k in range(len(dv)):
    if dv[k]>120 and k-last>5 and S0+k/480/SL<12: tick(S0+k/480/SL,.055*min(1,dv[k]/500)+.02,float(np.clip(a[k,0]/30,-.7,.7)),2100,.12);last=k
sub(0,12.5,38,.08,3);pad(0,8,[50,57,62,65],.036,900,3);pad(6.8,6.4,[46,53,58,62],.04,1100)
def patter(s,t0,sp,g):
    R=np.memmap(f'cache/g{s}.bin','f4','r');k=len(R)//9000;R=R[:k*9000].reshape(k,3000,3);y=np.asarray(R[::2,:,1])
    for lev,f,gg in((-40,2900,1.),(-120,1700,.9)):
        c=np.argmax(y<lev,0)/48/sp+t0
        for i in range(0,3000,2): tick(c[i],g*gg*r.uniform(.4,1),r.uniform(-.5,.5),f*r.uniform(.8,1.4),.035)
E3=q('a3',0,1)-.7;patter(11,E3,1.,.009)
riser(E3-1.2,1.3,50,62,.02);pad(E3,8.6,[41,53,57,60,64,69],.05,1900,1.4);sub(E3,17,29,.09);boom(q('a4',2)+.5,.3,85,34);pad(E3+7.6,8,[43,55,58,62,65],.05,1700);bells(q('a4',2)+.4,q('a5')-.2,.4,[77,81,84,88],.018,1.3)
b=q('a5',0,1);
for s,t0,sp in((12,q('a5')-.05,3.),(13,b+.4,4.6),(14,b+2.3,4.6)): patter(s,t0,sp,.006)
pad(q('a5')-.2,9,[46,53,58,62,65],.045,1500)
# --- where it turns up
z=q('b1');pad(z-.3,8,[50,57,60,65],.044,1500);pad(z+7,8.4,[48,55,60,64],.044,1400);sub(z,15,38,.06)
t0=q('b1',2)-3.4
def mich(t0,T,lo,hi,g):
    vv=np.array([int(l.split(',')[3]) for l in open('../data/morley.csv').read().split('\n')[1:101]]);b=np.clip((vv-600)//50,0,9);c=np.zeros(10,int)
    for i,k in enumerate(b):
        t=t0+T*(i/99)**.85+np.sqrt(2*(182-3-c[k]*6)/900);c[k]+=1
        if lo<t<hi: tick(t,g,(k-4.5)/8,1500+c[k]*60,.12)
mich(t0,4.3,q('b1',2)-.1,q('b1',3),.03)
wind(q('b1',3)-.2,3.,.03,(200,900),.6,.8);bells(q('b2')-.2,q('c1')-.4,.45,[74,77,81],.016,1.2)
# --- ways
z=q('c1');pad(z-.3,10.5,[43,55,58,62],.042,1300);sub(z,28,31,.055);t1=q('c1',1)
for i in range(10): bell(t1+.35+i*.27,62+[0,2,3,5,7,8,10,12,14,15][i],.030,.08*i,.6)
z=q('c2');pad(z-.3,9.5,[46,53,57,62],.042,1300)
for i in range(4):
    for j in range(5): bell(z+i*1.15+j*.17,[74,72,77,70,76][(i+j)%5],.014,-.2,.4)
for i in range(60): u=i/60;bell(q('c2',1)+2.6*(.5-np.sin(np.arcsin(1-2*u)/3)),62+int(24*u),.011,r.uniform(-.6,.6),.4)
pad(q('c3')-.2,6,[48,55,60,64],.042,1300);pad(q('c4')-.2,4.8,[41,53,57,60,65],.055,2100,1.);boom(q('c4')+.9,.25,80,33)
# --- walk
z=q('d1');whoosh(z-.1,2.,300,1400,.07,.6);pad(z-.2,9.5,[50,57,62,65],.04,1300);sub(z,20,38,.05)
W=np.random.default_rng(21).choice([-1,1],(2400,100));T1=q('d1',1)+.3;T2=q('d2',1)-.1;h=0
for m in range(100):
    h+=W[7][m];tm=T1+(m/100)**(1/1.5)*(T2-T1);tick(tm,.018,0,900*2**(h/18),.09)
whoosh(T2,3.,500,3800,.10,.8,-.5,.5);pad(q('d2')-.2,3.4,[46,53,58,62],.042,1300);pad(T2,8,[41,53,57,60,64,69],.052,2100,1.2);boom(T2+2.7,.3,85,33)
# --- dice: every knock is taken from the simulation
def dice(n,g):
    zf=np.load(f'cache/dice{n}.npz');p=zf['p'].astype(float);t0=float(zf['t0']);ok=p[:,:,1]<900;v=np.diff(p[:,:,:3],axis=0)*48;dv=np.linalg.norm(np.diff(v,axis=0),axis=2);good=ok[2:]&ok[1:-1]&ok[:-2]
    for i in range(p.shape[1]):
        last=-9
        for k in np.where(good[:,i]&(dv[:,i]>45))[0]:
            if k-last>1: knock(t0+(k+1)/48+r.uniform(0,.01),g*min(1,dv[k,i]/160),float(np.clip(p[k,i,0]/18,-.7,.7)),r.uniform(800,1250));last=k
dice('A',.12);dice('B',.055)
z=q('e1',2);pad(z-.2,8.2,[43,55,58,62],.036,1200);pad(z+7.3,8,[45,52,57,61],.036,1200);sub(z,20,31,.05);pad(q('e4')-.3,6.2,[46,53,57,62,65],.046,1800,1.2);boom(q('e4',2)+.6,.25,80,33)
for k,(id,i,dd) in enumerate((('e2',0,1.1),('e3',0,.7),('e4',0,.35),('e4',1,.25),('e4',2,.25))): whoosh(q(id,i)+dd-.1,.8,300,1100,.05,.5);bell(q(id,i)+dd+.45,69+2*k,.022,0,1.)
z=q('e5');pad(z-.2,8,[44,56,59,62],.038,1100);sub(z,14,32,.05);pad(z+7.2,4.6,[43,55,58,61],.036,1100);pad(q('e6',2)-.3,5.,[41,53,57,60,65],.052,2000,1.);boom(q('e6',2)+.8,.32,85,33)
for id,i,dd in(('e5',2,-.2),('e6',0,.5),('e6',1,.25),('e6',2,.3)): whoosh(q(id,i)+dd-.1,.8,300,1100,.05,.5)
# --- the secret
z=q('e7');pad(z-.2,10.4,[50,57,60,65],.04,1200);sub(z,22,38,.055)
for t0,n in [(q('e7',1)+.7,1)]+[(q('e7',2)+.1+i*.42,.6) for i in range(11)]:
    for j in range(10): knock(t0+j*.012+.22,.016*n,(j-4.5)/7,1000)
z=q('e8');pad(z-.2,8,[46,53,58,62],.044,1500);pad(z+7,5,[41,53,57,60,64,69],.055,2300,1.);riser(z+1.,q('e8',3)-z-1.6,50,62,.03);boom(q('e8',3)+.2,.4,90,33);bells(q('e8',3)+.1,q('f1')-.3,.3,[77,81,84,88,84],.018,1.2)
# --- heights
z=q('f1');pad(z-.2,9,[43,55,59,62,66],.044,1500);pad(z+8,8,[45,57,61,64],.044,1500);pad(q('f1',4)-.3,7.6,[50,57,62,66,69],.052,1900);sub(z,20,38,.055)
g_=np.random.default_rng(12);st=g_.choice([-1,1],2600)
for i in range(0,2600,18): u=i/2600;tm=q('f1',2)-.5+u**(1/1.6)*(q('f1',5)-q('f1',2)-.6);tick(tm,.007,r.uniform(-.4,.7),1500 if st[i]>0 else 1050,.05)
whoosh(q('f1',5)-.1,3.,260,1500,.09,.6);bell(q('f1',5)+2.6,86,.035,0,1.6)
z=q('f2');pad(z-.2,8,[43,55,58,62],.042,1300);pad(z+7.4,7,[46,53,57,62],.042,1300);sub(z,13,31,.055);t0=q('f2',1)+.6;mich(t0,q('f2',3)-t0+.6,z,q('g1')-.2,.035)
# --- law, wheel
z=q('g1');pad(z-.2,9,[50,57,60,65],.04,1200);pad(z+8.5,7.4,[48,55,60,64],.044,1500);sub(z,15,38,.055);x=tt(6.);add(fx,q('g2'),flt(r.standard_normal((len(x),2)),[900,3000],'band')*np.exp(-x*.45)[:,None]*np.clip(x/.5,0,1)[:,None],.012,rv=.3);bell(q('g2')+1.5,74,.03);bell(q('g2',1)+2.,86,.035,0,1.6)
z=q('g3')-.3;tl=q('g3',1)+.75;d=tl-z;x=tt(d);n=r.standard_normal(len(x));e=np.clip(x/.2,0,1)*(1-.35*x/d);add(fx,z,flt(n,[500,1900],'band')*e*(1+.4*np.sin(2*np.pi*np.cumsum(5.5-2*x/d)/SR)),.05,rv=.3)
for s in(-.95,-.72,-.52,-.36,-.22,-.1,0): knock(tl+s,.10,0,1500)
pad(q('g3')-.2,8.6,[46,53,58,62],.042,1400);sub(q('g3'),8,34,.05)
# --- limits
z=q('h1');pad(z-.2,8,[45,52,57,60],.036,1000);sub(z,15,33,.055);pad(z+7.3,7.6,[43,55,58,62],.038,1100)
z=q('h3');pad(z-.2,7.6,[41,53,56,60],.04,1100);sub(z,8,29,.06)
H=[];g_=np.random.default_rng(8);x_=np.full(12,4.);H=[x_]
for _ in range(5): x_=x_*g_.choice([.5,2.],12);H.append(x_)
for i in range(5):
    tm=np.interp(i+.6,[0,5],[q('h3',1)-.1,q('h3',2)+2.6])
    for j in range(12):
        n=int(max(0,H[i+1][j]-H[i][j]))
        for k in range(min(n,24)): clink(tm+k*.02+r.uniform(0,.05),.012,(j-5.5)/8)
z=q('h4');pad(z-.2,6,[43,55,58,62],.04,1200)
for k in range(5): clink(z+.1+k*.09,.03,-.4)
b=q('h4',1)+.2;boom(b,.34,120,45,1.2);[clink(b+k*.012+r.uniform(0,.02),.035,.3) for k in range(9)];b=q('h4',1)+1.55;e=q('h4',2)+.7;riser(b-.3,e-b,38,57,.05);wind(b-.2,e-b+2.6,.10,(200,2600),1.2,2.5);whoosh(b-.4,3.,300,2400,.14,.35);boom(e-.1,.4,90,30);pad(b,5.4,[41,53,60,65,69],.05,1900,1.6);pad(e-.4,4.4,[38,50,57,62,65,69],.055,2200,.6);sub(e,3.5,26,.1,.3)
# --- close
z=q('i1');pad(z-.2,8,[47,54,59,62,66],.044,1400);pad(z+7,8.4,[43,55,59,62,66],.048,1700);sub(z,15,35,.06)
for i in range(24): bell(q('i1',4)+.1+i*.06,r.choice([74,78,81,86]),.009,r.uniform(-.6,.6),.5)
z=q('i2');t0=q('i2',1,1)-.35;patter(13,t0,1.12,.007);pad(z-.2,6,[45,57,61,64,69],.05,1800);bells(q('i2',1)+.2,q('i2',1)+1.8,.2,[74,78,81,86,90],.018,1.2);pad(t0-.2,T-t0+.2,[38,50,57,62,66,69,74],.062,2400,1.4,3.);sub(t0,T-t0,26,.10,1.5,3);boom(t0+.1,.3,80,31);bells(t0+1.5,T-1.6,.42,[74,78,81,86,90,86],.018,1.5)
# ---- reverb, voice, mix ----
L=int(3.*SR);ir=r.standard_normal((L,2))*np.exp(-np.arange(L)/SR*2.2)[:,None];ir=flt(flt(ir,5200),180,'high');ir[:int(.012*SR)]=0;ir/=np.sqrt((ir**2).sum(0))
wet=np.stack([fftconvolve(send[:,c],ir[:,c])[:N] for c in(0,1)],1)
v,s0=sf.read('audio/vo.wav');v=resample_poly(v,2,1);v=np.pad(v,(0,max(0,N-len(v))))[:N];v=flt(v,75,'high')
e=np.sqrt(sosfiltfilt(butter(2,12/(SR/2),output='sos'),v**2).clip(1e-9));v=v*np.where(e>.07,(e/.07)**(-.4),1);v/=np.abs(v).max();v=v+.18*flt(v,[2500,6500],'band')
a=np.clip(sosfiltfilt(butter(1,2.0/(SR/2),output='sos'),(e>.012).astype(float)),0,1)
bed=((mus*1.15+wet*.62)*(1-.42*a)[:,None]+fx*(1-.45*a)[:,None])*.62
tm=np.arange(N)/SR
mix=bed+v[:,None]
mix*=np.clip((T-.05-tm)/1.6,0,1)[:,None]*np.clip(tm/.3,0,1)[:,None];mix=np.tanh(mix*1.02)/1.02
rms=lambda q:20*np.log10(np.sqrt((q[q!=0]**2).mean()));print('voice',rms(v[a>.9]),'bed under',rms(bed[a>.9]),'bed alone',rms(bed[a<.1]))
mix*=10**(3.3/20)
sf.write("audio/mix.wav",(np.tanh(mix*.9)/.9).clip(-.89,.89).astype(np.float32),SR,subtype="FLOAT")
