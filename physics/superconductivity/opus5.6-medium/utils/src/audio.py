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
def tt(d): return np.arange(int(round(d*SR,3)))/SR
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
def hum(t,d,n,g=.03,a=1.,rl=1.): # the current: a steady electric tone
    x=tt(d);f=hz(n);v=sum(np.sin(2*np.pi*f*h*x+.6*np.sin(2*np.pi*.23*x*h))/h**1.5 for h in(1,2,3,5));add(fx,t,v*env(d,a,rl)*(.8+.2*np.sin(2*np.pi*.7*x)),g,rv=.4)
def tick(t,g=.03,f=2400,pan=0.): x=tt(.09);add(fx,t,np.sin(2*np.pi*f*x)*np.exp(-x*60),g,pan,.4)
def knock(t,g=.05,pan=0.): x=tt(.35);add(fx,t,(np.sin(2*np.pi*(150+120*np.exp(-x*40))*x)*np.exp(-x*17)+.35*np.sin(2*np.pi*1310*x)*np.exp(-x*38)),g,pan,.4)
# opening: the ball, its current, the question
sub(0,24,26+12,.08,3);pad(0,9,[50,57,62,65],.043,850,3.);pad(8,8.5,[46,53,58,62,65],.045,1000);pad(15,9,[43,55,58,62,67],.05,1300);wind(0,20,.010,(80,500),3,2);hum(q('a2')-.2,q('b1')-q('a2'),50,.022,1.6,1.)
z=q('a3',0,1)+.3;boom(z,.42,90,34);pad(z-.3,5.2,[41,53,57,60,64,69],.06,2100,.9,1.6);bells(z+.4,q('b1')-.8,.42,[77,81,84,88,84,81],.02,1.3)
# copper ring
a=q('b1');pad(a-.3,9.5,[50,57,60,65],.040,1200);sub(a,9,38,.05);t0=q('b1',1)+2.6;x=tt(t0-a+3.2-1.2);u0=t0-(a+1.2);I=np.exp(-np.clip((x-u0)/2.6,0,1)*2/.39)*np.clip((x-1.2)/1.2,0,1);add(fx,a+1.2,(np.sin(2*np.pi*220*x)+.5*np.sin(2*np.pi*440.6*x))*I,.035,rv=.4)
# knocks (the same events as the picture)
import film as Fm
a=q('b2');pad(a-.3,11,[48,55,60,63],.04,1100);pad(a+10,11.5,[46,53,57,62],.042,1000);sub(a,21,36,.06)
E,K=Fm.drude(7,10,q('c1',2)-.15-Fm.B0()+1,lambda s:.75*(1-.93*Fm.ss(q('c1')-Fm.B0(),q('c1')-Fm.B0()+3.2,s)))
for tk,jj in K:
    if tk+Fm.B0()<q('c1',2)-.3: knock(tk+Fm.B0(),.045,float(np.clip(Fm.AT[jj][0]/9,-.8,.8)))
# cold, Leiden, the cliff
a=q('c1');wind(a-.2,5,.025,(2500,8000),2,2.5);pad(a-.2,6,[50,57,62,64],.036,1400);a=q('c1',2);pad(a-.4,8.5,[43,50,55,58,62],.042,1000);sub(a,8,31,.05)
a=q('c2');pad(a-.3,4,[45,52,57,61],.036,900,1.5,1.);x=tt(q('c2',1)+2.4-a);f=330*np.exp(-x*.09);add(fx,a,np.sin(2*np.pi*np.cumsum(f)/SR)*env(len(x)/SR+1e-5,.8,.1)[:len(x)],.03,rv=.3)
z=q('c2',1)+2.35;whoosh(z-.1,1.1,1600,160,.12,.25);boom(z+.35,.45,90,30);pad(q('c3')-.3,4.6,[38,50,57,62],.045,900,.8,1.6)
a=q('c4');pad(a-.3,7.5,[46,53,58,62,65],.042,1300);pad(a+6.6,6.2,[41,53,57,60,64],.048,1700);sub(a,12,34,.06);hum(a,q('d1')-a-.3,58,.018,1.,1.)
for k in range(37): tick(a+1.8+4.2*(k+.5)/37,.013,2600 if k%7 else 3300,np.sin(k)*.5)
bell(q('c4',1)+1.,81,.05,0,1.7)
# why?
a=q('d1');pad(a-.2,5.4,[50,57,62,64],.036,1100);a=q('d2');pad(a-.3,9.2,[45,52,57,60],.038,1000);sub(a,8,33,.05);whoosh(q('d2',1),1.6,500,1400,.05,.4);whoosh(q('d2',2)+.7,2,1500,400,.05,.6);bell(q('d2',2)+1.3,76,.045,0,1.5)
# the lean
a=q('d3');pad(a-.2,7,[50,57,60,65],.036,1200);whoosh(a+.2,5.6,700,1900,.08,.6,-.8,.8);pad(a+6.4,7.5,[46,53,58,62],.042,1000);x=tt(9);add(fx,q('d3',1)+1.5,np.sin(2*np.pi*np.cumsum(55+30*np.clip(x/6,0,1))/SR)*env(9,3,4),.07)
z=q('d3',4);pad(z-.3,7.5,[43,55,58,62,65],.05,1600,1.5);z=q('d3',5);whoosh(z-.3,2.8,2000,700,.07,.6,.9,-.2);z=q('d4');pad(z-.3,6,[41,53,57,60,64,69],.052,1900);whoosh(z-.2,2.6,900,1900,.06,.6,.9,.2);bell(z+2.9,81,.045,.2,1.5);bell(z+2.9,84,.045,-.2,1.5);sub(a,24,38,.05)
a=q('d5');pad(a-.2,8.6,[50,57,62,65],.036,1200)
for i,m in enumerate((86,84,82,81,79,77)): bell(q('d5',1)+i*.42,m,.03,-.6+.24*i,1.)
# far apart, then in step
a=q('e1');pad(a-.3,10.5,[43,50,55,58,62],.043,1100);sub(a,20,31,.06);whoosh(q('e1',1)+.2,3.2,300,1500,.08,.7);bells(q('e1',2)+.4,q('e2'),.23,[74,79,82,86,77,81,84,89],.010,.8)
a=q('e2');rr=np.random.default_rng(3)
for zz in np.arange(a-.1,q('e2',1)+.6,.085): bell(zz,int(rr.choice([62,65,67,69,72,74,77,79])),.011,rr.uniform(-.8,.8),.35,fx)
for zz in np.arange(q('e2',1)+.7,q('f1')-.4,.42): [bell(zz,m,.017,p,.8,fx) for m,p in((62,-.4),(69,.4),(74,0))]
pad(q('e2',1)-.2,3.,[45,52,57,61],.04,1300,1.4,1.);z=q('e2',2);riser(z-.6,1.1,50,62,.03);pad(z-.2,5.7,[38,50,57,62,66,69],.06,2200,1.1);boom(z+.4,.35,80,30)
# bump
a=q('f1');pad(a-.2,7,[50,57,60,63],.036,1000);knock(q('f1',1)+1.5,.11);x=tt(2.5);add(fx,q('f1',1)+1.6,np.sin(2*np.pi*np.cumsum(300*np.exp(-x*.7))/SR)*env(2.5,.05,1.5),.035,rv=.3)
a=q('f1',2);pad(a-.2,11,[43,55,59,62,66],.043,1400);sub(a,15,31,.06)
for z in(q('f1',2)+2.2,q('f1',3)+.5,q('f1',4)+1.2): knock(z,.08,.1);bell(z+.7,74,.035,.1,1.1)
pad(q('f2')-.2,6.2,[38,50,57,62,66,69],.052,1900,1.)
# the lock
a=q('f3');pad(a-.3,7.2,[50,57,59,62,66],.043,1400);sub(a,19,35,.055)
for k in range(6): bell(q('f3',2)-.1+k*.09,62+[0,4,7,12,16,19][k],.03,-.5+.2*k,.9)
for k in range(5): bell(q('f3',2)+.8+k*.09,60+[0,4,7,12,16][k],.03,-.4+.2*k,.9)
z=q('f3',3);pad(z-.05,1.9,[50,51,56,63],.05,1500,.2,.5);z=q('f3',4);bell(z,74,.05,0,1.5);pad(z-.2,9.4,[43,55,59,62,66],.045,1500,.8)
# ball again
a=q('g1');pad(a-.3,7,[45,57,61,64,69],.045,1600);pad(a+6.2,9.6,[47,54,59,62],.04,1100);sub(a,15,33,.055);hum(a-.1,15.5,57,.018,1.2,1.5)
# floating magnet
a=q('h1');pad(a-.3,8,[43,55,58,62],.042,1100);riser(a+1.,6.,48,60,.028);z=q('h1',2)+1.2;boom(z-.2,.28,75,34);pad(z-.8,8.5,[46,53,58,62,65,69],.055,2000,1.5,2.);bells(q('h1',4),q('h2')-.3,.4,[77,82,86,89,86,82],.018,1.2);sub(a,20,34,.06);hum(q('h1',1),q('h2',2)+.4-q('h1',1),62,.016,3.,1.)
a=q('h2');wind(a,q('h2',2)-a+.6,.03,(300,1500),3,1.);riser(a,q('h2',2)-a,50,57,.03);z=q('h2',2)+.35+.45+.42;x=tt(1.);add(fx,z,(np.sin(2*np.pi*172*x)+.6*np.sin(2*np.pi*409*x)+.4*np.sin(2*np.pi*733*x))*np.exp(-x*8),.16,rv=.35);clink(z,.05);clink(z+.36,.02);pad(z+.2,3.4,[38,50,53,57],.036,800,.8,1.5)
# today
a=q('i1');pad(a-.2,7.6,[50,57,62,66],.043,1500);hum(q('i1',1)-.3,3.6,62,.015,.6,.8);a=q('i2');pad(a-.2,7,[43,55,59,62],.04,1200);pad(a+6.4,7.2,[45,52,57,59,64],.043,1300);sub(q('i1'),20,31,.05)
for z in(q('i2')-.3,q('i2')+.2,q('i2')+.4,q('i2')+.7,q('i2',1)+.8,q('i2',1)+4.8): bell(z+.1,79,.018,0,.8,fx)
bell(q('i2',1)+2.5,86,.045,0,1.6)
# close
a=q('j1');pad(a-.2,4,[47,54,59,62,66],.045,1400,1.2,1.);pad(q('j1',1)-.3,2.5,[43,55,59,62,66],.048,1700,.6,.8);pad(q('j1',2)-.3,2.2,[45,57,61,64,69],.05,1900,.6,.8);z=q('j1',3);pad(z-.2,T-z,[38,50,57,62,66,69,74],.062,2300,.8,3.);sub(a,T-a,26+12,.07,2,3);sub(z,T-z,26,.09,1.5,3);boom(q('j1',3,1)+.3,.34,80,32);bells(q('j1',3,1)+.5,T-2.8,.45,[74,78,81,86,90,86],.02,1.5)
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
