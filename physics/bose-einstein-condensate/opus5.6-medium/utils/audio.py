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
# opening, D minor drifting to F
sub(0,22,26+12,.09,3);pad(0,9,[50,57,62,65],.045,800,3.);pad(8,8.5,[46,53,58,62,65],.045,1000);pad(15.2,8.2,[41,53,57,60,64,69],.06,2100,1.4);boom(q('a2',2,1)+.35,.42,90,34);bells(17.6,22,.42,[77,81,84,88,84,81],.02,1.3);wind(0,22,.012,(80,500),3,2)
# waves
a=q('b1');pad(a-.6,9,[50,57,60,65],.042,1300);pad(a+7,12,[48,55,60,64],.042,1200);sub(a,20,38,.06);wind(a,q('b3')-a+4,.035,(900,4200),2,4)
z=q('b3');riser(z+.3,5.4,62,38,.05);x=tt(6.2);f=60+300*np.exp(-x*.7);add(fx,z+.2,np.sin(2*np.pi*np.cumsum(f)/SR)*env(6.2,1.,1.5),.07,rv=.5);pad(z,7,[46,53,58,62,69],.05,1700,1.5,2)
# laser, bowl
a=q('c1');pad(a-.2,8.5,[43,55,58,62],.045,1300,1.);sub(a,8,31,.07);x=tt(5.6);add(fx,a+1.,(np.sin(2*np.pi*110*x)+.5*np.sin(2*np.pi*220.7*x))*env(5.6,.4,.5),.022,rv=.3)
a=q('c2');pad(a-.3,10,[50,57,62,65],.042,1300);pad(a+9,8,[48,55,60,63],.042,1100);pad(a+16,7.5,[46,53,57,62],.045,900);sub(a,22,38,.06)
E=np.load('cache/evap.npz');te=np.sort(E['tesc'][E['tesc']<1e8])
for z in te[::7]:
    e=np.interp(z,[62,76],[0,1]);x=tt(.08);add(fx,z,np.sin(2*np.pi*r.choice([1175,1397,1760,2093,2349])*(1-.5*e)*x)*np.exp(-x*70),.013,r.uniform(-.8,.8),.5)
for z in(q('c3')+.2,q('c3',2),q('c3',3)): whoosh(z-.2,1.8,1400,250,.08,.35)
# overlap
a=q('d1');pad(a-.3,9,[41,53,57,60,64],.045,1500);pad(a+8,6,[43,55,58,62,65],.045,1200);pad(a+13.5,6.5,[45,52,57,61],.04,1100);sub(a,19,29,.07);bells(a+1,a+8,.55,[69,72,76,81,79,76],.014);whoosh(q('d2',1)-.6,3.2,2600,300,.07,.4)
# coins
import random
YP=(((1,1),q('e1',1)),((0,0),q('e1',2)),((1,0),q('e1',3)),((0,1),q('e1',4)))
for i,(_,t_) in enumerate(YP):
    for j in range(2): land(t_-.98+.05*j+.1+.95,.05,-.6+.4*i+.1*j)
a=q('e1');sub(a,33,38,.045);pad(a+.5,11,[50,57,62],.026,800,2);pad(a+11.5,8.5,[46,53,58,62],.034,900);pad(a+19.6,6,[48,55,60,64],.036,1000);pad(a+24.6,10,[50,57,62,65,69],.045,1500);bell(q('e3',1),81,.05,0,1.5);bell(q('e4'),86,.04,0,1.5)
whoosh(q('e2')+.5,2.4,1200,4200,.05,.6);x=tt(2.4);add(fx,q('e3',1)-.1,flt(r.standard_normal(len(x)),[1500,5200],'band')*env(2.4,.3,.6)*.5,.03,rv=.2)
import ast
P=[(q('e5')+.35,1),(q('e5',1)+.7,2),(q('e6')+1.2,3),(q('e6')+3.4,4),(q('e7')+.15,5),(q('e7')+2.0,6),(q('e7')+3.75,7)]
for t0,n in P:
    d=np.random.default_rng(n).uniform(0,.22,100);whoosh(t0,.7,700,2600,.05,.5)
    for i in range(100): clink(t0+d[i]+.8,.0075,(i%10-7)/8);clink(t0+d[i]+.94,.003,(i%10-7)/8)
a=q('e5');pad(a-.3,7,[43,55,58,62],.045,1300);pad(a+4.5,8,[45,52,57,61,64],.045,1300);pad(q('e7')-.2,5.4,[46,53,58,62,65],.05,1700,1.);riser(q('e7')+.2,4.5,50,62,.035);boom(q('e7')+4.6,.4,95,36);pad(q('e7')+4.4,4,[41,53,57,60,65,69],.055,2200,.3)
# papers
a=q('f1');pad(a+.2,10.5,[50,57,60,65],.036,1000);pad(a+10,9,[48,55,60,64],.04,1200);sub(a,26,38,.045);bells(a+.6,a+9.5,.75,[74,77,81,79],.012,1.2);wind(a-.1,.7,.05,(1500,6000),.1,.5);wind(q('f2',2)-.3,.7,.05,(1500,6000),.1,.5)
for i,z in enumerate(np.linspace(q('f2',1)+1.2,q('f2',1)+4.4,40)): bell(z,int(90-28*i/40),.009,r.uniform(-.6,.6),.5,fx)
pad(q('f2',2)-.4,7,[46,53,57,62],.038,900,1.5,2)
# sea: noise that turns into one tone
a=q('g1');b=q('g2',1);wind(a-.2,b-a+14,.07,(180,2400),1.5,9)
x=tt(q('h1')-a);u=np.clip((x-(b-a))/16,0,1)
for m in range(26):
    f0=r.uniform(90,900);f=f0*(1-u)+(146.83*(1+(m%3)) )*u;am=.5+.5*np.sin(2*np.pi*r.uniform(.3,1.4)*x*(1)+r.uniform(0,6))*(1-u);v=np.sin(2*np.pi*np.cumsum(f)/SR+r.uniform(0,6))*am*(.35+.65*u)/(1+(m%3));add(mus,a,v*env(len(x)/SR,1.5,1.2)[:len(x)],.011,r.uniform(-.8,.8),.5)
sub(b,21,26,.13,3);pad(b+.2,10,[38,50,57,62,66],.055,1800,3);pad(b+9.5,12.5,[43,50,59,62,66,69],.055,2000,2);boom(b+.6,.35,80,30);bells(b+1.5,q('h1')-1.5,.5,[74,78,81,86,81,78],.016,1.3)
# 1995
a=q('h1');pad(a-.2,8,[45,57,61,64],.04,1100);pad(a+7,7.5,[47,54,59,62],.042,1200);sub(a,28,33,.055);whoosh(q('h1',1)+7.6,2.2,300,2600,.12,.35);x=tt(.12);add(fx,q('h1',1)+9.8,flt(r.standard_normal(len(x)),[1500,7000],'band')*np.exp(-x*45),.3,rv=.2)
pad(q('h2')-.2,6,[43,55,59,62],.045,1400);pad(q('h2',1)-.2,5,[45,57,61,64],.048,1700);pad(q('h2',3)-.2,8,[50,57,62,66,69],.055,2200,.8)
for k,n in((1,74),(3,81)): riser(q('h2',k)+.4,2.0,n-12,n,.03);bell(q('h2',k)+2.3,n+12,.05,0,1.6)
# stripes
a=q('i1');pad(a,8,[47,54,59,62],.042,1200);sub(a,26,35,.06);pad(q('i2')-.2,4.6,[43,55,59,62],.04,1100);pad(q('i2',1)-.1,9.4,[45,52,57,61,64],.048,1500,1.5);riser(q('i2',1)+1.,5.4,57,69,.05);boom(q('i3')-.1,.45,95,34);pad(q('i3')-.1,11,[50,57,62,66,69,74],.055,2300,.3);bells(q('i3')+.2,q('j1')-1,.36,[74,78,81,86,90,86,81,78],.018,1.1)
# close
a=q('j1');pad(a-.2,8,[47,54,59,62,66],.045,1400);pad(a+7,7,[43,55,59,62,66],.05,1700);pad(q('j1',3)-.2,7,[45,57,61,64,69],.052,1900);pad(q('j2',1)-.4,T-q('j2',1)+.2,[38,50,57,62,66,69,74],.06,2300,1.8,3.5);sub(a,T-a,38,.07,2,3);sub(q('j2',1),T-q('j2',1),26,.10,2,3);boom(q('j1',3)+.4,.3,80,32);bells(q('j1',3)+.6,T-3.4,.5,[74,78,81,86,90,86],.02,1.5)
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
