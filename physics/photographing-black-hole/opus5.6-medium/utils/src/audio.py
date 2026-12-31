import numpy as np,soundfile as sf,json
from scipy.signal import butter,sosfilt,sosfiltfilt,fftconvolve,resample_poly
SR=48000;T=238.45;N=int(T*SR);r=np.random.default_rng(8)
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

# ---- score (D minor, slow; follows the picture) ; true black at 12.3-19 is left almost silent
sub(0,12.4,26,.10,2.5,1.2);pad(.2,8,[38,50,57,62],.030,700,2,2);pad(6.6,6.2,[34,46,53,58,62],.050,1500,1.4,1.);riser(4.6,2.8,38,50,.03);boom(7.4,.30,85,32,3.2);bell(7.5,81,.045,.2,2.4)
whoosh(11.4,1.3,2600,160,.10,.2)
sub(12.2,8,26,.022,1,1);sub(19.4,15,26,.10,2.5,2);pad(19.4,8,[38,50,57,62,65],.044,1500,3,2.4);pad(26.2,8.6,[34,46,53,58,65],.044,1500,1.6,2);whoosh(19.6,4.6,140,1500,.10,.8,-.5,.4)
def gasrum(t,d,g=.05):
    n=r.standard_normal((int(d*SR),2));x=tt(d);n=flt(flt(n,240),45,'high');lfo=1+.5*np.sin(2*np.pi*x/3.7)[:,None];add(fx,t,n*lfo*env(d,1.5,1.5)[:,None],g*4,rv=.2)
gasrum(20.5,13,.045)
# light paths
pad(34,10.4,[38,45,53,57],.036,1000,1.5);pad(43.6,8.8,[41,48,57,60],.038,1200,1.6);pad(51.6,11.4,[36,48,55,60,64],.040,1500,1.4);sub(34,28,26,.06)
for a_,pn in((36.9,.6),(41.4,.5),(45.0,.4)): whoosh(a_,2.6,2600,700,.07,.45,pn,-pn)
whoosh(49.2,2.0,1800,90,.10,.75,.6,0);boom(50.9,.26,75,30,2.)
for i,qq in enumerate(np.arange(36.8,51,.71)): bell(qq,[74,81,77,86,84,79][i%6],.014,np.sin(i*1.9)*.6,1.2)
bell(56.2,74,.05,0,2.6,fx);bell(56.2,81,.03,.2,2.6,fx)
pad(62.2,11.6,[34,46,53,58,62,65],.052,1900,1.2,2);sub(62.2,11.4,34,.09,.8);gasrum(62.4,22,.04);boom(62.4,.25,80,32,3)
pad(73.2,6.4,[43,50,55,58,62],.044,1500,1.2,1.8);pad(79,6.4,[41,48,57,60,65],.046,1700,1.2,1.8);sub(73.2,12,31,.07);whoosh(75.8,2.8,250,1500,.06,.6,-.6,.6);whoosh(79.6,2.4,1500,250,.06,.4,.6,-.6)
for i,qq in enumerate(np.arange(73.8,84.5,.57)): bell(qq,[74,79,82,86,81,77][i%6],.014,np.sin(i*1.7)*.7,1.)
# huge, then tiny
pad(84.4,10.,[38,50,57,62,65],.048,1600,1.4,1.8);sub(84.4,10,26,.13,1.);whoosh(86.4,3,120,900,.09,.7);boom(88.9,.34,70,27,4);whoosh(94.0,2.6,3000,180,.11,.25)
pad(96.4,7.4,[62,69,74,77],.024,1600,1.4,2);
for i,qq in enumerate([97.6,98.5,99.3,100.3,101.4]): bell(qq,[86,89,81,84,77][i],.028,np.sin(i*2)*.5,2.2)
# dish, Earth, field at dusk
pad(102.6,8.2,[34,46,53,58],.040,1000,1.4,1.8);pad(110.2,8.2,[36,48,55,60,64],.046,1800,1.4,1.8);sub(102.6,15,34,.07);riser(111.6,5.0,38,62,.045);boom(116.7,.30,95,36,2.8)
def wind(t,d,g):
    n=r.standard_normal((int(d*SR),2));x=tt(d);add(fx,t,flt(n,[180,900],'band')*(.7+.3*np.sin(2*np.pi*x/2.9))[:,None]*env(d,.9,.9)[:,None],g,rv=.2)
wind(117.6,6,.10);pad(117.6,7,[38,50,57,62],.032,900,1.2,1.8)
pad(123,9.4,[43,50,58,62],.044,1500,1.4);pad(131.6,6.8,[41,48,53,60,65],.044,1700,1.4,1.6);sub(123,15,31,.07)
for i,tp in enumerate((126.45,127.05,127.95,128.6,129.15)): bell(tp,[74,77,81,84,86][i],.055,[.7,-.3,-.1,.2,-.7][i],1.6,fx)
tk=lambda t,f,g,p:add(fx,t,np.sin(2*np.pi*f*tt(.06))*np.exp(-tt(.06)*110),g,p,.5)
for i,z in enumerate(np.arange(132.6,137.4,.25)): tk(z,2093 if i%4 else 2637,.035,.5*(-1)**i)
# stripes
pad(137.4,9.4,[38,50,57,60],.040,1200,1.3);pad(146,9.4,[41,53,57,60,65],.044,1600,1.3);pad(154.6,6.6,[43,50,58,62,67],.052,2300,1.3,1.3);sub(137.4,23,26,.06)
for tp,n in((143.2,50),(148.3,50),(150.6,74)): bell(tp,n,.05,.3,2,fx)
for i,qq in enumerate(np.arange(152.2,160.2,.27)): bell(qq,[62,65,69,72,74,77,81,84][i%8]+(12 if i>16 else 0),.016,np.sin(i*1.3)*.7,.9)
# doubt: gaps, teams
pad(160.4,10,[39,51,54,58],.034,900,1.4,1.6);sub(160.4,15,27,.06);pad(169.6,6.2,[41,53,58,60],.036,1200,1.3,1.4)
for i in range(4): bell(174.0+.02*i,[65,70,74,77][i],.03,[-.7,-.25,.25,.7][i],2,fx)
# our own test
pad(175.2,8.8,[38,50,53,57],.036,1100,1.4,1.4);sub(175.2,22,26,.06);riser(181.9,1.8,50,62,.035);whoosh(183.2,2.2,400,3000,.09,.75);pad(183.6,4.4,[34,46,53,58,62,65],.055,2300,.6,1.4);boom(185.3,.20,90,36,2)
pad(187,10,[43,50,55,58,62],.040,1400,1.4,1.6);whoosh(191.0,2.,400,2400,.06,.75);bell(195.2,74,.05,0,2.4,fx);bell(195.2,81,.03,.2,2.4,fx)
# size, side, again
pad(196.6,13.2,[34,46,53,58,62],.044,1600,1.4,1.8);sub(196.6,13,34,.07);bell(206.6,77,.05,0,2.2,fx);bell(208.0,82,.05,0,2.4,fx)
pad(209,5.8,[36,48,55,60,64],.046,1900,1.,1.4);gasrum(209,5.6,.05);whoosh(210.2,2.6,300,1800,.07,.5,.7,-.7);pad(214.2,7.8,[41,53,57,60,65],.044,1700,1.2,1.6);sub(209,13,29,.07)
for i,qq in enumerate(np.arange(214.6,221.4,.52)): bell(qq,[77,81,84,89,84,81][i%6],.014,np.sin(i*1.4)*.6,1.)
# end
pad(221.6,5.2,[34,46,53,58],.040,1300,1.2,1.2);pad(225.8,5.2,[36,48,55,60,64],.050,1900,1.2,1.2);whoosh(224.6,2.6,200,2400,.08,.8);gasrum(226,12,.05)
pad(230.4,8.,[38,50,57,62,66,69],.062,2300,1.2,3.6);sub(221.6,16.8,26,.10,2,4);boom(231.9,.26,75,30,3.6)
for i,qq in enumerate((232.2,232.9,233.6,234.5)): bell(qq,[74,78,81,86][i],.03,np.sin(i*2)*.5,2.6)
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
mix*=np.clip((T-.05-tm)/1.6,0,1)[:,None]*np.clip(tm/.3,0,1)[:,None];mix=np.tanh(mix*1.02)/1.02
rms=lambda q:20*np.log10(np.sqrt((q[q!=0]**2).mean()));print('voice',rms(v[a>.9]),'bed under',rms(bed[a>.9]),'bed alone',rms(bed[a<.1]))
sf.write('audio/mix.wav',mix.astype(np.float32),SR,subtype='FLOAT')
