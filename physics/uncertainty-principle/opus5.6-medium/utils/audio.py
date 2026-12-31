import numpy as np,soundfile as sf,json
from scipy.signal import butter,sosfilt,sosfiltfilt,fftconvolve,resample_poly
SR=48000;T=260.03;N=int(T*SR);r=np.random.default_rng(8)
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

# ---- score (A minor / D) ; silent under the sound experiment so the tones are heard exactly as analysed
sub(0,27,33,.09);pad(.1,9,[45,52,57,64],.045,900,1.5);pad(8.6,6,[41,53,57,60],.042,1000);pad(14.0,5,[43,50,59,62],.045,1300,1.2);riser(14.6,4.2,45,57,.05)
pad(18.3,10.6,[45,52,57,60,64,69],.055,2200,.5,2.5);sub(18.3,10,33,.10,.4)
for i,qq in enumerate(np.arange(18.6,27.8,.46)): bell(qq,[69,72,76,81,84,81,76,72][i%8],.022,np.sin(i*1.7)*.7,1.1)
whoosh(12.5,6.2,150,3600,.16,.93);boom(18.45,.35,90,33)
pad(28,8,[41,53,57,60],.045,1100);pad(35.4,6.4,[43,50,55,59,62],.045,1300);sub(28,13,29,.07)
for i,qq in enumerate(np.arange(28.6,41,.62)): bell(qq,[69,76,72,77,81,76][i%6],.016,np.sin(i*2.)*.6,1.)
whoosh(31.4,4.4,300,2600,.07,.9);whoosh(36.2,2.2,2400,300,.07,.3)
pad(41,9.4,[45,52,57,60],.036,800);pad(50,9,[38,53,57,62],.036,850);pad(58.6,9.2,[40,52,56,59],.034,900,1.5,1.6);sub(41,26,33,.05)
whoosh(44.6,3.4,900,5200,.09,.92,-.4,0);boom(47.75,.32,150,50,1.4);bell(47.75,88,.06,.1,1.4,fx)
SIL=[(70.2,104.0),(247.0,250.2)]
for tc,sg in((73.65,.5),(84.85,.06),(86.75,.004),(89.35,.0003),(94.35,.0003),(248.65,.0003)):
    d=5*sg;x=np.arange(-int(d*SR)-1,int(d*SR)+2)/SR;v=np.exp(-x**2/4/sg**2)*np.cos(2*np.pi*440*x);TONES.append((tc,v*(.30 if sg>.01 else .5 if sg>.001 else .95)))
pad(104.3,9.2,[45,57,64],.035,900,1.2);pad(113,9.6,[41,53,57,60,64],.045,1400,1.5);pad(122.2,6.6,[43,55,59,62,67],.052,2000,1.5);pad(128,9,[45,52,57,60,64,71],.055,2300,1.5);sub(104.3,33,33,.07)
for i,qq in enumerate(np.arange(113.2,122,.31)): bell(qq,[57,60,64,69,72,76,81,84][i%8]+(12 if i>14 else 0),.018,np.sin(i*1.3)*.7,.9)
whoosh(121.4,3.9,3000,250,.09,.85);boom(125.3,.22,90,40,1.8)
for i,qq in enumerate(np.arange(128.4,136,.38)): bell(qq,[76,81,84,88,84,81][i%6],.017,np.sin(i*1.9)*.7,1.)
boom(139.7,.25,85,36,2.4);pad(136.8,13.6,[38,50,57,62,65,69],.052,1900,2);sub(136.8,13,38,.08);pad(149.8,11,[41,53,57,60,65],.045,1500);pad(160.3,10,[43,50,59,62,67],.045,1600);sub(149.8,20,41-12,.06)
for i,qq in enumerate(np.arange(140,169,.52)): bell(qq,[74,69,77,81,76,72,79,84][i%8],.014,np.sin(i*1.1)*.6,1.)
tk=lambda t,f,g,p:add(fx,t,np.sin(2*np.pi*f*tt(.06))*np.exp(-tt(.06)*110),g,p,.5)
for a_,b_ in((161.0,165),(166.2,168.4)):
    for z in np.sort(r.uniform(a_,b_,int((b_-a_)*16))): tk(z,r.choice([1760,2093,2637,1319]),.025,r.uniform(-.8,.8))
pad(170,10,[45,52,57,60,64],.05,2000,1);sub(170,10,33,.09);whoosh(172.4,5,200,3200,.13,.88)
pad(179.4,14.4,[41,53,57,60,67],.045,1500,1.5);
for z in np.sort(np.r_[r.uniform(186,193.2,70)]): tk(z,r.choice([1760,2093,2637,1319]),.018,r.uniform(.1,.9))
pad(193.6,15.4,[38,50,57,60,65],.04,1200,1.5);sub(193.6,15,38-12+12,.05);bell(199.6,81,.05,0,1.5,fx);bell(206,88,.05,0,2,fx)
pad(208.8,7.2,[40,52,56,59,64],.042,1500,1.,1.);boom(212.2,.7,120,34,3);whoosh(212.1,3.4,3500,300,.17,.12)
pad(215.8,9.4,[45,52,57,60],.045,1100,1.5,.4);riser(218.6,6.3,45,69,.06);boom(225,.55,110,36,3);pad(224.9,4,[45,57,61,64,69],.055,2200,.1,1.8)
pad(227.8,10,[41,53,57,60,64],.042,1200,1.5);pad(237.4,9.6,[43,50,55,59,62],.045,1300,1.5,1.4);sub(227.8,19,29,.06,2,1.4)
for i,qq in enumerate(np.arange(228.4,246,.58)): bell(qq,[76,72,81,77,84,79][i%6],.014,np.sin(i*1.4)*.6,1.1)
pad(250.6,9.4,[45,52,57,61,64,69],.055,2200,1.6,4);sub(250.6,9,33,.09,1.5,3.5)
for i,qq in enumerate(np.arange(253.4,257.6,.46)): bell(qq,[69,73,76,81,85,88][i%6],.022,np.sin(i*1.7)*.6,1.6)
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
