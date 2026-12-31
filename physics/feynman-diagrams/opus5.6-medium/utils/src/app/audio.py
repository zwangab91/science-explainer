import numpy as np,soundfile as sf,json
from scipy.signal import butter,sosfilt,sosfiltfilt,fftconvolve,resample_poly
SR=48000;C=json.load(open('cues.json'));T=C['dur'];Q={(c['id'],c['i']):(c['t0'],c['t1']) for c in C['cues']};q=lambda a,i=0,e=0:Q[(a,i)][e];N=int(T*SR);r=np.random.default_rng(8)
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


def arp(t0,t1,st,ns,g,dec=1.):
    for i,z in enumerate(np.arange(t0,t1,st)): bell(z,ns[i%len(ns)],g,np.sin(i*1.7)*.7,dec)

Z=lambda k:q(k)
# A: red light, idling engine, soft city air; title
sub(0,q('b1')-1,33,.07,2.5,2);pad(.2,8.5,[45,52,57,60],.045,900,1.5);pad(8.2,8,[41,53,57,60],.045,1100);pad(15.6,8.6,[43,50,59,62],.045,1200)
x=tt(q('a4')+1.5);eng=sum(np.sin(2*np.pi*f*x+3*np.sin(2*np.pi*.7*x))*g for f,g in((27,.6),(54,1.),(81,.5),(108,.35),(162,.2)))*(1+.18*np.sin(2*np.pi*13.5*x));add(fx,0,flt(eng,260)*env(q('a4')+1.5,1.5,2.),.045)
air=flt(r.standard_normal((len(x),2)),[250,1500],'band');add(fx,0,air*env(q('a4')+1.5,2,2)[:,None],.030)
ti=q('a5',0,1)+.3;boom(ti,.42,95,33);pad(ti-.1,5.6,[45,52,57,60,64,69],.055,2200,.4,2.2);arp(ti+.2,ti+3.6,.42,[69,76,81,84,88,84],.024,1.3)
# B: electrons
b=q('b1')-.6;pad(b,10.5,[38,50,57,60],.042,900);pad(b+10,11.5,[41,48,57,60,64],.045,1300);sub(b,21,26+12,.07)
for tm in(q('b1',1)+.1,q('b1',2)+2.2): whoosh(tm-1.5,3.1,300,2200,.12,.5);boom(tm,.22,120,45,1.6);bell(tm+1.6,84,.05,-.4,1.4,fx);bell(tm+1.62,88,.05,.4,1.4,fx)
n0=q('b2')-.2;n1=q('b2',2)-.35;R=np.random.default_rng(3)
for z in n0+(n1-n0)*R.random(210)**.6: bell(z,R.choice([76,81,84,88,91,93,96]),.0075,R.uniform(-.9,.9),.3,fx)
# pen on paper
def scratch(t,d,g=.05,pan=0):
    n=r.standard_normal(int(d*SR));x=np.linspace(0,1,len(n));e=(.55+.45*np.sin(x*d*34+2*np.sin(x*d*9)))*np.clip(x*14,0,1)*np.clip((1-x)*14,0,1);add(fx,t,flt(n,[1800,6200],'band')*e,g,pan,.12)
a0=q('b2',2)-.35;pad(a0,5.6,[40,52,55,59],.04,800)
for i in range(8): scratch(a0+.15+i*.42,.9,.035,np.sin(i)*.4)
c=q('c1')-.7;pad(c,7,[45,52,57,61],.045,1300);pad(c+6.6,8,[42,54,57,61],.045,1400);sub(c,14,33,.06)
scratch(q('c1',1)-.1,1.2,.06,-.2);scratch(q('c1',1)+.7,1.2,.06,.2);scratch(q('c1',2)-.1,1.4,.06);bell(q('c1',3)+.6,81,.05,0,1.6,fx)
d=q('c2');pad(d-.3,9,[38,50,57,62,66],.045,1600);whoosh(q('c2',1)-.1,1.5,300,1200,.10,.8,-.7,0);bell(q('c2',2)+.05,76,.05,0,1.4,fx);whoosh(q('c2',2),1.5,900,3000,.07,.8);bell(q('c2',2)+1.5,83,.05,0,1.4,fx);whoosh(q('c2',3),1.5,1200,300,.10,.2,0,.7)
f0=q('c3')
for i in range(34): 
    if f0+.2+i*.066<q('c3',1): add(fx,f0+.2+i*.066,flt(r.standard_normal(int(.018*SR)),[900,5000],'band')*np.exp(-np.arange(int(.018*SR))/SR*260),.10,0,.05)
boom(q('c3',1)+.1,.25,110,42,1.8)
e=q('d1')-.4;pad(e,7,[41,53,57,60,64],.043,1300);pad(e+6.6,7.6,[43,50,55,59,62],.045,1500);sub(e,14,29,.06)
for i,n in((2,69),(3,74),(4,78)): bell(q('d1',i)+.05,n,.06,(i-3)*.4,1.6,fx)
for i in range(7): bell(q('d1',5)+1.3+i*.16,[69,72,76,79,81,84,88][i],.03,(i-3)*.2,1.2,fx)
e=q('d2')-.2;pad(e,8,[45,52,57,60,64],.045,1500);pad(e+7.6,9,[41,53,57,60,65],.045,1400);sub(e,16,33,.06);arp(q('d2',1),q('d3')-.4,.33,[69,72,76,81,76,72],.014,.9)
bell(q('d3')+.2,79,.05,0,2,fx)
e=q('d4')-.5;pad(e,9,[38,50,57,60],.042,1000);pad(e+8.6,9.5,[43,50,55,59,62],.046,1500);sub(e,17,26+12,.06)
for k in range(8):
    z=q('d4',1)+.2+k*2.6
    if z<q('e1')-1: whoosh(z,1.6,250,900,.05,.7)
bell(q('d4',2)+1.0,72,.06,.5,1.8,fx);bell(q('d4',4)+1.1,67,.06,0,2,fx)
# E sheets
def flick(t,g=.10,pan=0):
    n=int(.11*SR);add(fx,t,flt(r.standard_normal(n),[700,4200],'band')*np.sin(np.linspace(0,np.pi,n))**2,g,pan,.15)
    n=int(.03*SR);add(fx,t+.10,flt(r.standard_normal(n),1400)*np.exp(-np.arange(n)/SR*150),g*1.6,pan,.15)
e=q('e1')-.6;pad(e,8.6,[45,52,57,61,64],.045,1500);pad(e+8.2,8,[42,54,57,61,66],.05,1900);sub(e,16,33,.07)
for i in range(9): flick(q('e1',3)-.45+.45+i*.16,.10,(i%3-1)*.5)
for i in range(89): flick(q('e2')+.35+i*.022,.035,np.sin(i*2.3)*.8)
e=q('e3')-.5;pad(e,9,[38,50,57,60],.042,1000);pad(e+8.6,8.5,[41,53,57,60,64],.046,1400);sub(e,17,26+12,.06);boom(q('e3',1)+.2,.35,110,38,2.2);bell(q('e3',2)+.5,81,.05,.2,1.4,fx);bell(q('e3',2)+2.9,96,.03,.5,1.2,fx)
# F
e=q('f1')-.5;pad(e,6,[45,52,57,60],.045,1100);pad(e+5.6,6.6,[41,53,57,60,64],.045,1400);sub(e,11,33,.07);whoosh(q('f1',3)-.6,2,250,1400,.10,.6);bell(q('f1',4)+1.0,81,.06,0,2,fx)
G=[q('f2'),q('f2',2),q('f2',4),q('f2',6)];CH=[[43,50,59,62],[45,52,57,61,64],[47,54,59,62,66],[50,57,62,66,69]]
for g,c,nx in zip(G,CH,G[1:]+[q('f3')-.4]): pad(g-.3,nx-g+1.2,c,.05,1500+200*len(c),.6,1.4);bell(g+.5,c[-1]+12,.06,0,1.8,fx);boom(g+.45,.18,110,45,1.4)
flick(G[0]+.45);[flick(G[1]+.45+i*.06,.08,(i-3)*.2) for i in range(7)];[flick(G[2]+.4+i*.012,.035,np.sin(i)*.7) for i in range(72)];[flick(G[3]+.4+i*.008,.020,np.sin(i*1.7)*.9) for i in range(156)]
c=q('f3',1);pad(q('f3')-.5,3,[33,45,52],.05,600,.8,1.2);riser(c-1.2,1.3,45,64,.05);boom(c+.1,.7,130,31,3.6);sub(c,11,26+12,.10,.3);pad(c,6,[38,50,57,62,66,69],.06,2300,.4,2);pad(c+5.6,6.5,[43,50,59,62,67,71],.055,2300,.8,2.4)
n=r.standard_normal((int(5.6*SR),2));xx=np.linspace(0,1,len(n));add(fx,c+.1,flt(n,[900,5200],'band')*(np.sin(np.pi*xx**.7)**1.2*(.7+.3*np.sin(xx*170)))[:,None],.10,rv=.3)
for i in range(240): flick(c+.2+4.6*(i/240)**.8,.022,np.sin(i*2.1)*.9)
e=q('f4')-.9;pad(e,7,[45,52,57,61,64],.045,1500);pad(e+6.6,4.5,[50,57,62,66,69],.05,2000);sub(e,10,33,.07);bell(q('f4')+1.4,76,.05,-.2,1.6,fx);bell(q('f4',1)+.3,81,.06,0,2.2,fx);bell(q('f4',1)+.45,88,.05,.2,2.4,fx)
g=q('g1')-.8;pad(g,7,[38,45,50,53],.05,700);pad(g+6.6,7,[41,48,53,56],.048,800);sub(g,13,26,.11)
for i in range(3): boom(q('g1',1)+2.7+i*.7,.35,100,38,1.8)
# H
h=q('h1')-.6;pad(h,8.6,[45,52,57,60],.045,1300);pad(h+8.2,7.6,[41,53,57,60,64],.047,1600);pad(h+15.4,6,[43,50,59,62,67],.05,1800);sub(h,21,33,.07)
for i,n in((1,69),(3,74),(5,81)): bell(q('h1',i)+.05,n,.06,(i-3)*.2,1.8,fx)
g=q('h3',3)-.1;bell(g,93,.05,0,1.6,fx);pad(g-.2,T-g-.4,[45,52,57,61,64,69],.062,2500,.3,3.4);sub(g,T-g-.6,33,.10,.3,3);boom(q('h3',3,1)+.8,.35,100,34,3);arp(g+.4,T-2.4,.42,[69,73,76,81,85,88],.020,1.6)
d=T-g-.6;x=tt(d);u=x/d;f=27*(1+1.5*np.clip(u*2.2,0,1)**.8-.35*np.clip((u-.42)*6,0,1));ph=2*np.pi*np.cumsum(f)/SR;v=sum(np.sin(ph*k+k)*a_ for k,a_ in((1,.6),(2,1.),(3,.6),(4,.45),(6,.3),(8,.15)))*(1+.15*np.sin(ph/2));e_=np.clip(x/.4,0,1)*np.exp(-u*3.2);p=np.stack([np.cos((u*1.2+.8)*np.pi/4),np.sin((1.2-u)*np.pi/4)],1);add(fx,g+.25,(flt(v,420)*e_)[:,None]*p,.075,rv=.15)
SIL=[]
# ---- reverb, voice, mix ----
L=int(3.*SR);ir=r.standard_normal((L,2))*np.exp(-np.arange(L)/SR*2.2)[:,None];ir=flt(flt(ir,5200),180,'high');ir[:int(.012*SR)]=0;ir/=np.sqrt((ir**2).sum(0))
wet=np.stack([fftconvolve(send[:,c],ir[:,c])[:N] for c in(0,1)],1)
v,s0=sf.read('audio/vo.wav');v=resample_poly(v,2,1);v=np.pad(v,(0,max(0,N-len(v))))[:N];v=flt(v,75,'high')
e=np.sqrt(sosfiltfilt(butter(2,12/(SR/2),output='sos'),v**2).clip(1e-9));v=v*np.where(e>.07,(e/.07)**(-.4),1);v/=np.abs(v).max();v=v+.18*flt(v,[2500,6500],'band')
a=np.clip(sosfiltfilt(butter(1,2.0/(SR/2),output='sos'),(e>.012).astype(float)),0,1)
bed=((mus*1.15+wet*.62)*(1-.42*a)[:,None]+fx*(1-.45*a)[:,None])*.62
tm=np.arange(N)/SR
for p,q_ in SIL: bed*=(1-np.clip((tm-p+1.2)/1.2,0,1)*np.clip((q_+.8-tm)/.8,0,1))[:,None]
mix=bed+v[:,None]
for tc,x in TONES: i=int(round(tc*SR))-len(x)//2;mix[i:i+len(x)]+=x[:,None]
mix*=np.clip((T-.05-tm)/1.6,0,1)[:,None]*np.clip(tm/.3,0,1)[:,None];mix=np.tanh(mix*1.02)/1.02;mix*=.80/np.abs(mix).max()
rms=lambda q:20*np.log10(np.sqrt((q[q!=0]**2).mean()));print('voice',rms(v[a>.9]),'bed under',rms(bed[a>.9]),'bed alone',rms(bed[a<.1]))
sf.write('audio/mix.wav',mix.astype(np.float32),SR,subtype='FLOAT')
