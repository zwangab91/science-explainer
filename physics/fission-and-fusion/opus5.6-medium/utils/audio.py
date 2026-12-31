import numpy as np,soundfile as sf,json
from scipy.signal import butter,sosfilt,sosfiltfilt,fftconvolve,resample_poly
SR=48000;T=json.load(open('cues.json'))['dur']+.03;N=int(T*SR);r=np.random.default_rng(8)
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

from cueq import q
import json as J_
DUR_=T
boomt=lambda t,g:boom(t,g,95,34,3)
def tick(t,g=.03,p=0,f=2400): add(fx,t,np.sin(2*np.pi*f*tt(.05))*np.exp(-tt(.05)*130),g,p,.4)
def hiss(t,d,f0,f1,g,a=1.,rl=1.):
    n=r.standard_normal((int(d*SR),2));add(fx,t,flt(n,[f0,f1],'band')*env(d,a,rl)[:,None],g,rv=.2)
def arp(a,b,st,notes,g,dec=1.): [bell(z,notes[i%len(notes)],g,np.sin(i*1.7)*.65,dec) for i,z in enumerate(np.arange(a,b,st))]
Q=q

A2=q('a2');A3=q('a3');A4=q('a4');T1=q('a4',1,1)
def snap(t,g=1.,n=(62,69,74,78)): boom(t,.42*g,150,48,1.6);[bell(t+.03*i,x+12,.045*g,(-1)**i*.4,1.8,fx) for i,x in enumerate(n)];hiss(t,1.4,1500,8000,.05*g,.01,1.2)
def crack(t,g=1.): boom(t,.75*g,115,30,2.8);hiss(t,1.6,300,6000,.09*g,.01,1.4)
# hook
pad(.1,9,[38,50,57,62],.045,900,1.5);sub(.1,14,38,.07);arp(1.6,11,1.1,[74,77,81,86,84,81],.016,1.6);pad(7.5,6,[36,48,55,60,64],.045,1100)
whoosh(A2-.2,1.7,300,4200,.13,.85);crack(A3-.95,.9);pad(A3-.4,5.5,[41,53,57,60,65],.06,2200,.8,2);snap(q('a3',1)+1.35,.9)
for j in(0,1): crack(A4+1.55+j*3.6,.55);snap(A4+1.75+j*3.6,.6)
pad(A4,7,[45,52,57,60],.045,900);riser(T1-2.2,2.6,45,62,.05)
b1=q('b1');boom(T1+.45,.6,90,31,3.5);pad(T1+.3,6.2,[38,50,57,62,66,69],.075,2600,.6,3);sub(T1+.3,6,26,.10,.5,2.5);[bell(T1+.9+.3*i,n,.045,(-1)**i*.5,2.2) for i,n in enumerate([74,78,81,86,90])]
# two forces
whoosh(b1,3.4,2600,240,.09,.35);pad(b1+1,9,[38,45,53,57],.045,900);b2=q('b2');b3=q('b3');pad(b2-.2,9,[43,50,55,59,62],.045,1300);[bell(z,71+(i%3)*4,.018,np.sin(i),.7,fx) for i,z in enumerate(np.arange(b2+.4,b3-.3,.42))]
pad(b3-.2,9,[40,47,55,59],.045,900);[boom(z,.10,120,60,.6) for z in np.arange(b3+.3,q('c1')-.4,.55)]
c1,c2=q('c1'),q('c2');Tj=q('c1',2)+2.35;pad(c1,8,[45,52,60,64],.036,900);whoosh(Tj-2.2,2.3,300,3000,.12,.96);snap(Tj,1.1);pad(Tj,9,[41,53,57,60,65],.055,1800,.2);pad(c2+2,10,[43,50,59,62,67],.048,1500)
for i,z in enumerate((q('c2',1)+.45,q('c2',1)+1.75,q('c2',2)+.35)): whoosh(z-.75,.8,500,2600,.08,.95);snap(z,.65,(62+i*2,69+i*2,74+i*2,78+i*2))
# giants
d1,d2,d3=q('d1'),q('d2'),q('d3');Tc=q('d3',1)+2.15;boom(d1,.45,80,30,3);pad(d1-.2,12,[36,48,51,55],.05,800);sub(d1,20,24+12,.09);pad(d1+9,10,[34,46,50,53],.05,900)
for i,z in enumerate(np.linspace(d2+.3,q('d2',1)+1.6,46)): tick(z,.022,np.sin(i)*.7,900+i*28)
pad(d3-.2,4,[39,46,51,55],.05,900,1,1);riser(d3+.4,Tc-d3-.4,40,58,.05);crack(Tc,1.);pad(Tc,8,[38,50,54,57,62],.06,2000,.2)
e0,e1,f1,f2=q('e1'),q('e1',1),q('f1'),q('f2');pad(e0-.2,7.5,[43,50,57,62],.045,1200);whoosh(e0+1.9,1.4,2600,900,.05,.5);whoosh(e0+2.8,1.4,900,2600,.05,.5);bell(e1+1.2,81,.05,0,2)
# the valley: open, big
boomt(f1-.1,.5);pad(f1-.4,7,[38,50,57,62,66,69],.075,2400,.8,2.5);sub(f1-.3,24,26,.10,1,3);pad(f1+5.5,7,[43,50,59,62,67],.062,2000);pad(f2-.2,8,[45,52,57,61,64],.055,1700);arp(f1+.2,f1+3,.22,[86,83,81,78,76,74,73,74,76,78],.016,1.)
r0=q('f2',2)
for i,z in enumerate((r0+.9,r0+2.4,r0+4.0)): snap(z,.6,(62-i*2,66-i*2,69-i*2,74-i*2))
pad(f2+7.5,8,[42,50,57,62,66],.055,1900);[bell(q('f2',3)+.2+.12*i,n,.04,0,2,fx) for i,n in enumerate([74,78,81,86])]
g1,g2,g3,g4=q('g1'),q('g2'),q('g3'),q('g4');T0=q('g1',1)+.7;pad(g1-.2,6,[43,50,55,59,62],.05,1800);snap(T0,.9);whoosh(T0,2.,3600,260,.16,.8);boom(T0+1.9,.8,100,30,3);snap(T0+1.9,.8);pad(T0+1.8,9.5,[38,50,57,62,66,69],.06,2300,.2)
T0=q('g2',1)+.75;pad(g2-.2,7,[40,47,55,59],.048,1200);crack(T0,.8);whoosh(T0,1.7,1600,300,.09,.8);boom(T0+1.7,.35,100,40,1.5);pad(g2+6.5,7,[36,48,55,59,64],.048,1300)
r1=q('g3')+1.3
for n in(3,4):
    for j in range(n): z=r1+(j+.8)*3.4/n;tick(z,.12,.4 if n==3 else -.4,3000);bell(z,86-3*j,.022,.4 if n==3 else -.4,.6,fx)
pad(g3+.5,8,[45,52,57,60],.045,1100);boom(g4+.1,.5,70,28,4);pad(g4-.1,10,[38,45,50,57],.055,900);sub(g4,9,26,.10)
# barriers
h1,h2,h3=q('h1'),q('h2'),q('h3');Ts=q('h1',1)+.3;pad(h1-.2,11,[41,48,56,60],.05,800);[(whoosh(Ts+j*2.75+.15,1.25,300,1400,.09,.96),boom(Ts+j*2.75+1.35,.4,170,60,1.)) for j in range(2)]
Tf=q('h2',1)+2.95;hiss(h2-.2,7,120,900,.07,1,1.5);pad(h2-.2,5,[39,46,51,58],.055,1500);riser(Tf-2,2,52,69,.05);snap(Tf,1.2);pad(Tf,3.5,[41,53,57,60,65,69],.06,2600,.1,1.5)
Tn=q('h3',1)+1.5;Tc=q('h3',2)+2.25;pad(h3-.1,7,[36,43,51,55],.045,800);whoosh(Tn-1.4,1.45,2500,700,.07,.97);tick(Tn,.12,0,1300);boom(Tn,.25,120,55,1);riser(Tc-1.8,1.8,40,60,.05);crack(Tc,1.1);pad(Tc,7,[38,45,50,53,57],.06,1600,.2)
for g in range(3):
    for j in range((3,6,12)[g]): z=Tc+.24+(g+1)*1.05+.012*j;boom(z,.30/(g+1)**.7,130-8*j,45,1.2)
    hiss(Tc+.24+(g+1)*1.05,.9,400,6000,.05,.01,.8)
# dying star
i1,i2,i3=q('i1'),q('i2'),q('i3');Tc=q('i1',3)+.55;up=q('i1',3)+3.55;pad(i1-.2,5,[45,52,57,60],.045,1000);boom(q('i1',1)+.1,.4,75,30,2.5);pad(i1+3.6,7,[38,45,53,57],.055,1000);sub(i1+3.6,6,26,.10);whoosh(Tc-.9,1.3,3000,120,.16,.9);boom(Tc+.45,1.,100,25,4);crack(Tc+1.75,.9);hiss(Tc+.5,3,80,700,.07,.1,2)
riser(up,2.4,38,57,.05);pad(up-.2,4,[43,50,55,58,62],.055,1800,.5,1);Tm=i2+3.1;pad(i2-.2,4,[41,48,53,56],.05,900)
x=tt(3.2);u_=x/3.2;f=38+110*u_**5;add(fx,Tm-3.2,np.sin(2*np.pi*np.cumsum(f)/SR)*u_**1.5*np.clip((3.2-x)/.03,0,1),.22,rv=.2)
boom(Tm,1.1,110,24,4.5);hiss(Tm,3.2,200,7000,.10,.01,3);pad(Tm,6.5,[38,50,57,62,65],.055,1700,.3)
for z in np.sort(r.uniform(Tm+1.6,i3-1.5,60)): tick(z,.03,r.uniform(-.8,.8),r.choice([700,880,1050]))
pad(i3-.6,8,[43,50,58,62,65],.055,1500);T0=i3+1.55;crack(T0,.6);[bell(T0+.3+.35*i,n,.03,(-1)**i*.5,2) for i,n in enumerate([86,82,79,74,70])]
# recap
j1,j2=q('j1'),q('j2');pad(j1-.4,7,[38,50,57,62],.05,1500);pad(q('j1',1),5.5,[43,50,59,62,67],.05,1700);pad(q('j1',2),5.5,[45,52,57,61,64],.05,1700);pad(j2-.3,6,[42,50,57,62,66],.06,2000);z=q('j2',1)+3;pad(z,6.4,[38,50,57,62,66,69,74],.072,2600,.8,3.6);sub(j2,10,26,.10,1.5,3.5);boomt(q('j2',1,1)+.1,.35);arp(j2+.5,DUR_-2,.46,[74,78,81,86,90,86,81,78],.018,1.8)
for T in(q('j1',1)+2.2,q('j1',2)+2.2,j2+1.6,j2+3.2,j2+4.8): whoosh(T,1.9,2200,500,.05,.85);bell(T+1.85,74,.04,0,1.6,fx)
# ---- reverb, voice, mix ----
L=int(3.*SR);ir=r.standard_normal((L,2))*np.exp(-np.arange(L)/SR*2.2)[:,None];ir=flt(flt(ir,5200),180,'high');ir[:int(.012*SR)]=0;ir/=np.sqrt((ir**2).sum(0))
wet=np.stack([fftconvolve(send[:,c],ir[:,c])[:N] for c in(0,1)],1)
v,s0=sf.read('audio/vo.wav');v=resample_poly(v,2,1);v=np.pad(v,(0,max(0,N-len(v))))[:N];v=flt(v,75,'high')
e=np.sqrt(sosfiltfilt(butter(2,12/(SR/2),output='sos'),v**2).clip(1e-9));v=v*np.where(e>.07,(e/.07)**(-.4),1);v/=np.abs(v).max();v=v+.18*flt(v,[2500,6500],'band')
a=np.clip(sosfiltfilt(butter(1,2.0/(SR/2),output='sos'),(e>.012).astype(float)),0,1)
bed=((mus*1.15+wet*.62)*(1-.42*a)[:,None]+fx*(1-.45*a)[:,None])*.80
tm=np.arange(N)/SR
for p,q_ in []: bed*=(1-np.clip((tm-p+1.2)/1.2,0,1)*np.clip((q_+.8-tm)/.8,0,1))[:,None]
mix=bed+v[:,None]
for tc,x in TONES: i=int(round(tc*SR))-len(x)//2;mix[i:i+len(x)]+=x[:,None]
mix*=np.clip((T-.05-tm)/1.6,0,1)[:,None]*np.clip(tm/.3,0,1)[:,None];mix=np.tanh(mix*1.02)/1.02
rms=lambda q:20*np.log10(np.sqrt((q[q!=0]**2).mean()));print('voice',rms(v[a>.9]),'bed under',rms(bed[a>.9]),'bed alone',rms(bed[a<.1]))
sf.write('audio/mix.wav',mix.astype(np.float32),SR,subtype='FLOAT')
