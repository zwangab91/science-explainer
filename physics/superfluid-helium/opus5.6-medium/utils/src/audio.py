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

def plip(t,g=.1,pan=0.,k=1.): # a drop landing in liquid
    x=tt(.35);f=(620+900*x/.12*(x<.12)+900*(x>=.12))*k;v=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-x*26)*np.clip(x/.004,0,1);add(fx,t,v,g,pan,.9)
def bubbles(a,b,rate,g):
    n=int((b-a)*rate)
    for z in np.sort(r.uniform(a,b,n)):
        d=r.uniform(.03,.09);x=tt(d);f=r.uniform(300,1100)*(1+x/d*.7);add(fx,z,np.sin(2*np.pi*np.cumsum(f)/SR)*np.sin(np.pi*x/d)**2,g*r.uniform(.3,1),r.uniform(-.6,.6),.25)
# opening: drops
TD=2.55
for k in range(0,6):
    z=(k+.86)*TD+1.49
    if z<15: plip(z,.13,.05,r.uniform(.95,1.08))
sub(0,24,38,.07,3);pad(0,9.5,[50,57,62,65],.040,800,3.);pad(8.6,7,[48,55,60,64,67],.044,1100);pad(15,9.2,[46,53,58,62,65,69],.055,1900,1.6);boom(q('a3',0,1)+.3,.38,85,34);bells(q('a3',0,1)+.5,23.5,.40,[77,81,84,88,84,81],.018,1.3);wind(0,22,.010,(80,500),3,2)
for z in np.arange(16.2,22.3,.21): plip(z,.028,r.uniform(-.2,.2),r.uniform(.9,1.2))
# balloon
a=q('b1');pad(a-.2,6.6,[53,57,60,64],.042,1500,1.2);bells(q('b1',1),q('b2')-.4,.5,[84,88,91,88],.016,1.)
# boiling, then silence
a=q('b2');TL=q('b3',1)+.65;pad(a-.2,8,[50,57,60,65],.036,1000);pad(a+7,TL-a-7,[48,55,58,63],.040,1100,2,.6);sub(a,TL-a,36,.05,2,.4);z=q('b2',1)+.2
bubbles(z,TL+.3,42,.040);wind(z,TL-z+.4,.030,(150,900),1.2,.35)
pad(TL+.5,q('c1')-TL-.4,[45,52,57,61,64],.036,1300,2.4);bell(TL+.7,81,.05,0,2.2);bell(TL+1.5,88,.03,.3,2.2);sub(TL+.8,q('c1')-TL,33,.05,2.5)
# porous cup
a=q('c1');TL=q('c3')-.15;pad(a-.2,8.2,[43,50,55,58],.038,900);riser(q('c2')+.4,TL-q('c2')-.4,57,69,.04);boom(TL,.45,95,34);pad(TL-.1,4.,[46,53,58,62,65],.05,1900,.4,1.4)
wind(TL,q('c4')-TL,.055,(500,4200),.2,.5);
for z in r.uniform(TL+.2,q('c4')-.2,55): plip(z,.030,r.uniform(-.5,.5),r.uniform(.8,1.3))
# 1937
a=q('c4');pad(a,9.6,[45,52,57,60],.036,1000);pad(q('c4',1)-.3,6.4,[43,50,55,59,62],.042,1300);sub(a,18,33,.05);whoosh(q('c4',1)-.4,2.4,1500,280,.09,.3);bells(a+.8,a+8.5,.8,[72,76,79,76],.010,1.2)
pad(q('c4',3)-.4,3.,[41,53,57,60,64,69],.055,2100,.5,1.2);boom(q('c4',3)-.05,.35,85,33)
# zoom and film
a=q('d1');whoosh(q('d1',1)-.4,3.8,2200,220,.13,.8);riser(q('d1',1),q('d2')-q('d1',1)-.2,45,62,.035);a=q('d2');pad(a-.2,8,[50,57,62,65],.040,1300);sub(a,q('e1')-a,38,.05)
a=q('d3');pad(a-.2,6.2,[48,55,58,62],.036,800);pad(q('d3',3)-.2,7.4,[43,50,55,58],.036,620)
for z in np.arange(q('d3',3),q('d4')-.2,.9): x=tt(.05);add(fx,z,np.sin(2*np.pi*1500*x)*np.exp(-x*120),.018,0,.6)
a=q('d4');whoosh(a+.1,3.,300,2400,.09,.5);pad(a-.1,8.4,[46,53,58,62,65,69],.052,2000,1.);bells(a+.8,q('e1')-.6,.3,[70,74,77,82,81,77],.014,1.)
# siphon
a=q('e1');pad(a-.2,6,[45,52,57,61],.038,1100);pad(a+5.6,6.5,[50,57,61,66],.042,1400);sub(a,q('f1')-a,33,.05)
a=q('e2',1);pad(a-.3,5.2,[47,54,59,62],.040,1100);pad(q('e2',2)-.2,5.4,[43,50,55,59,62],.040,1200);bell(q('e2',2)+2.2,79,.045,0,1.8);plip(a+.9,.10,0,.7)
a=q('e3');pad(a-.2,4.2,[45,52,57,61,64],.042,1500)
for z in np.arange(a+1.9,q('f1')-.4,.5): plip(z,.05,r.uniform(-.1,.1),r.uniform(.9,1.1))
# friction
a=q('f1');pad(a-.1,4.2,[38,50,57,60],.036,700);a=q('f2');b=q('f3')-.4
wind(q('f2',1),b-q('f2',1)+.2,.045,(300,2600),4.,.4);x=tt(b-a);u=x/x[-1]
for k in range(16):
    f0=[146.8,220,293.7,440][k%4];f1=f0*r.uniform(.6,1.6);f=f0+(f1-f0)*np.clip(u-.25,0,1)**1.2;add(mus,a,np.sin(2*np.pi*np.cumsum(f)/SR+r.uniform(0,6))*(1-.75*np.clip(u-.2,0,1)*(.5+.5*np.sin(x*r.uniform(3,9))))*env(len(x)/SR,1.2,.6)[:len(x)],.009,r.uniform(-.7,.7),.5)
# one wave
a=q('f3');pad(a-.2,8,[50,57,62,66],.046,1500,1.6);pad(q('f4')-.4,9,[47,54,59,62,66],.046,1600);pad(q('f4',2)-.3,8.5,[43,55,59,62,66,69],.050,1900);sub(a,q('f5')-a,38,.09,2);bells(q('f3',1),q('f5')-1,.6,[74,78,81,86,81,78],.013,1.3)
a=q('f5');riser(a-.1,2.6,50,62,.045);pad(a,9.8,[45,52,57,60,63],.044,1300);wind(a+1.,8.6,.05,(200,3000),2.,1.)
for z in np.sort(r.uniform(a+2.,q('g1')-.6,16)): whoosh(z,.7,900,300,.045,.4,r.uniform(-.7,.7),r.uniform(-.7,.7))
# tunnel
a=q('g1');b=q('h1');pad(a-.2,7,[41,48,53,57],.040,1000);pad(a+6.6,8.3,[43,50,55,59,62],.044,1400);sub(a,b-a,29,.07);x=tt(b-a);add(fx,a-.2,(np.sin(2*np.pi*100*x)+.4*np.sin(2*np.pi*200.4*x))*env(b-a,1.,.8),.012,0,.3);wind(a-.2,b-a,.018,(90,600),1,.8)
# close
a=q('h1');T_=T;pad(a-.2,6,[50,57,62,66],.044,1400);pad(a+5.6,5,[47,54,59,62,66],.046,1600);pad(q('h1',3)-.4,6,[43,55,59,62,66,69],.052,1900);pad(q('h2',1)-.4,T_-q('h2',1)+.2,[38,50,57,62,66,69,74],.058,2200,1.2,3.4);sub(a,T_-a,38,.07,2,3);bells(q('h1',3),T_-3.2,.5,[74,78,81,86,90,86],.014,1.5)
for k in range(80,97):
    z=(k+.86)*TD+1.49
    if a<z<T_-1: plip(z,.07,.05,1.)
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
