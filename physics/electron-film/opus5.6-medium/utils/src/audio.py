import numpy as np,soundfile as sf,json
from scipy.signal import butter,sosfilt,sosfiltfilt,fftconvolve,resample_poly
SR=48000;T=226.0;N=int(T*SR);r=np.random.default_rng(8)
mus=np.zeros((N,2),np.float32);fx=np.zeros((N,2),np.float32);send=np.zeros((N,2),np.float32)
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
# ---- score (D dorian / lydian colours) ----
sub(.3,19,38,.09);pad(.2,7.5,[50,57,62],.035,700);pad(6.6,7,[46,53,62,65],.04,1000);pad(12.6,7.4,[48,55,64,67],.045,1500)
for i,q in enumerate(np.arange(7.2,19.2,.36)): bell(q,[74,77,81,84,86,81][i%6]+(0 if q<13 else 2),.012+.02*(q-7)/12,np.sin(i*1.7)*.7,.9)
pad(19.65,5.2,[38,50,57,62,66],.055,1800,.05,3.5)
sub(24,8.5,26+12,.05);x=tt(9);add(fx,24.2,flt(r.standard_normal((len(x),2)),220)*env(9,2,2)[:,None],.10)
pad(32.4,5.4,[55,59,62,66],.032,1100);pad(37.2,6,[52,59,62,67],.036,1400)
for i,q in enumerate(np.arange(32.9,41.5,.72)): bell(q,[79,83,86,90,86,83][i%6],.022,np.sin(i*2)*.6,1.3)
sub(42.2,6,33,.10,1.,1);x=tt(6);add(fx,42.2,flt(r.standard_normal((len(x),2)),420)*(env(6,1.5,.8)*(.55+.45*np.sin(2*np.pi*x*.3)))[:,None],.22)
pad(49.6,9.4,[50,57,60,65],.034,900)
sub(59.4,9,31,.12,2,.3);pad(59.6,8.8,[43,50,58],.04,800,3,.4);riser(62.5,5.75,43,62,.055)
pad(68.7,5.2,[50,57,62],.03,900,.6,1);pad(73.6,7.7,[46,53,60,65],.045,1500,1.5)
pad(81.2,6.6,[53,60,64,69,74],.045,2200,1.2,1.5);pad(87.5,6.2,[50,57,62,66,69],.05,2000,1.5);pad(93.2,6.2,[47,54,59,62,69],.05,1700,1.5)
for i in range(46): q=81.4+i*.13; bell(q,[69,72,76,81,84,88][r.integers(6)],.012,r.uniform(-1,1),.8)
for i,q in enumerate(np.arange(88,98.4,.5)): bell(q,[74,78,81,86,85,81,78,81][i%8],.024,np.sin(i*1.3)*.6,1.2)
sub(87.5,11.5,38,.07)
for q,k in((99.05,1),(100.55,2),(101.9,3),(103.1,4)): pluck(q,146.83*k,.20)
for i,q in enumerate(np.arange(104.8,126,.5)): bell(q,[62,69,74,69,65,69,74,77][i%8]+(0 if (i//16)%2==0 else -2),.017,np.sin(i)*.5,.8)
pad(104.5,10.4,[50,57,65],.03,900);pad(114.7,9.8,[55,59,62,66,71],.05,2300,.4,2);sub(114.7,9.6,43,.07,.3);pad(124.5,9.6,[50,57,62,66,74],.055,2400,.4,2.4);sub(124.5,9.5,38,.08,.3)
sub(134.2,19,33,.09);pad(134.2,7.2,[45,52,57,60],.042,1000);pad(140.9,6.4,[53,57,60,64,69],.055,2300,.25,2);pad(146.8,6.35,[50,57,62,65,69],.058,2700,1,.12)
for i,q in enumerate(np.arange(135,153,.25)): bell(q,[57,64,69,72,76,72,69,64][i%8]+(0 if q<141 else 12 if i%3==0 else 5 if 146.8<q else 0),.012+.012*(q>141),np.sin(i*.9)*.7,.6)
pad(155.8,10,[53,60,64,69],.045,1700,2);pad(165,8.6,[50,57,60,65],.045,1300,1.2)
sub(155.8,17.6,41-3,.07)
sub(173.6,21,34,.08);pad(173.7,7.2,[46,53,58,62],.042,1100);pad(180.4,6.4,[43,50,58,62],.045,1200);riser(189.2,3.5,50,63,.045)
pad(186.2,7,[43,50,55,58,61],.045,1700,1.5,1.);pad(193,7.7,[45,52,57,61,64],.05,2400,1.5,.35)
pad(200.05,7.7,[38,50,57,62,66],.055,1600,.03,3);sub(200.05,7.5,38,.10,.02,3)
pad(208.2,3.4,[47,54,59,62,69],.045,1700,.4,1);pad(211.1,4,[43,50,55,59,66],.045,1700,.4,1.4);pad(214.6,11.2,[38,50,57,62,66,69,76],.06,2100,1.2,5);sub(214.6,11,38,.09,1,4)
for i,q in enumerate(np.arange(214.9,223.5,.5)): bell(q,[74,78,81,86,85,81,78,81][i%8],.022,np.sin(i*1.3)*.6,1.6)
# ---- effects ----
x=tt(.25);add(fx,2.05,flt(r.standard_normal(len(x)),900)*np.exp(-x*30)*np.clip(x/.004,0,1),.35,rv=.2);boom(2.05,.10,120,60,.5)
whoosh(6.9,12.7,140,5200,.17,.93);whoosh(18.6,1.3,900,6000,.12,.75);boom(19.65,.5)
whoosh(35.5,3.8,1500,160,.10,.5);whoosh(37.6,4.6,90,140,.30,.45,-.6,.6)
boom(48.25,.95,140,30,3.5);whoosh(50.4,2.2,300,3800,.14,.97);boom(52.6,.62,120,34)
whoosh(62.2,6.1,120,3000,.24,.97);x=tt(6);add(fx,62.3,np.sin(2*np.pi*42*x+3*np.sin(2*np.pi*.5*x))*(x/6)**2*np.clip((6-x)/.06,0,1),.22)
whoosh(69,1.3,400,2200,.07,.95,-.7,0);whoosh(76.5,4.4,2200,180,.12,.35)
for t0,d,n,g,p in((104.9,3.2,50,.10,1),(108.1,2.6,54,.10,1),(110.8,3.9,81,.05,.4)):
    x=tt(d);e=np.sin(np.pi*np.clip(x/d,0,1))**2 if n<70 else (x/d)**2*np.clip((d-x)/.05,0,1);v=(np.sin(2*np.pi*hz(n)*x+.8*np.sin(2*np.pi*5*x))+.4*np.sin(4*np.pi*hz(n)*x))*e;pp=np.linspace(-.9,p if n<70 else 0,len(x));add(fx,t0,np.stack([v*(1-pp)/2,v*(1+pp)/2],1),g,rv=.4)
bell(114.75,81,.16,0,2.4,fx);bell(114.75,69,.10,0,2.4,fx);boom(114.75,.28,110,45,1.5)
x=tt(5);add(fx,114.9,np.sin(2*np.pi*hz(57)*x)*(.5+.5*np.sin(2*np.pi*.83*x*1.9))*env(5,.4,2),.045,rv=.5)
bell(124.9,81,.15,.4,2.6,fx);bell(124.95,93,.05,.7,2.,fx);whoosh(124.8,1.5,2500,7000,.06,.2,0,.9)
x=tt(2.95);v=np.sign(np.sin(2*np.pi*60*x))*.4+np.sin(2*np.pi*120*x);on=np.where((x>.16)&(x<.26)|(x>.38)&(x<.44),.1,1);add(fx,126.6,flt(v*on,1400)*np.clip((2.95-x)/.2,0,1),.035)
for q in(126.6,126.86,127.04): x=tt(.05);add(fx,q,r.standard_normal(len(x))*np.exp(-x*140),.10,rv=.3)
x=tt(5);add(fx,129.6,flt(r.standard_normal((len(x),2)),160)*env(5,.5,.8)[:,None],.38)
x=tt(19.05);surf=flt(r.standard_normal((len(x),2)),700)*(np.interp(x,[0,3,6.5,10,19,19.05],[0,.4,1,.8,.8,0])*(.7+.3*np.sin(2*np.pi*.42*x)))[:,None];add(fx,134.1,surf,.16)
whoosh(140.4,2.6,250,1600,.16,.3);boom(140.95,.25,80,36,2.)
def tick(t,g,p,f=2400): x=tt(.06);add(fx,t,np.sin(2*np.pi*f*x)*np.exp(-x*110),g,p,.5)
bell(153.15,88,.13,-.3,2.2,fx);tick(153.15,.3,-.3,1800)
tk=[];q=155.5
while q<166: tk.append(q);u=(q-155.4)/10;q+=r.exponential(1/(2.5+75*u**2))
for q in tk: u=(q-155.4)/10;tick(q,.13*(1-.72*u)*r.uniform(.5,1),r.uniform(-.8,.8),r.choice([1760,2093,2349,2637,3136]))
bell(168.6,58,.08,-.3,2.,fx);bell(168.75,61,.07,.3,2.,fx)
for i in range(260): tick(168.8+r.beta(2,2)*2.6,.02,r.uniform(-.9,.9),r.choice([1500,1760,1980]))
x=tt(4.8);add(fx,189.3,np.sin(2*np.pi*np.cumsum(55*(1+.35*np.clip(x/3.3,0,1)**2))/SR+1.5*np.sin(2*np.pi*27*x))*np.clip(x/3.3,0,1)**1.5*np.clip((4.8-x)/.7,0,1),.10)
whoosh(194.2,1.5,1800,300,.10,.2);whoosh(195.4,4.6,4500,140,.24,.96);boom(200.0,.95,105,34,3.2)
boom(207.45,.55,130,32,2.);bell(186.6,81,.07,-.4,2,fx);bell(211.3,57,.05,0,2,fx);whoosh(218.8,3.2,600,3500,.05,.4)
# ---- reverb, voice, mix ----
L=int(3.4*SR);ir=r.standard_normal((L,2))*np.exp(-np.arange(L)/SR*2.1)[:,None];ir=flt(flt(ir,5200),180,'high');ir[:int(.012*SR)]=0;ir/=np.sqrt((ir**2).sum(0))
wet=np.stack([fftconvolve(send[:,c],ir[:,c])[:N] for c in(0,1)],1)
v,s0=sf.read('vo/af_heart.wav');v=resample_poly(v,2,1);v=np.pad(v,(0,max(0,N-len(v))))[:N]
v=flt(v,75,'high');e=np.sqrt(sosfiltfilt(butter(2,12/(SR/2),output='sos'),v**2).clip(1e-9));thr=.07;gain=np.where(e>thr,(e/thr)**(-.4),1);v=v*gain;v/=np.abs(v).max();
pres=flt(v,[2500,6500],'band');v=v+.18*pres
sd=fftconvolve(v,ir[:int(1.2*SR),0]*np.exp(-np.arange(int(1.2*SR))/SR*3))[:N]
a=np.clip(sosfiltfilt(butter(1,2.0/(SR/2),output='sos'),(e>.012).astype(float)),0,1);duck=(1-.50*a)[:,None]
f_=np.clip((T-np.arange(N)/SR)/1.2,0,1)[:,None]
bed=((mus*1.15+wet*.62)*(1-.42*a)[:,None]+fx*(1-.45*a)[:,None])*.62
def rms(q): return 20*np.log10(np.sqrt((q[q!=0]**2).mean()))
print('voice',rms(v[a>.9]),'bed under voice',rms(bed[a>.9]),'bed alone',rms(bed[a<.1]))
mix=(bed*1.0+(v*1.0+sd*.035)[:,None])*f_
mix=np.tanh(mix*1.02)/1.02
sf.write('cache/mix.wav',mix.astype(np.float32),SR,subtype='FLOAT');sf.write('cache/bed.wav',bed.astype(np.float32),SR,subtype='FLOAT')
