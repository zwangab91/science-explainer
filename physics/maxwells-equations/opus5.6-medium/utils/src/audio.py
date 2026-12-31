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

def clicks(ts,g=.03,pans=None,kind=0):
    """one Geiger-like tick per decay"""
    for k,z in enumerate(ts):
        d=.05;x=tt(d);f=r.choice([1900,2300,2750]);v=np.sin(2*np.pi*f*x)*np.exp(-x*170)+.6*r.standard_normal(len(x))*np.exp(-x*420);add(fx,z,v*np.clip(x/.0004,0,1),g*r.uniform(.6,1.1),0 if pans is None else pans[k],.25)
def chime(t,g=.05,f=1318.5,pan=0):
    x=tt(2.6);v=sum(a*np.sin(2*np.pi*f*h*x)*np.exp(-x*dd) for h,a,dd in((1,1,2.2),(2.76,.45,4.5),(5.4,.2,8)));add(fx,t,v*np.clip(x/.002,0,1),g,pan,.6)

import film_t as FT
def zap(t,g=.12,pan=0,d=.16,br=(1500,9000)):
    x=tt(d);n=flt(r.standard_normal(len(x)),br,'band',1)*np.exp(-x*34);n+=.8*flt(r.standard_normal(len(x)),6000,'high')*np.exp(-x*160);add(fx,t,n*np.clip(x/.0006,0,1)*3,g,pan,.45)
def hum(t,d,f=55,g=.03,pan=0):
    x=tt(d);add(fx,t,(np.sin(TAU*f*x)+.5*np.sin(TAU*2*f*x+1)+.25*np.sin(TAU*3*f*x))*env(d,.5,.6),g,pan,.15)
def ripple(t,d,g=.05,n0=62):
    for k in range(int(d/.16)):bell(t+k*.16,n0+[0,7,12,16,19,24,28,31][k%8],g*np.exp(-k*.07),np.sin(k*1.3)*.7,.9,fx)
TAU=2*np.pi;Q=q
# lab
sub(0,14,26,.09,3);pad(0,8,[38,45,50,53],.045,650,3.);pad(7,8,[38,46,53,57],.045,850,2);pad(Q('a2')-.3,8,[41,48,53,57,60],.045,1000,1.5);pad(Q('a2',3)-.3,8,[43,50,55,58,62],.05,1300,1.5)
for z in np.sort(r.uniform(.3,14,40)):x=tt(.03);add(fx,z,r.standard_normal(len(x))*np.exp(-x*300),r.uniform(.006,.025),.6,.2)
for z,g in((0,.4),(.22,.22),(.36,.14)):zap(FT.tS+z,g,-.2)
boom(FT.tS,.14,120,50,1.2)
x=tt(3.);add(fx,FT.tK,np.sin(TAU*196*x)*np.exp(-x*1.6)*np.clip(x/.02,0,1)+.4*np.sin(TAU*294.5*x)*np.exp(-x*2.2)*np.clip(x/.02,0,1),.07,.1,.6)
bell(Q('a2',4)+.1,74,.05);bell(Q('a3')+.1,81,.05);riser(Q('a3',1)+.4,2.6,50,62,.03)
a=Q('a3',1,1)+.6;boom(a+.1,.5,90,34);pad(a-.1,5.6,[41,53,57,60,65,69],.068,2300,1.);ripple(a+.3,3.6,.022,65)
# fields
Z=Q('b1');pad(Z,7,[50,57,62],.034,900,2);pad(Q('b1',2)-.2,7,[46,53,58,62],.036,1100);sub(Z,24,38,.045);whoosh(Q('b1',1)+.1,1.6,300,1400,.05);bell(Q('b1',2)+.6,86,.04);whoosh(Q('b1',2)+2,1.6,500,2600,.045,.4,0,.6)
pad(Q('b2')-.2,7,[43,55,58,62],.036,1100);bells(Q('b2',1)+.1,Q('b2',1)+1.6,.09,[86,89,93,98,91],.006,.3);whoosh(Q('b2',2)-.2,1.4,400,2200,.05)
pad(Q('b3')-.2,5.5,[41,53,57,60,65],.05,1800,1.)
for i in range(4):bell(Q('b3')+.25+.38*i,[65,69,72,77][i],.045,-.4+.25*i,1.1)
ks=dict(c1=[38,50,57,62,65],c2=[46,53,58,62,65],c3=[43,55,58,62,67],c4=[45,52,57,60,64])
for i,k in enumerate(ks):
    a=Q(k);e=[Q('c2'),Q('c3'),Q('c4'),Q('d1')][i];pad(a-.3,e-a+1.6,ks[k],.045,1500,.8,1.6);sub(a-.2,e-a+.4,ks[k][0]-12 if ks[k][0]>40 else ks[k][0],.06,.4,.6);bell(a,ks[k][-1]+12,.05);bell(a+.12,ks[k][-2]+12,.04);bells(a+1,e-.5,.36,[n+24 for n in ks[k][1:]],.007,.4)
zap(Q('c2',3)+.55,.10);boom(Q('c2',3)+.55,.12,140,60,.8);hum(Q('c4',1),Q('d1')-Q('c4',1),55,.022)
a=Q('d1');pad(a-.2,8,[50,57,62],.036,1000);pad(Q('d1',3)-.2,5.5,[49,55,58,64],.036,900);hum(Q('d1',1)+.3,Q('e1')-Q('d1',1),55,.018);pad(Q('d2')-.1,6,[46,53,58,62],.042,1300);pad(Q('d2',2)-.1,6,[41,53,57,60,65],.05,1800,1.);riser(Q('d2',1),2.6,50,62,.025);bell(Q('d2',2)+.8,77,.05);bell(Q('d2',2)+1.1,81,.05);bell(Q('d2',3)+.2,84,.05)
a=Q('e1');pad(a-.2,7,[43,55,58,62],.04,1200);pad(a+6,6.4,[48,55,60,64,67],.045,1500);bells(a+2.6,Q('e2')-.3,.33,[79,82,86,91,86,82],.008,.5)
# the shake
a=FT.TSH;sub(Q('e2')-.3,3.6,38,.07);boom(a+.1,.62,100,33,3.5);pad(a,6,[38,50,57,62,65],.06,1800,.5);ripple(a+.2,3.6,.03,62);whoosh(a,3.2,250,3000,.10,.3)
a=Q('e3',1);pad(a-.3,7.6,[46,53,58,62,65],.045,1500);bells(a+.6,Q('e3',4)-.2,.24,[74,77,81,86],.010,.5)
a=Q('e3',4);pad(a-.3,7,[41,53,57,60,65,69],.062,2300,.8);sub(a-.2,9,29,.09);whoosh(a-.1,4.5,300,3600,.09,.35);ripple(a,5.5,.026,65);pad(Q('e4',2)-.4,3.4,[43,55,59,62,67],.05,1900,.8)
# numbers
a=Q('f1');pad(a-.2,11,[45,52,57,60],.038,1100);sub(a,14,33,.05);pluck(Q('f1',3)+.05,196,.05);pluck(Q('f1',4)+.05,147,.05);hum(Q('f1',4),2.2,55,.02,.4)
a=Q('f2');pad(a-.2,4,[46,53,58,62],.042,1300,.8);riser(a+1,2.6,50,62,.04);bell(a+.2,74,.05);bell(Q('f2',1)+.1,77,.05);boom(Q('f2',2)+.5,.45,95,33);pad(Q('f2',2)+.3,4.4,[41,53,57,60,65,69],.066,2400,.6);ripple(Q('f2',2)+.6,1.8,.022,77)
pad(Q('f3')-.2,5,[38,50,57,60],.042,1000);pad(Q('f3',2)-.3,6.4,[41,53,57,60,65,69],.062,2300,.8);bell(Q('f3',3)+.1,84,.05);pad(Q('f3',4)-.4,7.4,[46,53,58,62],.040,900,1.2)
for z in np.sort(r.uniform(Q('f3',4),Q('g1')-.3,26)):x=tt(.03);add(fx,z,r.standard_normal(len(x))*np.exp(-x*300),r.uniform(.006,.02),.6,.2)
# Hertz
a=Q('g1');sub(a-.2,19,26,.09,1.5);pad(a-.2,9,[38,45,50,53],.040,700);pad(a+8,8,[38,46,53,57],.040,900);wind(a,19,.006,(100,500),2,2)
for k,z in enumerate(list(FT.SPT)):
    near=z>FT.t2h;zap(z,.16 if not near else .07,-.35);zap(z+.0,.035 if not near else .08,.35,.08,(4000,14000))
    if k==0:boom(z,.3,120,45,1.5)
pad(Q('g2')-.3,5.6,[41,53,57,60,65],.056,2000,.8);whoosh(Q('g2')-.1,3.6,250,2600,.10,.35,-.3,.5);bell(Q('g2',1)+.3,81,.05)
# spectrum: a tone that climbs with the marker
a=Q('h1');pad(a-.2,8,[43,55,59,62],.044,1300);pad(a+6.5,6.5,[46,53,58,62,65],.046,1500);pad(Q('h2')-.2,5,[41,53,57,60,65,69],.058,2300,.8);pad(Q('h2',2)-.3,3.4,[48,55,60,64,67],.05,2000,.8);pad(Q('h2',3)-.3,5.,[50,57,62,65,69],.048,1800,.8);sub(a,23,31,.05)
tt_=np.arange(int((Q('i1')-a)*SR))/SR;xx=np.interp(tt_+a,FT.LT,FT.LX);ff=70*2**((xx-7.6)*.5656);am=np.clip(tt_/1.,0,1)*np.clip((Q('i1')-a-tt_)/.8,0,1);add(fx,a,np.sin(TAU*np.cumsum(ff)/SR)*am+.3*np.sin(TAU*np.cumsum(ff*2)/SR)*am,.018,0,.5);boom(Q('h2')+1.6,.25,95,36)
# star
a=Q('i1');pad(a-.3,5,[50,57,62],.036,900);wind(a,3,.010,(200,1200),1,1);pad(Q('i1',1)-.3,5,[38,50,57,60],.044,1000);sub(Q('i1',1)-.3,4,26,.11,.5,1);whoosh(Q('i1',2)-.3,4.4,250,2600,.10,.5);pad(Q('i1',2)-.3,5,[46,53,58,62,65],.05,1700,1.);pad(Q('i1',3)-.4,4.6,[43,55,58,62,67],.046,1500,1.);bell(Q('i1',3)+1.4,86,.06);wind(Q('i1',3)-.2,3.6,.010,(200,1200),.6,.8)
a=Q('i2');boom(a,.45,90,33);pad(a-.3,7.4,[41,53,57,60,65,69],.070,2400,.9);ripple(a+.1,5.6,.024,65);sub(a,6.4,29,.09)
a=Q('i3');pad(a-.4,7,[46,53,58,62,65],.048,1200,1.2);pad(Q('i3',0,1)-.4,T-Q('i3',0,1)+.3,[41,53,57,60,65],.045,1100,1.2,3);sub(a,T-a,29,.08,1.5,3);bell(Q('i3',0,1)+.5,77,.05,0,2.);bell(Q('i3',0,1)+.9,84,.035,.2,2.)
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
