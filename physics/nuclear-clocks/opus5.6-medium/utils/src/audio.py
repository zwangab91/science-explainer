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
def tt(d): return np.arange(int(round(d*SR)))/SR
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
    n=r.standard_normal(int(round(d*SR)));x=np.linspace(0,1,len(n));out=np.zeros(len(n));B=48;L=len(n)//B;w=np.hanning(2*L)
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
    n=r.standard_normal((int(round(d*SR)),2));add(fx,t,flt(n,f,'band',1)*env(d,a,rl)[:,None],g,rv=.3)
def noise(t,d,f,g,e): n=r.standard_normal((int(round(d*SR)),2));n=flt(n,f,'band',1);add(fx,t,n*e[:len(n),None],g,rv=.25)
def tick(t,f=900,g=.05,pan=0.,dec=60): x=tt(.12);add(fx,t,(np.sin(2*np.pi*f*x)+.4*np.sin(2*np.pi*f*2.01*x))*np.exp(-x*dec)*np.clip(x/.001,0,1),g,pan,.3)
def hum(t,d,f=110,g=.03,a=1.,rl=.8,am=0.): x=tt(d);add(fx,t,(np.sin(2*np.pi*f*x)+.4*np.sin(2*np.pi*f*2.005*x)+.15*np.sin(2*np.pi*f*3.01*x))*(1-am+am*np.sin(2*np.pi*3.5*x))*env(d,a,rl),g,rv=.35)
def glide(t,d,fs,g=.05,a=.3,rl=.4): # pitch follows a curve fs(time)
    x=tt(d);tq=np.linspace(0,d,int(d*100)+2);f=np.interp(x,tq,[float(fs(t+z)) for z in tq]);p=2*np.pi*np.cumsum(f)/SR;add(fx,t,(np.sin(p)+.3*np.sin(2*p))*env(d,a,rl),g,rv=.35)
def tock(t,g,k=1.): tick(t,1900*k,g,-.15,120);tick(t,410*k,g*1.1,-.1,55);tick(t+.012,3300*k,g*.5,.1,160)
import film as F
# the speck: quiet, a slow heartbeat of light
pad(0,9.5,[50,57,62,66],.045,1100,1.8);sub(0,10,38,.06,2);hum(.4,q('a1',2)-.4,220,.010,1.5,1.)
a=q('a1',2);pad(a-.3,q('a2')-a+1.2,[46,53,58,62,65],.042,1200);sub(a+2,8,34,.06)
for z in np.arange(q('a1',3)-.2,q('a2')+.2,1.05): bell(z,74,.024,.1,1.4)
boom(q('a1',4),.22,72,34);bell(q('a1',4)+.05,81,.05,0,2.)
a=q('a2');pad(a-.3,4,[45,52,57,60],.042,1000);sub(a,3.4,33,.07);z=q('a2',1);riser(z-.3,1.9,45,57,.045);zt=z+1.62
boom(zt,.42,90,33);pad(zt-.4,q('b1')-zt+1.4,[38,50,57,62,66,69,74],.058,2200,.9,1.8);bells(zt+.2,q('b1')-.5,.5,[74,81,78,86,81,90],.022,1.3)
for z in np.arange(zt+.1,q('b1')-.2,.5): tock(z,.035)
# pendulum: a tick at each end of the swing
a=q('b1');pad(a-.3,8.2,[43,50,55,59],.036,1000);pad(q('b2')-.3,9.2,[45,52,57,60],.036,900);sub(a,15.5,31,.05)
tq=np.arange(a,q('c1')-.2,1/240);sg=np.array([np.sin(F.pphase(z)) for z in tq]);v=np.diff(sg)
for j in np.where(v[1:]*v[:-1]<0)[0]: tock(tq[j+1],.075)
# light, then a laser that drifts and is tuned in: its pitch follows the setting
a=q('c1');pad(a-.3,10.5,[50,57,62,66],.042,1500);sub(a,10,38,.055);whoosh(q('c1',1)-.5,1.6,400,2600,.13,.45,-.5,.4);bell(q('c1',1),86,.04,0,1.6)
a=q('c2')-.1;pad(a,13.5,[46,53,58,62],.036,1100);sub(a,14,34,.05);glide(q('c1',3)-.1,q('c3')-q('c1',3)+.1,lambda z:233.1*2**(F.tune(z)/7),.030,.4,.6)
tq=np.arange(a+.8,q('c3')-.2,.12)
for z in tq:
    rr=1/(1+4*float(F.tune(z))**2)
    if rr>.3: tick(z,r.choice([932,1175,1397,1865]),.014*rr,r.uniform(-.5,.6),45)
bell(q('c2',2)+1.5,82,.05,.2,2.);pad(q('c2',2)+1.2,5.2,[53,58,62,65,70],.036,1700,1.)
a=q('c3');pad(a-.3,9.5,[43,50,55,58],.040,800);sub(a,9.3,31,.06);z=q('c3',2);wind(z-.2,q('d1')-z+.1,.055,(250,1500),.8,.8);glide(z-.2,q('d1')-z,lambda y:116.5*(1+.025*np.sin(5*y)+.018*np.sin(11.3*y)),.035,.6,.6)
# stadium, pea, nucleus
a=q('d1');pad(a-.3,4,[48,55,60,64],.040,1300,1.);pad(q('d1',1)-.3,5.8,[45,52,57,60,64],.046,1700,1.);sub(a,8,36,.06);s0=q('d1',1)-.2;wind(s0,2.2,.05,(300,1500),.5,1.);whoosh(s0+1.3,2.6,2200,250,.20,.75);boom(s0+3.75,.22,80,34);bell(s0+3.8,86,.05,0,1.4)
z=q('d1',1,1)+.6;whoosh(z,2.2,300,1800,.20,.8);boom(z+2.0,.34,75,30);a=q('d2');pad(a-.2,9,[46,53,58,62,65],.044,1400,1.2);sub(a,8.6,34,.07)
z=q('d2',1)+1.1;glide(z-.6,1.7,lambda y:220+260*F.ss(z+.7,z+1.1,y),.04,.2,.4);bell(z+1.05,81,.06,.2,1.8);bell(z+1.12,88,.03,.3,1.6)
# stair, tower, and down again
a=q('e1');pad(a-.3,5,[43,50,55,58],.036,900);z0=q('e1',2)+1.2;pad(q('e1',2)-.4,8.6,[41,48,53,56,60],.044,1200);sub(a,12,29,.07);riser(z0,3.3,41,77,.05);whoosh(z0,3.3,200,2600,.16,.9);boom(z0+3.3,.42,85,28)
z1=q('e2')+.1;whoosh(z1,2.0,2600,200,.18,.55);boom(z1+1.95,.24,70,34);a=q('e2');pad(a+.8,10.8,[50,57,62,66,69],.044,1600,1.2);sub(a+1,10,38,.06);bell(q('e2',2)+.2,81,.055,0,1.8);bell(q('e2',2)+.75,86,.045,0,1.8)
for z in np.arange(1,400)/.55:
    if q('e2',3)+1.6<z<q('f1')-.7: bell(z+.75,[81,86][int(z*.55)%2],.026,.1,1.)
# search: a long fall through the numbers, locking on
a=q('f1');pad(a-.3,4.5,[45,52,57,60],.036,900);zz=q('f1',1)+2.6;ze=q('f1',2,1)-.1;pad(zz-1.,ze-zz+2,[41,53,57,60,64],.042,1500,1.);sub(a,11.3,33,.06)
ch=np.linspace(0,1,56)
for i,u in enumerate(ch): tick(zz+u*(ze-zz),500*2**(u*2.2),.030*(.35+.65*u),.5*np.sin(i*1.9),60)
whoosh(zz,ze-zz,250,3200,.15,.92);boom(ze,.22,78,34);bell(ze,86,.05,0,1.6)
# hit, switch off, afterglow that fades like the light does
a=q('f2');hit=a+1.9;of=q('f2',1)+1.75;hum(a+.4,of-a-.4,146.8,.030,.05,.05);boom(hit,.38,88,32);pad(hit-.3,of-hit+1.2,[50,57,62,66,69,74],.052,2200,.6,.9);bells(hit+.1,of-.3,.38,[81,86,90,93],.018,1.2);tick(of,300,.10,0,40)
n=q('f3')-of+.3;x=tt(n);add(fx,of,sum(np.sin(2*np.pi*hz(k)*x+k)*(1+.2*np.sin(2*np.pi*(.2+.03*k)*x)) for k in(74,78,81,86))*np.exp(-x*190/630.)*np.clip(x/.02,0,1)*np.clip((n-x)/.4,0,1),.018,rv=.6);sub(of,n,38,.06,.6,1.)
# not nuclear power: calm, one step up, one step down
a=q('f3');pad(a-.3,q('g1')-a+.7,[43,55,59,62],.038,1100);sub(a,10.5,31,.05);z=q('f3',3)+.55;bell(z,81,.06,-.3,1.4);bell(z+1.05,74,.06,.3,1.6)
# the loop: two checks, a pair of notes that splits when the laser is off
a=q('g1');pad(a-.3,7,[45,52,57,60],.036,1000);pad(q('g1',3)-.4,8.6,[46,53,58,62],.036,1100);sub(a,q('g3')-a,33,.05);hum(q('g1',1)-.1,q('g3')-q('g1',1),110,.013,.6,.5)
glide(F.G0-.2,F.G1-F.G0+.1,lambda y:220*2**(F.offs(y)/300),.038,.3,.3);bell(F.G0+1.7,81,.05,0,1.2)
for i in range(1,400):
    z=(i*.5+.25)/1.15
    if F.G1+.5<z<q('g3')-.2:
        s=1 if i%2==0 else -1;o=F.offs(z);tick(z,(520 if s<0 else 660)*2**(o*s/140),.075*(1.4-F.LL(o+s*F.PD)),.45*s,32)
for z in(F.N1,F.N2,F.N2+1.6): whoosh(z-.05,.5,900,400,.09,.4,.3,-.2)
a=q('g3');pad(a-.3,q('h1')-a+.5,[50,57,62,66],.044,1500,1.);sub(a,5.5,38,.06);glide(a+.1,q('g3',0,1)-a+1.2,lambda y:196*2**(max(y-a,0)*.13),.026,.5,1.);bell(q('g3',1),74,.05,0,2.);bell(q('g3',1)+1.,81,.04,0,2.)
# two cities, then a third
a=q('h1');pad(a-.3,8.6,[43,55,59,62,66],.046,1600);pad(q('h1',2)-.4,9.2,[45,52,57,61,64],.044,1600);sub(a,16.4,31,.065);boom(a,.2,70,32)
for z,k,p in((q('h1',1),79,-.35),(q('h1',1)+1.05,83,.4),(q('h1',3)+.5,86,.5)): boom(z,.16,90,40);bell(z,k,.07,p,2.2);bell(z+.02,k-12,.05,p,2.2)
bells(q('h1',2),q('h1',3),.62,[74,79,83,86],.012,1.2)
# the honest part
a=q('i1');pad(a-.3,3,[45,52,57,60],.036,900,.8);pad(q('i1',3)-.3,10,[41,48,53,57],.036,1000);sub(a,13.6,33,.055);boom(q('i1',1),.26,66,30)
for z,k in((a+.4,57),(q('i1',3)+2.8,69),(q('i1',4)+.6,81)): glide(z,1.2,lambda y,z=z,k=k:hz(k-12)*2**(F.ss(z,z+1.1,y)),.035,.1,.3);bell(z+1.1,k,.045,.2,1.5)
a=q('i2');pad(a-.3,9.6,[43,50,55,58,62],.036,1000);sub(a,9.2,31,.055)
for i,v in enumerate((1.09,-.65,.62,-.58,.84)): z=q('i2',1)-.2+.62*i;tick(z,1200,.05,.2,70);bell(z,74+round(v*5),.055,-.2+.1*i,1.2)
# why it matters
a=q('j1');pad(a-.3,5.5,[46,53,58,62,65],.044,1500);pad(q('j1',1)+2.6,8,[41,53,57,60,65],.046,1700);sub(a,10.2,34,.06);bell(q('j1',1)+.6,81,.045,0,2.)
a=q('j2');pad(a-.3,7.6,[45,52,57,60],.038,1000);z=q('j2',2);pad(z-.4,4.4,[41,48,53,56],.040,1100);sub(a,15,29,.08);boom(a+.1,.22,60,28);whoosh(z+1.4,2.4,250,2600,.19,.85);boom(z+3.75,.28,76,32);w0=q('j2',3)+.1;b=q('j3')-.15;pad(w0-.4,b-w0+.9,[46,53,58,61],.036,1200,.6)
for lo,hi in((55,0),): glide(w0,b-w0,lambda y:110*(1+.0*y),.04,.4,.3);glide(w0,b-w0,lambda y:330*2**(.6*np.sin((y-w0)*2.6)),.05,.4,.3)
a=q('j3');pad(a-.3,7,[45,52,57,59],.036,900);pad(q('j3',2)-.4,7.2,[43,50,55,59,62],.040,1100);sub(a,12.8,33,.06);glide(q('j3')+1.4,q('j3',2)-a-1.4,lambda y:110*2**(.25*np.sin((y-a)*2.4)),.035,.8,.8)
for i in range(26): tick(q('j3',2)-.1+i*2.5/26,740,.026,-.6+1.2*i/26,70)
bell(q('j3',3),74,.05,0,2.)
# how far along
a=q('k1');pad(a-.3,7,[46,53,58,62],.042,1300);pad(q('k1',1)-.3,7,[41,53,57,60,65],.046,1700);sub(a,12.6,34,.06)
for z,k in((a+1.,62),(q('k1',1)+.4,77),(q('k1',2)-.1,69)): glide(z,1.2,lambda y,z=z,k=k:hz(k-12)*2**(F.ss(z,z+1.1,y)),.035,.1,.3);bell(z+1.1,k,.05,.2,1.6)
# atom, nucleus, crystal
a=q('k2');pad(a-.3,5,[45,52,57,61,64],.044,1400);sub(a,T-a,38,.06,2,3);z=q('k2',2);whoosh(z-.5,1.9,300,2000,.18,.85);boom(z+1.3,.32,78,32);bell(z+1.35,81,.055,0,2.)
pad(z+.2,T-z-.3,[38,50,57,62,66,69,74],.060,2200,1.5,3.2);sub(z+1,T-z-1,26,.09,1.5,3);e=F.EN;boom(e+.6,.28,80,32);bells(e+.6,T-1.8,.5,[74,78,81,86,90,86],.018,1.5)
for z in np.arange(e+.6,T-1.6,.5): tock(z,.030)
# ---- reverb, voice, mix ----
L=int(3.*SR);ir=r.standard_normal((L,2))*np.exp(-np.arange(L)/SR*2.2)[:,None];ir=flt(flt(ir,5200),180,'high');ir[:int(.012*SR)]=0;ir/=np.sqrt((ir**2).sum(0))
wet=np.stack([fftconvolve(send[:,c],ir[:,c])[:N] for c in(0,1)],1)
v,s0=sf.read('audio/vo.wav');v=resample_poly(v,2,1);v=np.pad(v,(0,max(0,N-len(v))))[:N];v=flt(v,75,'high')
e=np.sqrt(sosfiltfilt(butter(2,12/(SR/2),output='sos'),v**2).clip(1e-9));v=v*np.where(e>.07,(e/.07)**(-.4),1);v/=np.abs(v).max();v=v+.18*flt(v,[2500,6500],'band')
a=np.clip(sosfiltfilt(butter(1,2.0/(SR/2),output='sos'),(e>.012).astype(float)),0,1)
bed=((mus*1.15+wet*.62)*(1-.52*a)[:,None]+fx*(1-.55*a)[:,None])*.86
tm=np.arange(N)/SR
mix=bed+v[:,None]
mix*=np.clip((T-.05-tm)/1.6,0,1)[:,None]*np.clip(tm/.3,0,1)[:,None];mix=np.tanh(mix*1.02)/1.02
rms=lambda q:20*np.log10(np.sqrt((q[q!=0]**2).mean()));print('voice',rms(v[a>.9]),'bed under',rms(bed[a>.9]),'bed alone',rms(bed[a<.1]))
sf.write('audio/mix.wav',mix.astype(np.float32),SR,subtype='FLOAT')
