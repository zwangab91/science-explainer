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


import film_times as FT
def tock(t,g=.05,f=420,pan=0):
    x=tt(.25);add(fx,t,np.sin(2*np.pi*f*x)*np.exp(-x*32)*np.clip(x/.001,0,1)+.25*np.sin(2*np.pi*f*2.7*x)*np.exp(-x*60),g,pan,.35)
def swing(ts,sp,g,pan):
    """air noise that follows the real tip speed (m/s) of a pendulum"""
    n=len(ts);L=int((ts[-1]-ts[0])*SR);e=np.interp(np.arange(L)/SR,ts-ts[0],sp);z=r.standard_normal(L);lo=flt(z,[180,520],'band');hi=flt(z,[500,1700],'band');u=np.clip(e/4.5,0,1.3);v=(lo*(1-u*.6)+hi*u)*u**2*np.clip(np.arange(L)/SR/.3,0,1)*np.clip((L-np.arange(L))/SR/.8,0,1);add(fx,ts[0],v,g,pan,.3)
# opening
pad(0,8,[38,50,57,62],.036,700,3);sub(0,12,26,.09,3);pad(6.5,6,[41,53,57,60],.036,900,2)
tock(FT.REL,.12,300);swing(*FT.opA,.16,-.3);swing(*FT.opB,.16,.3)
pad(FT.REL,4.6,[45,52,57,62],.036,1300,.8,1.);riser(FT.REL+1.6,2.35,50,62,.03)
a=FT.REL+3.97;boom(a,.5,90,32);pad(a,8,[41,53,57,60,65,69],.06,2200,.6,3);bells(a+.3,a+6,.42,[77,81,84,88,84,81],.02,1.3);sub(a,8,29,.08)
# calendar, eclipse
a=q('b1',1);pad(a-1.3,7.5,[43,55,58,62],.034,1000)
for d in range(11):bell(a-.6+.022*7*d+.05*d,[72,74,77,79,81,84][d%6],.012,-.6+.1*d,.5,fx)
a=q('b2');pad(a,7.5,[46,53,58,62,65],.04,1200);pad(a+7,7.5,[41,53,57,60,64],.045,1500);sub(a,17,34,.07);boom(q('b2',1)+7.5,.25,70,30);pad(q('b3')-.2,6,[45,52,57,60],.036,1100)
# same twice
a=FT.same[0][0];tock(a,.1,300);swing(*FT.same,.11,-.4);swing(*FT.same,.11,.4);pad(q('c1')-.2,6,[50,57,62],.032,900);pad(a+2.5,8,[46,53,58,62],.036,1200)
# the gap
a=q('c3');pad(q('c2')-.2,7.5,[38,50,57],.034,800);riser(a-.2,7.7,38,62,.04);pad(a,8.5,[41,48,53,57],.036,1000);boom(q('c3',3)-.1,.4,85,32);pad(q('c3',3)-.1,4.6,[45,52,57,60,64],.045,1700,.5,1.5)
pad(q('c4')-.2,7.5,[43,50,55,59],.034,1000)
for z in FT.beats:tock(z,.035,520)
# measure better
sub(q('d1'),30,26,.06)
for k,(z,p,n) in enumerate(FT.panes):
    tock(z,.09,300,-.6+.4*k)
    for m in np.arange(1,int(p)+1):tock(z+m,.022,900,-.6+.4*k)
    boom(z+p,.28,80+8*k,34);bell(z+p,[65,69,72,77][k],.05,-.6+.4*k,1.4)
pad(q('d1')-.2,7,[41,53,57],.032,900);pad(q('d2')-.2,7,[43,55,58],.034,1000);pad(q('d3')-.2,6,[45,57,60],.036,1100);pad(q('d4')-.2,8,[46,58,62,65],.038,1300);pad(q('d5')-.2,8.5,[41,53,57,60,64],.046,1700)
# Lorenz: warm, typewriter-like machine ticks, pen
a=q('e1');pad(a-.3,8,[50,57,62,65],.034,1100);pad(a+7,8,[46,53,58,62],.034,1100);sub(a,24,38,.04)
for z in np.arange(a+.3,a+8.6,.115):
    x=tt(.03);add(fx,z+r.uniform(0,.02),flt(r.standard_normal(len(x)),2600)*np.exp(-x*190),r.uniform(.015,.035),-.4,.2)
for z in np.arange(5)*.2+q('e1',3)+.1:x=tt(.05);add(fx,z,flt(r.standard_normal(len(x)),1800)*np.exp(-x*120),.12,.1,.25)
pad(q('e2')-.2,7,[43,55,58,62],.034,1000);pad(q('e2',2)-.3,5.5,[41,53,56,60],.045,1400)
# twin Earths
a=q('f1');pad(a-.3,9,[38,50,57,62,66],.046,1500);pad(q('f2')-.4,8,[43,55,59,62,67],.044,1600);pad(q('f2',2)+3,8,[40,52,55,59,64],.044,1500);sub(a,q('g1')-a,26,.09);bells(a+1.5,q('f3'),.5,[74,78,81,86,81,78],.011,1.1)
pad(q('f3')-.3,7,[45,52,57,61],.038,1300);pad(q('f4')-.3,7,[43,55,58,62],.044,1500);pad(q('f5')-.3,7,[41,53,56,60,65],.054,2000);boom(q('f5')-.1,.4,80,30)
wind(q('f3'),q('g1')-q('f3'),.02,(200,1200),3,1.)
# butterfly
a=q('g1');pad(a-.2,7,[50,57,62,66],.036,1500);pad(a+6,8,[46,53,58,62,65],.04,1500);bells(a+.3,q('g2')-.4,.4,[86,81,78,74,78,81],.010,.8)
for z in np.arange(a+.2,q('g2')-.3,.4):whoosh(z,.34,300,900,.018,.5,r.uniform(-.3,.3),r.uniform(-.3,.3))
# wall
a=q('g2');pad(a-.2,8,[45,52,57,60],.036,1100);boom(q('g2',3)+.8,.35,80,32);pad(a+7,8,[43,50,55,58],.036,1100);whoosh(q('g2',5)-.1,1.7,300,1400,.05);pad(q('g2',5)-.3,5,[38,50,53,57],.042,1100)
# fifty
a=q('h1');pad(a-.2,7,[50,57,62,65],.034,1200);pad(a+6,7,[46,53,58,62,65],.04,1500)
for i in range(50):bell(q('h1',1)-.2+.045*i,[72,74,77,79,81,84][int(r.integers(6))],.010,-.8+.17*(i%10),.35,fx)
n=r.standard_normal((int(5.6*SR),2));add(fx,q('h1',2)-.2,flt(n,[2500,8000],'band',1)*env(5.6,1.2,1.2)[:,None],.018,rv=.2)
# crowd
a=FT.crowd;pad(q('h2')-.2,7,[43,55,58],.034,1000);tock(a,.1,300);pad(a-.3,7,[41,53,57,60],.038,1300);riser(a+.5,4.5,48,60,.025);wind(a,q('i1')-a-.2,.022,(300,1600),4,1.5);pad(q('h3',1)-.3,8,[46,53,58,62,65,69],.054,2000,1.);bells(q('h3',1),q('i1')-.6,.36,[81,84,86,89,86,84],.012,1.)
# planets
a=q('i1');pad(a-.2,6,[38,50,57,62],.036,1100);pad(a+4.6,6,[41,53,57,60,64],.040,1300);sub(a,10,26,.08);bells(a+.3,q('j1')-.4,.55,[74,79,81,86],.012,1.4)
# close
a=q('j1');pad(a-.3,8,[46,53,58,62],.036,1000);pad(q('j1',2)-.2,6.5,[43,55,58,62,65],.044,1400);sub(a,T-a,29,.07,2,3);tock(FT.r2,.12,300);swing(*FT.enA,.16,-.3);swing(*FT.enB,.16,.3)
z=FT.r2+3.97;boom(z,.5,90,32);pad(z-.05,T-z,[41,53,57,60,65,69],.06,2000,.6,3.);bells(z+.3,T-1.5,.42,[77,81,84,88,84,81],.018,1.3)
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
