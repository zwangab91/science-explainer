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
from eng_q import q
def tick(t,g=.03,p=0,f=2400): add(fx,t,np.sin(2*np.pi*f*tt(.05))*np.exp(-tt(.05)*130),g,p,.4)
def hiss(t,d,f0,f1,g,a=1.,rl=1.):
    n=r.standard_normal((int(d*SR),2));add(fx,t,flt(n,[f0,f1],'band')*env(d,a,rl)[:,None],g,rv=.2)
def arp(a,b,st,notes,g,dec=1.): [bell(z,notes[i%len(notes)],g,np.sin(i*1.7)*.65,dec) for i,z in enumerate(np.arange(a,b,st))]
def snap(t,g=1.,n=(62,69,74,78)): boom(t,.42*g,150,48,1.6);[bell(t+.03*i,x+12,.045*g,(-1)**i*.4,1.8,fx) for i,x in enumerate(n)];hiss(t,1.4,1500,8000,.05*g,.01,1.2)
def crack(t,g=1.): boom(t,.75*g,115,30,2.8);hiss(t,1.6,300,6000,.09*g,.01,1.4)
def click(t,n,g=.05,p=0): tick(t,.10,p,2600);bell(t,n,g,p,1.3,fx)
E1=T
# ring and title
pad(.1,9,[38,50,57,62],.045,900,1.5);sub(.1,14,38,.07);arp(1.8,q('a2',1),1.1,[74,77,81,86,84,81],.015,1.6);pad(7.6,6.5,[41,53,57,60,64],.045,1200);riser(q('a2',1)-.2,2,50,62,.035)
z=q('a2',1,1)+.4;boom(z,.5,90,31,3.5);pad(z-.2,5,[38,50,57,62,66,69],.07,2400,.6,2.5);[bell(z+.2+.28*i,n,.045,(-1)**i*.5,2.2) for i,n in enumerate([74,78,81,86,90])]
# table
b1=q('b1');pad(b1-.3,9,[43,50,55,62],.045,1100);whoosh(q('b2',2)-1.,1.2,400,1800,.07,.8)
for (k,n) in ((2,74),(3,81),(4,86)): bell(q('b2',k)+.15,n,.06,0,2.2,fx);tick(q('b2',k)+.15,.06)
whoosh(q('b2',3)-.4,.8,500,2200,.06,.7);whoosh(q('b2',4)-.4,.9,500,2400,.06,.7);pad(q('b2',2)-.3,8,[45,52,57,64],.04,1200);pad(q('b3')-.3,6,[38,45,53,57],.045,800)
tb=q('b3',1)+1.;[snap(tb+d,g,(62+k,69+k,74+k,78+k)) for d,g,k in((.1,.75,0),(1.,.6,5),(3.1,.3,9))];pad(tb,7,[41,53,60,65],.05,1600,.6)
# stars
c1=q('c1');pad(c1-.3,8,[36,48,55,60],.05,900);hiss(c1-.2,7.2,60,420,.07,1,1.);z=q('c1',1)-.1;whoosh(z-1.,1.2,200,2400,.13,.9);zf=z+(q('c1',2)-.15-z)*.54;snap(zf,.9);riser(q('c1',2)+.2,q('c2')-q('c1',2)-.3,38,55,.05)
z=q('c2')-.1;crack(z,1.15);boom(z,.9,100,25,4.5);hiss(z,4,80,1600,.09,.01,3.4);pad(z,5,[38,50,57,62,65],.055,1800,.2)
z=q('c3')-.1;pad(z,5,[43,55,59,62,66],.055,1700,.8);arp(z+.8,z+3.8,.42,[79,83,86,91,86,83],.017,1.8);whoosh(z+.4,3.2,300,900,.045,.6)
z=q('c4')+2.05;pad(q('c4')-.1,3,[40,47,55,58],.045,900,.6,.6);riser(q('c4')+.2,1.85,45,60,.045);crack(z,1.1);boom(z,.8,110,26,4);hiss(z,2.6,150,4000,.08,.01,2.2);pad(z,3,[40,52,59,64],.05,1800,.1)
z=q('c5')+.1;pad(z-.3,6,[38,50,57,62,66],.06,2000,.6);[bell(z+(k-3)*.085,62+[0,2,4,7,9][k%5]+12*((k-3)//10),.028,np.sin(k),1.1,fx) for k in range(3,31)];boom(q('c5',1)+1.5,.45,80,34,2.5)
# wall
d1=q('d1');pad(d1-.3,8,[36,48,51,55],.05,800);th=q('d1',2)+3.35;th2=q('d1',1)+1.;[(whoosh(x-1.1,1.15,300,1300,.09,.96),boom(x,.45,170,60,1.)) for x in(th2,th)];pad(d1+7.4,8,[34,46,50,53],.05,700);boom(q('d1',4)+.1,.4,80,28,3);[bell(q('d2')+x,n,.045,0,2) for x,n in((.3,69),(1.6,76))]
z=q('d3');pad(z-.2,7.5,[43,50,57,62],.05,1400);tin=[q('d3',3)+.65,q('d4')+.9,q('d4')+2.3];[(bell(x,n,.055,p,1.4,fx),boom(x,.22,120,60,.7)) for x,n,p in zip(tin,(74,76,78),(-.3,.3,-.3))];tf=q('d4',1)+1.05;riser(tf-1.6,1.55,57,69,.04);snap(tf,1.);pad(q('d4',1)-.2,6,[45,52,57,61,64],.055,1800,.6)
z=q('d5',2)+.35;pad(z-.4,5,[38,50,57,62,66],.055,1900,.6);[bell(z+i*.3,69+[0,2,4,7,9,12,14,16,19,21,24][i],.035,np.sin(i),1.1,fx) for i in range(11)]
# slow
e1=q('e1');pad(e1-.3,10,[33,45,52,57],.055,700,1.5);hiss(e1-.2,10,50,300,.06,1.5,1.5);t1=q('e1',1)+4.;t2=q('e1',1)+7.6
for x in(t1,t2): bell(x,71,.055,0,1.8,fx);boom(x,.22,120,60,.7)
[tick(x,.035*(1-.3*((i)%2)),.2*(-1)**i,1500) for i,x in enumerate(np.linspace(t1+.2,t2-.1,20))]
e2=q('e2');pad(e2-.2,7,[41,53,57,60],.05,1100);pad(e2+6,8,[43,50,58,62],.05,1200);z=q('e2',1)+1.9;[bell(z+i*.22,n,.045,0,2) for i,n in enumerate((81,84,86,89))]
pad(q('e3')-.2,8.3,[38,50,57,62,65],.052,1500);[snap(x,.4,(62+k,66+k,69+k,74+k)) for x,k in((q('e3')+1.2,0),(q('e3')+2.05,3),(q('e3')+3.25,5))];boom(q('e3',2),.4,80,30,3)
# storm
f1=q('f1');hiss(f1-.3,8.6,200,2600,.085,1.2,1.3);pad(f1-.2,8.5,[33,45,48,52,57],.055,1100,1,1.2);sub(f1,8,33,.09)
for x in np.sort(r.uniform(f1+.4,q('f1',2)+1.6,110)): tick(x,.028,r.uniform(-.8,.8),r.uniform(900,3000))
riser(f1+1.5,q('f1',2)-f1,38,58,.045)
import json as J;CL=J.load(open('clk.json'));pad(q('f2')-.1,7,[36,48,55,60],.045,900);pad(q('f3')-.3,6,[40,52,59,64],.045,1100)
for i,x in enumerate(CL[:-1]): click(x,67+i*2,.055+.004*i,.25*(-1)**i);boom(x,.20,130,60,.7)
riser(q('f3',2,1)+.1,CL[-1]-q('f3',2,1)-.15,52,71,.05);x=CL[-1];snap(x,1.3,(62,69,74,78));boom(x,.7,90,30,3.5);pad(x-.05,5,[38,50,57,62,66,69,74],.075,2600,.1,2.4);[bell(x+.15+.16*i,n,.04,np.sin(i*2),2.2) for i,n in enumerate((86,90,93,98))]
# neutron stars
g1=q('g1');pad(g1-.2,10,[34,46,53,58],.055,800,1);sub(g1+3.8,6,29,.11,.6,1.5);boom(q('g1',2)-.1,.6,85,26,3.5);TM=q('g2',3,1)+.55;g2=q('g2');pad(g2-.2,TM-g2+.1,[38,45,50,57],.055,900,1.2,.15)
x=tt(TM-g2);u=x/(TM-g2);f=34+20*u**3+75*u**16;add(fx,g2,np.sin(2*np.pi*np.cumsum(f)/SR)*(.12+.88*u**3)*(.7+.3*np.sin(2*np.pi*np.cumsum(1.2+5*u**6)/SR))*np.clip(x/.8,0,1)*np.clip((TM-g2-x)/.03,0,1),.20,rv=.2)
riser(TM-2.6,2.55,40,64,.06);crack(TM,1.3);boom(TM,1.2,110,23,5);hiss(TM,3.4,100,6000,.11,.01,3.1);pad(TM,3.2,[38,50,57,62,65],.055,1700,.3,1.4)
g3=q('g3');b=q('g3',1)-.15;m=b+1.1;fl=q('g3',2)+.95;a=g3-.2;pad(a,6.8,[41,48,53,60],.045,1000);x=tt(m-a);u=x/(m-a);f=42*(1.02-u)**(-.36);f=np.minimum(f,190);add(fx,a,np.sin(2*np.pi*np.cumsum(f)/SR)*(.25+.75*u**2)*np.clip(x/.5,0,1)*np.clip((m-a-x)/.03,0,1),.20,rv=.25);boom(m,.55,95,35,2)
crack(fl,.9);hiss(fl,1.6,1500,9000,.06,.005,1.4);pad(q('g3',3)-.1,6.6,[43,50,58,62,65],.055,1500);whoosh(q('g3',3),4.5,1800,260,.05,.4)
z=q('g4');pad(z-.2,4,[38,50,57,62,66],.058,2000,.5,1);[bell(z+.2+.14*i,74+[0,2,4,7,9][i%5]+12*(i//5),.035,np.sin(i),1.3,fx) for i in range(13)]
h=q('h1');pad(h-.2,7,[40,47,55,59],.048,900);x=q('h1',2)-.35;crack(x,.75);hiss(x,2.6,150,3000,.06,.01,2.3)
# answer
i1=q('i1');pad(i1-.3,6,[38,50,57,62,66,69],.075,2500,.5,2);sub(i1-.2,6,26,.10,.8,2);[bell(i1+.05+.06*k,62+[0,2,4,7,9][k%5]+12*(k//5),.022,np.sin(k),1.4,fx) for k in range(18)];snap(q('i1',1)-.1,.5)
i2=q('i2');pad(i2-.3,4,[43,50,55,59,62],.052,1400)
for i in range(11): x=i2-.2+.15+i*.24;boom(x,.20,110,45,1.);bell(x,[81,78,86,74,83,79,88,76,81,85,90][i],.020,np.sin(i*2.3)*.8,1.4,fx)
z=q('i2',1);pad(z-.2,7,[38,45,50,57,62],.058,1400,1.2);whoosh(z,4.5,180,900,.07,.8);bell(z+3.6,86,.03,0,2);pad(q('i2',2)-.4,5,[43,50,59,62,66],.055,1900,.8,1.4);arp(q('i2',2),q('i2',2)+3,.5,[81,86,90,86],.016,1.8)
j=q('j1');pad(j-.3,5,[45,52,57,61,64],.055,1600);bell(q('j1',1)+1.,74,.05,0,2.2,fx);[bell(q('j1',2)+.3+.25*k,78+k*4,.04,(-1)**k*.4,2,fx) for k in range(3)];pad(q('j1',2)-.3,4.,[43,50,59,62,67],.055,1800,.8,1.2)
z=q('j2');pad(z-.2,6,[42,50,57,62,66],.06,1900,.9,1.6);snap(z+.7,.55);pad(q('j2',0,1)-1.,E1-q('j2',0,1)+.9,[38,50,57,62,66,69,74],.075,2700,.9,3.);sub(z,E1-z-.2,26,.10,1.5,3.);boom(q('j2',0,1)+.15,.35,80,30,3);arp(z+1,E1-2,.48,[74,78,81,86,90,86,81,78],.018,1.9)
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
