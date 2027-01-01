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

def tick(t,g=.03,f=2600,pan=0.): x=tt(.05);add(fx,t,flt(r.standard_normal(len(x)),[f*.6,f*1.6],'band')*np.exp(-x*110),g*6,pan,.15)
def thud(t,g=.25): x=tt(.5);add(fx,t,np.sin(2*np.pi*(55*x+22*(1-np.exp(-x*22))/22*3))*np.exp(-x*11)*np.clip(x/.003,0,1),g,rv=.15);add(fx,t,flt(r.standard_normal(len(x)),900)*np.exp(-x*32),g*.5,rv=.15)
def boing(t,f0,f1,d=.9,g=.10): x=tt(d);f=f0+(f1-f0)*(1-np.exp(-x*6));add(fx,t,np.sin(2*np.pi*np.cumsum(f)/SR+.6*np.sin(2*np.pi*7*x)*np.exp(-x*3))*np.exp(-x*3.2)*np.clip(x/.01,0,1),g,rv=.35)
def pl(a,b,st,ns,g=.05,dec=1.3):
    for i,z in enumerate(np.arange(a,b,st)):
        n=ns[i%len(ns)]
        if n: pluck(z,hz(n),g*(1 if i%4==0 else .72),dec,np.sin(i*2.1)*.45,mus)
def scribble(a,b,g=.02):
    n=r.standard_normal(int((b-a)*SR));x=np.arange(len(n))/SR;add(fx,a,flt(n,[2200,7000],'band')*(.5+.5*np.sin(2*np.pi*3.1*x))*env((b-a),.05,.1)[:len(n)],g)
Q=q
# hook: playful pizzicato in G, the slice falls and rises
pl(.4,Q('a1',1)+.4,.42,[55,62,67,71,69,67,62,0],.055);boing(Q('a1',1)+.75,330,120,1.,.11);thud(Q('a1',1)+1.05,.16)
sub(Q('a1',1)+.7,6,31,.07,.3,2);boing(Q('a2')+.6,140,392,1.3,.10);bell(Q('a2')+1.9,79,.05)
pl(Q('a2')+.4,Q('a4')-.2,.42,[55,59,62,67,64,62,59,0],.045);pad(Q('a3')-.2,8.5,[43,55,59,62],.032,900)
pad(Q('a4')-.2,5.2,[48,55,60,64,67],.04,1200,1.4);pad(Q('a4',1)-.3,5.2,[45,52,57,60,64],.042,1300,1.2);whoosh(Q('a4',1)-.5,1.3,500,2600,.08,.4);whoosh(Q('a4',2)-.5,1.4,300,1800,.09,.4);pad(Q('a4',2)-.2,4.2,[40,52,55,59,64],.045,1500,1.);riser(Q('a4',2)+.6,3.0,50,62,.03)
z=Q('a4',2,1)+.4;boom(z,.45,92,31);pad(z-.1,6.5,[43,50,59,62,67,71],.062,2200,.5,3.);bells(z+.3,z+4.2,.4,[79,83,86,91,86,83],.02,1.3);sub(z,6,31,.10,.3,3)
# paper and ant
a=Q('b1');pl(a-.1,Q('b4'),.5,[55,0,62,67,0,71,69,0,52,0,59,64,0,67,66,0],.040);pad(a+3,9,[43,55,59,62],.028,900);pad(a+11,9,[40,52,55,59],.030,900);pad(a+19,10,[45,52,57,60,64],.032,1000);scribble(a+1.6,a+3.6)
x=tt(1.9);add(fx,Q('b2')+.2,flt(r.standard_normal(len(x)),[900,4200],'band')*env(1.9,.4,.6)*(.6+.4*np.sin(2*np.pi*9*x)),.035,rv=.1)
for z in np.arange(Q('b3')+.4,Q('b4')-.3,.13): tick(z,.006+.002*r.random(),3800,.3)
# the number: one bell figure per shape, up, down, still
a=Q('c1');pad(a-.2,9,[43,55,59,64],.034,1000);pad(a+8,6.5,[48,55,60,64],.036,1100);sub(a,38,31,.045,2,3);bell(Q('c1',1)+.1,74,.05);bell(Q('c1',2)+.9,79,.045,-.3);bell(Q('c1',2)+2.9,83,.045,.3)
for id,ch,bb in(('c2',[43,55,59,62,67],(79,83)),('c3',[40,52,55,59,63],(79,75)),('c4',[45,52,57,62],(74,74))):
    z=Q(id);whoosh(z-.7,1.2,500,1700,.05,.5);pad(z-.3,9 if id=='c4' else 7.4,ch,.038,1200,1.3)
    bell(z+(.7 if id!='c4' else 1.3),bb[0],.05,-.3);bell(z+(1.4 if id=='c2' else 2.2 if id=='c3' else 3.0),bb[1],.05,.3)
pl(Q('c1')+.3,Q('d1')-.8,1.0,[43,50,55,50],.045)
# bending without stretching
a=Q('d1');pad(a-.3,8,[48,55,60,64,67],.045,1500);pad(a+7,7,[50,57,62,66],.045,1500);pad(Q('d2')-.2,6.5,[43,50,55,59,62,67],.055,2000,1.2);sub(a,16,36,.05);bells(Q('d1',1),Q('d2')-.3,.42,[72,76,79,84,88,84,79,76],.017,1.2);boom(Q('d2',1)+.2,.35,90,31);bells(Q('d2',1)+.4,Q('e1')-.3,.36,[79,83,86,91],.018)
# back to the slice
a=Q('e1');pl(a-.1,Q('e4')-.2,.42,[55,62,67,71,69,67,62,0,52,59,64,67,66,64,59,0],.040);boing(Q('e2')+.7,330,120,1.,.10);thud(Q('e2')+1.0,.14);boing(Q('e3')+.9,140,392,1.4,.09);bell(Q('e3')+2.6,79,.05);pad(a+3,8,[43,55,59,62],.026,900);pad(Q('e3')-.1,11,[48,55,60,64,67],.032,1100)
z=Q('e4');pad(z-.1,5.4,[40,52,55,58],.042,900,.8,1.);x=tt(4.0);f=70+60*np.clip(x/2.6,0,1)**2;add(fx,z+.3,(np.sin(2*np.pi*np.cumsum(f)/SR)+.5*np.sin(2*np.pi*np.cumsum(f*2.02)/SR))*env(4.,1.,.4),.05,rv=.3);boing(Q('e4',1,1)+.2,130,440,1.3,.11)
z=Q('e5');pl(z-.05,Q('f1')-.5,.21,[67,71,74,79,74,71],.040,.9);pad(z,9,[43,50,59,62,67],.040,1700,.6);x=tt(1.9);add(fx,z+.1,flt(r.standard_normal(len(x)),[2500,8000],'band')*(np.sin(2*np.pi*38*x)>.2)*env(1.9,.2,.2),.020)
wind(Q('e5',2)-.2,3.2,.035,(300,2600),.3,.6)
# orange and map
a=Q('f1');pl(a,Q('f2')-.4,.5,[52,59,64,67,66,64,59,0],.040);pad(a,6.5,[40,52,55,59],.032,1000);pad(a+6,6.5,[45,52,57,60,64],.036,1200)
for i in range(16): tick(Q('f1',1)+.6+i*.24+r.uniform(-.05,.05),.012,1300,r.uniform(-.5,.5))
a=Q('f2');pad(a-.2,8.5,[48,55,60,64,67],.042,1300);riser(Q('f2',1)-.1,4.6,48,60,.035);sub(a,28,36,.055);pad(Q('f3')-.2,9.5,[45,52,57,60,64],.040,1200);bells(Q('f3',2)+.3,Q('f4')-.3,.30,[88,84,81,79,76,72],.015,1.);whoosh(Q('f3',2)+.4,3.4,2600,350,.05,.4);boom(Q('f4'),.45,92,31);pad(Q('f4')-.1,4,[43,50,59,62,67],.055,1900,.4);pad(Q('f5')-.2,6,[48,55,60,64],.038,1200);pad(Q('f5',2)-.2,6,[40,52,55,59,64],.042,1300)
# the walk: three legs, three rising phrases
a=Q('g1');pad(a-.2,7,[43,55,59,62],.034,1000);sub(a,30,31,.05)
for k,(z,e_,ns) in enumerate(((Q('g2',1),Q('g2',1,1),[55,59,62]),(Q('g2',2)+.7,Q('g2',2,1),[60,64,67]),(Q('g2',3)+.7,Q('g2',4)+.3,[62,66,69]))):
    pl(z,e_,.2,[n+12 for n in ns]+[ns[0]+24],.040,.9);bell(e_+.12,[79,84,91][k],.06)
    for y in np.arange(z,e_,.11): tick(y,.006,3800,-.3+.3*k)
pad(Q('g2',1)-.2,6,[48,55,60,64],.032,1100);pad(Q('g2',3)-.2,5,[50,57,62,66],.036,1200)
z=Q('g3');pad(z-.1,6,[43,50,59,62,67],.050,1800,.6);boom(Q('g3',1)+.8,.3,85,31);pl(Q('g3',2),Q('g3',3)-.3,.2,[64,67,71,0],.036,.7);bell(Q('g3',2,1)+.05,61,.045,0,1.);pad(Q('g3',3)-.3,6,[48,55,59,64,67],.045,1500)
# space
a=Q('h1');pad(a-.4,8,[40,52,59,64,67],.050,1300,2.);pad(a+7,6.5,[45,52,57,60,64],.048,1300);pad(a+12.5,6,[48,55,60,64,67],.050,1500);sub(a-.3,30,28,.10,2.5,3);wind(a-.3,28,.012,(80,600),3,3)
z=Q('h3');pad(z-.4,7,[43,50,59,62,66],.050,1600);pad(z+5.6,7,[40,52,59,64,67,71],.055,1900)
for k in range(3): bell(z+.3+k*.3,[79,83,86][k],.05,(-1+k)*.5)
riser(Q('h3',1)-.1,2.2,55,62,.035)
# close
a=Q('i1');pl(a,Q('i2')-.2,.42,[55,62,67,71,69,67,62,0,60,64,67,72,71,67,64,0],.042);pad(a-.2,9.2,[43,55,59,62,67],.036,1200);pad(Q('i2')-.3,4,[48,55,60,64,67],.045,1500);pad(Q('i2',2)-.4,5,[50,57,62,66,69],.050,1800);z=Q('i2',2,1)+.1;pad(z-.2,T-z+.2,[43,50,55,59,62,67,71],.062,2200,.8,3.);sub(z,T-z,31,.10,.5,3);boom(z,.35,85,31);bells(z+.3,T-2.2,.4,[79,83,86,91,86,83],.020,1.4)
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
sf.write('audio/mix.wav',mix.astype(np.float32),SR,subtype='FLOAT')
