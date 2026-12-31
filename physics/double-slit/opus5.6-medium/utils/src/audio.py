# Music, effects and voice mix, all calculated. Random numbers: r (seed 8) and r2 (seed 1).
import root
import numpy as np,soundfile as sf,json
from scipy.signal import butter,sosfilt,sosfiltfilt,fftconvolve,resample_poly
SR=48000;T=256.0;N=int(T*SR);r=np.random.default_rng(8)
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
# ---- score and effects, timed from the narration (vo/cues.json) and the dot arrival times in film.py ----
import film as FM
C={k:v[0] for k,v in FM.C.items()};E={k:v[1] for k,v in FM.C.items()}
def tick(t,g,p,f=2400): x=tt(.06);add(fx,t,np.sin(2*np.pi*f*x)*np.exp(-x*110),g,p,.5)
def ticks(ts,xs,g,lo=.05,cap=.02):   # one tick per landing, thinned when they come too fast, pitch follows position
    last=-9
    for q,x in zip(ts,xs):
        if q<0 or q-last<cap: continue
        dn=1/(1+8/max(q-last,.004)/60);last=q;tick(q,g*max(lo/.13,min(1,dn*1.6)),float(np.clip(x,-1,1))*.7,[1760,1976,2349,2637,3136][int(abs(x)*7)%5])
def land(t,p=0,g=.13): bell(t,88,g,p,1.8,fx);tick(t,.22,p,1800)
# hook
sub(.3,29,38,.07);land(1.0,0,.16);pad(1.2,8.5,[50,57,62,69],.045,1200,1.5);land(FM.T_h[1],-.3);land(FM.T_h[2],.4)
ticks(FM.T_h[3:],FM.Bx[3:6235]/3.4,.13);pad(8.4,6,[46,53,60,65],.035,1000);pad(C['h3']+.5,9.6,[48,55,62,64,71],.055,2200,2.5);riser(C['h3']+.8,3.3,50,62,.03)
pad(C['h5']-.4,8,[45,52,57,60],.042,900);ticks(FM.T_wide[5000:],FM.hx[5000:]/14,.10)
# setup, pellets
for i,q in enumerate(np.arange(C['a1'],C['a4']-1,.6)): pluck(q,hz([50,57,62,65,57,62,69,65][i%8]),.045,1.4,np.sin(i)*.5,mus)
pad(C['a1']-.3,9,[50,57,62,65],.03,1000);pad(C['a2']+3,8,[46,53,58,62],.03,1100);sub(C['a1'],16,38,.05)
r2=np.random.default_rng(1);last=-9
for q,ok,x in sorted(zip(np.where(FM.pok,FM.ts,FM.tw),FM.pok,FM.pxw)):
    if q-last<.035 or q>C['a4']-.6: continue
    last=q;x_=tt(.12);f=(190 if ok else 95)*r2.uniform(.85,1.2);add(fx,q,(np.sin(2*np.pi*f*x_)*np.exp(-x_*45)+.25*r2.standard_normal(len(x_))*np.exp(-x_*160)),.16 if ok else .09,x/5,.25)
# water
t0,t1=C['a4']-.6,C['b1']-.2;d=t1-t0;x=tt(d);n=flt(r.standard_normal((len(x),2)),900)*(.55+.45*np.sin(2*np.pi*.8*x))[:,None]*env(d,1.2,1.0)[:,None];add(fx,t0,n,.22,rv=.3)
whoosh(C['a4'],3.2,200,900,.10,.4)
pad(C['a4']-.6,7.4,[53,57,60,64,69],.05,1900);pad(C['a5']-.4,7.6,[50,57,62,65,69],.05,2200);pad(C['a6']-.4,7.6,[46,53,58,62,65,69],.055,2400);sub(C['a4'],20,41,.06)
for i,q in enumerate(np.arange(C['a4'],C['b1']-.8,.4)): bell(q,[69,72,77,76,72,69,65,72][i%8],.016,np.sin(i*.9)*.7,1.3)
# alone
pad(C['b1']-.2,7,[50,57,62],.035,900);land(C['b1']+3.05,0,.12);land(C['b1']+4.9,.2,.12)
x=tt(8.4);buzz=flt(r.standard_normal((len(x),2)),[900,3200],'band')*(np.interp(x,[0,1,5.2,7.4,8.4],[0,1,1,.02,0]))[:,None];add(fx,C['b2']-.2,buzz,.055)
pad(C['b2']-.2,9.6,[45,52,57,60],.035,1000);pad(C['b3']-.4,12.6,[41,53,57,60,64,72],.055,1900,2.5,3);sub(C['b3']-.3,12,41,.08)
for k in range(11): bell(C['b3']+.5+k,86,.035,0,.9,fx)
whoosh(C['b3']+5.6,3.6,300,1600,.05,.8,.3,-.5)
pad(C['b4']-.35,4.4,[48,55,60,64,71],.05,2200,1);ticks(C['b4']+3*np.linspace(0,1,120),FM.Bx[2000:2120]/3.4,.09)
# trap
sub(C['c1']-.3,28,33,.09);pad(C['c1']-.3,7.2,[45,52,57],.038,900);
for q in(C['c1']+4.4,C['c3']+.2): whoosh(q,1.1,180,500,.14,.8);boom(q+1.02,.16,85,45,.8)
def trapticks(ts,xs):
    s=FM.inS(xs);ticks(ts[~s],xs[~s]/14,.045,cap=.05)
    for q in ts[s]: bell(q,81,.040,.2,.7,fx);tick(q,.07,.2,1320)
trapticks(FM.tu,FM.ux);trapticks(FM.tb,FM.bx)
for i,q in enumerate(np.arange(C['c2']-.4,C['c3']-.4,.4)): pluck(q,hz(45),.09,.7,0,mus)
pad(C['c2']-.4,5,[45,52,57,59],.03,900);pad(C['c4']-.5,4.4,[45,51,57,60],.035,900);pad(C['c5']-.3,6.4,[43,50,58,62],.042,1100);pad(C['c6']-.3,6,[41,48,56,60,63],.045,1200,2,2.6)
# the wave
sub(C['d1']-.2,31,38,.09);pad(C['d1'],7.6,[50,57,62,66],.04,1200,3);whoosh(C['d1']+3.2,5.6,120,1500,.14,.55);pad(C['d1']+5.6,5.6,[43,50,59,62,66],.06,2500,1.2)
pad(C['d2']-.4,5.4,[47,54,59,62,69],.055,2400);pad(C['d3']-.4,8.4,[50,57,62,66,69,74],.06,2600);pad(C['d4']-.4,9.8,[43,50,55,59,66],.055,2200)
x=tt(26);hum=(np.sin(2*np.pi*110*x)+.6*np.sin(2*np.pi*164.8*x))*(.6+.4*np.sin(2*np.pi*.9*x))*np.interp(x,[0,3,24.5,26],[0,1,1,0]);add(fx,C['d1']+4,hum,.035,rv=.4)
for i,q in enumerate(np.arange(C['d1']+6,C['d5']+1.2,.375)): bell(q,[74,78,81,86,85,81,78,81,74,79,83,86,83,81,79,76][i%16],.020,np.sin(i*1.3)*.7,1.3)
land(FM.d5hit,.25,.20);boom(FM.d5hit,.22,110,45,1.4)
for q,x_ in zip(FM.T_e[1:7],FM.ex[1:7]): land(q,x_/9,.09)
ticks(FM.T_e[7:],FM.ex[7:]/14,.11);pad(C['d6']-.3,6.8,[48,55,60,64,67],.05,2000)
# which way
sub(C['e1']-.3,48,33,.07);pad(C['e1']-.3,5,[45,52,57],.036,800);x=tt(8.6);add(fx,C['e1']+1.6,(np.sin(2*np.pi*220*x)+.5*np.sin(2*np.pi*331*x))*env(8.6,.6,1.5),.022)
bell(C['e1']+1.7,76,.08,-.4,1.2,fx);bell(C['e1']+1.95,81,.08,.4,1.2,fx)
m=(C['e2']-.25+C['e3']-.3)/2
for q,k,p in((C['e2']-.25+.85,69,.45),(m+.85,64,-.45)): bell(q,k,.20,p,2,fx);bell(q,k+12,.08,p,2,fx);boom(q,.16,120,60,.9);whoosh(q,1.8,1500,300,.06,.1,p,p)
pad(C['e2']-.2,6.6,[45,52,58,61],.036,1000);ticks(FM.T_m,FM.mx/14,.09);pad(C['e3']-.3,6.9,[43,50,55,58],.045,1000)
pad(C['e5']-.4,7,[41,48,53,56,60],.045,1300);pad(C['e5']+5.8,7.6,[43,50,58,62,65],.045,1500);pad(C['e6']-.4,8.2,[45,52,57,60,64],.045,1500);bell(C['e6']+1.3,88,.12,.2,2.6,fx);bell(C['e6']+1.34,81,.07,.2,2.6,fx)
for a in(C['e6']+4.9,C['e7']-.1,C['e7']+2.1): bell(a,76,.05,0,1,fx);ticks(a+1.5*(np.arange(1500)/1500)**(1/1.6),FM.PN[0][0]/14,.05)
pad(C['e7']-.3,5,[46,53,58,62,69],.05,2000,1)
# big things, open question
sub(C['f1']-.4,11.6,36,.10);pad(C['f1']-.4,12,[48,55,60,64,67],.05,1700,2.5,2.5);whoosh(C['f1']-.2,3,90,300,.12,.5)
sub(C['f2']-.3,6,38,.08);pad(C['f2']-.4,7,[46,53,60,65,72],.055,2300,1.5,2)
pad(C['g1']-.4,8.8,[50,57,62,66],.05,1900);land(C['g1']+3.0,.2,.13)
pad(C['g2']-.4,7,[43,50,59,62,66,69],.055,2300);ticks(C['g2']-.35+1.7*(np.arange(1500)/1500)**(1/1.6),FM.PN[2][0]/14,.05);ticks(C['g2']+2.6+1.7*(np.arange(1500)/1500)**(1/1.6),FM.PN[0][0]/14,.05)
for i,q in enumerate(np.arange(C['g1'],C['g4']+.0,.5)): bell(q,[74,78,81,86,85,81,78,81][i%8],.018,np.sin(i*1.3)*.6,1.5)
pad(C['g3']-.4,3.6,[45,52,57,61,64],.05,2000,1);h=C['g4']+.1;land(h,0,.2);boom(h,.3,100,36,2.5);ticks(h+.5+3.2*(np.arange(2600)/2600)**.5,FM.ex[:2600]/14,.09)
pad(h,8,[38,50,57,62,66,69,76],.075,2300,.3,5);sub(h,7.4,38,.11,.3,4)
# ---- reverb, voice, mix ----
L=int(3.4*SR);ir=r.standard_normal((L,2))*np.exp(-np.arange(L)/SR*2.1)[:,None];ir=flt(flt(ir,5200),180,'high');ir[:int(.012*SR)]=0;ir/=np.sqrt((ir**2).sum(0))
wet=np.stack([fftconvolve(send[:,c],ir[:,c])[:N] for c in(0,1)],1)
v,s0=sf.read('vo/all.wav');v=resample_poly(v,2,1);v=np.pad(v,(0,max(0,N-len(v))))[:N]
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
