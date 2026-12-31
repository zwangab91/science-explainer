import numpy as np,soundfile as sf,json
from scipy.signal import butter,sosfilt,sosfiltfilt,fftconvolve,resample_poly
SR=48000;C_=json.load(open('cues.json'));T=C_['dur'];OFF=0;SH=0
Q={(c['id'],c['i']):(c['t0'],c['t1']) for c in C_['cues']};E=lambda i,k=0:Q[(i,k)][0];E1=lambda i,k=0:Q[(i,k)][1]
N=int(T*SR);r=np.random.default_rng(8)
TONES=[];mus=np.zeros((N,2),np.float32);fx=np.zeros((N,2),np.float32);send=np.zeros((N,2),np.float32)
def flt(x,f,k='low',o=2): return sosfilt(butter(o,np.asarray(f)/(SR/2),k,output='sos'),x,axis=0)
def add(b,t,x,g=1.,pan=0.,rv=0.):
    if t<0: t=0.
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


def noise(t,d,f,g,a=1.,rl=1.,lfo=0.,pan=0.):
    n=r.standard_normal((int(d*SR),2));x=tt(d);v=flt(n,f,'band' if isinstance(f,list) else 'low')*env(d,a,rl)[:,None]
    if lfo: v=v*(.65+.35*np.sin(2*np.pi*lfo*x))[:,None]
    add(fx,t,v,g,pan,.2)
def arp(t0,t1,st,notes,g=.02,dec=1.3):
    for i,z in enumerate(np.arange(t0,t1,st)): bell(z,notes[i%len(notes)],g,np.sin(i*1.7)*.65,dec)
def pads(seq,g=.045,br=1400):
    for (t,ch),(t2,_) in zip(seq,seq[1:]): pad(t-.3,t2-t+2.2,ch,g,br,1.6,2.2);sub(t-.2,t2-t+1.2,ch[0]-(12 if ch[0]>42 else 0),.055,.8,1.2)
Am,F,C,G,Em,Dm=[45,52,57,60,64],[41,53,57,60,65],[48,55,60,64,67],[43,50,59,62,67],[40,52,55,59,64],[38,50,57,62,65]
# opening: night sky, zoom, title
pad(0,9.5,[45,57,64,71],.045,1500,.8,2.);sub(0,9,33,.08,.5,2);arp(.6,8,.7,[76,81,83,88,83,81],.016);whoosh(1.9,5.6,300,3000,.16,.72);bell(E('a1',2)+1.2,93,.05,.5,2.,fx)
pad(8.5,5,F,.045,1300);pad(12.7,6.5,Dm,.045,1000);sub(12.7,6,26,.09);riser(16.5,4.1,45,57,.05)
TI=E1('a3',2)+.45;boom(TI,.5,80,28,4);pad(TI,4.6,[45,52,57,60,64,71],.066,2300,.5,2.);arp(TI+.3,TI+3.2,.42,[76,79,83,88,91,88],.02)
# the living Sun: warm
pads([(E('b1'),C),(E('b1',1)+2,F),(E('b2'),C),(E('b3'),Am),(E('b3',1),F),(E('b4'),Dm)],.045,1600);arp(E('b2'),E('b4'),.31,[72,76,79,84,79,76,74,79],.012,.7);noise(E('b1'),E('b4')-E('b1')+1,[60,300],.12,1.5,1.5,.3)
whoosh(E('b4',1)-.6,3.6,900,160,.16,.3);boom(E('b4',1)-.1,.3,70,28,3);pads([(E('b4'),Dm),(E('b4',2),Em),(E('b5'),Am),(E('c1'),Am)],.045,1100);riser(E('b4',2)-.5,E('b5')+.7-E('b4',2),57,45,.05);boom(E('b5')+.75,.42,85,34,3);bell(E('b5')+.75,81,.05,0,2.)
# inside: electrons
whoosh(E('c1')-.3,1.7,200,4000,.24,.8);noise(E('c1')+.8,E('c2')-E('c1'),[1500,6000],.018,.8,1.,6.)
pads([(E('c1')+.8,Am),(E('c1',2)+1,F),(E('c1',3),Dm),(E('c2'),Am),(E('c2',2),C),(E('c3'),Em),(E('c3',2),F),(E('c4'),Am),(E('c4',1),Dm),(E('c5'),F),(E('c5',2),C),(E('d1'),Am)],.040,1300)
ta=E1('c2',0)+.1;st=(E1('c2',3)-ta-.2)/8
for i in range(8):
    for s in (0,1): pluck(ta+st*(i+.45*s)+.2,hz([57,60,64,67,69,72,76,79][i]),.075,1.1,-.6+i*.17)
riser(E('c3')+.3,4.,45,64,.07);whoosh(E('c3')+.2,4.2,250,1500,.09,.9);boom(E('c3')+4.3,.25,80,40,2)
arp(E('c4'),E('c5'),.155,[81,88,84,91,86,93],.008,.35);boom(E('c5',2)+.2,.4,80,33,3.5);arp(E('c5',2)+.3,E('d1'),.4,[76,79,84,88],.02)
# mass
pads([(E('d1'),Am),(E('d1',2),F),(E('d2'),Dm),(E('d2',1),Am),(E('d2',3),C),(E('d3'),Am),(E('d3')+3,F),(E('d4'),Dm),(E('d4',1),Em),(E('d5'),Em),(E('d5',1)-.3,F),(E('d5',1)+3.8,C),(E('d5',2),G),(E('e1'),Am)],.043,1300)
noise(E('d1',1),E('d2')-E('d1',1),[400,2600],.03,.6,.8,1.3);riser(E('d1',1),3.2,45,52,.05)
for t0 in (E('d2',1)+.3,E('d4')+.4): whoosh(t0,2.4,1400,200,.13,.8);boom(t0+2.3,.35,75,32,2.5)
bell(E('d2',3),84,.05,0,2.);bell(E('d2',3)+.15,88,.04,.3,2.);riser(E('d3')+.6,E1('d3',0)-.3-E('d3'),45,69,.075);boom(E('d3',1),.4,90,36,3);arp(E('d3'),E('d4'),.12,[81,88,84,91,86,93],.008,.3)
noise(E('d5'),3,[400,2600],.03,.5,.6,1.3);boom(E('d5')+1.9,.35,70,30,2)
sh=E('d5',1)-.35;noise(sh,E('e1')-sh,[120,900],.075,1.2,1.,.17);noise(sh,E('e1')-sh,[30,90],.12,1.2,1.,.0)
x=tt(3.2);add(fx,sh+.5,sum(np.sin(2*np.pi*f*x*(1+.001*k))/(k+1) for k,f in enumerate((98,147,196,294)))*env(3.2,.25,.9),.028,-.3,.8)
arp(sh+1,E('e1')-.4,.8,[72,76,79,84,83,79],.018)
# explosions and collapse
tb=E('e1',0)+1.7;noise(E('e1')-.2,2,[400,2600],.03,.5,.2,1.3);riser(tb-1.2,1.2,52,69,.07);boom(tb,.75,110,28,4);noise(tb,3.,[30,420],.35,.02,2.6)
pads([(E('e1',1)-.2,Em),(E('e1',2),F),(E('e2'),Dm),(E('e2',1),Em),(E('e3'),Dm),(E('e4'),Am)],.045,1100)
tf=E('e1',2)-.05;whoosh(tf,3.2,2400,120,.28,.85);noise(tf,3.1,[25,160],.3,2.4,.2);riser(tf,3,64,40,.07)
hit=E('e2',0)+1.6;whoosh(hit-1.2,1.2,600,4000,.15,.95);boom(hit,.4,120,45,2);bell(hit,88,.06,0,1.6,fx);whoosh(hit+.05,1.,5000,9000,.05,.2,0,.9)
for z in hit+.5+2.2*np.sort(r.random(40)): bell(z,r.choice([76,79,81,84,88]),.018,r.uniform(-.8,.8),.5,fx)
t_a=E('e3',0)+.25;t_b=E1('e3',0)-.5;whoosh(t_a,t_b-t_a,3000,90,.32,.96);noise(t_a,t_b-t_a,[25,140],.35,3.,.05);riser(t_a,t_b-t_a,69,33,.08);boom(t_b,.85,130,26,5);noise(t_b,2.6,[30,500],.25,.01,2.4)
pad(E('e4')-.3,6.6,[45,52,57,60,64,71],.062,2300,.6,2.);boom(E('e4')+.6,.35,60,28,4);arp(E('e4')+.6,E('f1')-.5,.5,[76,79,83,88,91,88],.018);noise(E('e4'),6,[80,400],.05,1.,1.5,.2)
# pulsar ticks: real 1.3373 s period, in step with the picture
def tick(t,g=1.): x=tt(.12);add(fx,t-.004,(np.sin(2*np.pi*1150*x)*np.exp(-x*70)+.6*np.sin(2*np.pi*260*x)*np.exp(-x*38))*np.clip(x/.0015,0,1),.42*g,0,.5)
TK=E1('f1',1)+.12;tk=[TK+1.3373*i for i in range(40)];end=E('f4')-.35
for z in tk:
    if z<end: tick(z,1. if z<E('f2')-.2 else .42)
pad(E('f1')-.2,3.4,[45,57,64],.022,900,1.,1.5);noise(E('f2')-.3,E('f3')-E('f2'),[900,4200],.018,.6,.6)
pads([(E('f2')+1,Dm),(E('f2')+4.5,F),(E('f3'),Am),(E('f3',1),C),(E('f3',2),F),(E('f4'),Am)],.036,1200)
whoosh(E('f3'),3.2,300,1900,.10,.85)
for z in tk:
    if E('f3',1)-.4<z<end: whoosh(z-.55,1.1,250,1100,.10,.5,-.8,.8)
def buzz(t,d,f,g,nh):
    x=tt(d);v=sum(np.cos(2*np.pi*f*k*x)*np.exp(-k*f/3200) for k in range(1,nh));v/=np.abs(v).max();add(fx,t,v*np.clip(x/.08,0,1)*np.clip((d-x)/.35,0,1),g,0,.25)
buzz(E('f4')-.1,E('f4',1)+.8-E('f4'),29.95,.26,200);tb=E('f4',1)+.75;whoosh(tb-.5,2.,300,2200,.26,.4);boom(tb,.5,90,30,2.5)
pad(E('f4',2)-.2,4.4,Dm,.036,1300,.8,.6);buzz(E1('f4',3)+.02,1.75,716.36,.15,12)
# neutron star's supports
pads([(E('g1'),Am),(E('g1',1),F),(E('g1',2),Dm),(E('g2'),Em),(E('g2',1)+2.3,C),(E('g3'),Am),(E('g3',2),F),(E('g3',3),Dm),(E('g3',5),Em),(E('g4'),Dm),(E1('g4',0)-.2,Dm)],.043,1200)
t2=E('g2',1)+2.35;riser(E('g2',1)+.3,2.05,45,59,.08);boom(t2,.65,140,40,2.5);whoosh(t2,1.,2500,400,.16,.1)
noise(E('g3')+.3,E('g3',3)-E('g3'),[400,2600],.03,.5,.8,1.3);riser(E('g3',3),E1('g4',0)-.2-E('g3',3),33,50,.085);noise(E('g3',5),E1('g4',0)-.2-E('g3',5),[25,140],.36,7.,.05)
tc=E1('g4',0)-.2;whoosh(tc-.1,1.9,2600,60,.34,.8);boom(tc+1.6,.8,70,22,5.5);sub(tc+1.6,6,24,.12,.4,3);pad(tc+2.2,5.2,[36,48,55,63],.036,700,1.4,2.4);bell(E1('g4',1)+.3,69,.05,0,3.)
# summary and end
t_=[E('h1',1)-.1,E('h1',3)-.2,E('h1',4)-.2,E('h1',5)-.2]
pads([(E('h1')-.2,F),(E('h1',1),C),(E('h1',2)+.4,G),(E('h1',3),Am),(E('h1',4),F),(E('h1',5),Dm),(E('h2'),F)],.044,1500)
for z,n in zip(t_,(72,76,79,60)): bell(z+.15,n,.07,0,2.2);boom(z+.1,.2,70,36,2)
pads([(E('h2'),F),(E('h2',1),C),(E('h2',1)+2,G),(E('h2',2),Am),(E('h3'),F),(E('h3',1),C)],.046,1500);arp(E('h2'),E('h3'),.52,[72,76,79,84,79,76],.016)
pad(E('h3',1)-.2,6.4,[36,48,55,60,64,67,72],.064,2000,.8,4.);sub(E('h3',1)-.1,6,36,.08,.6,4);arp(E('h3',1),T-2,.45,[79,84,88,91,96,91],.020,1.8)
# ---- reverb, voice, mix ----
L=int(3.*SR);ir=r.standard_normal((L,2))*np.exp(-np.arange(L)/SR*2.2)[:,None];ir=flt(flt(ir,5200),180,'high');ir[:int(.012*SR)]=0;ir/=np.sqrt((ir**2).sum(0))
w2=np.ones(N)
wet=np.stack([fftconvolve(send[:,c],ir[:,c])[:N] for c in(0,1)],1)
v,s0=sf.read('audio/vo2.wav');v=resample_poly(v,2,1);v=np.pad(v,(0,max(0,N-len(v))))[:N];v=flt(v,75,'high')
e=np.sqrt(sosfiltfilt(butter(2,12/(SR/2),output='sos'),v**2).clip(1e-9));v=v*np.where(e>.07,(e/.07)**(-.4),1);v/=np.abs(v).max();v=v+.18*flt(v,[2500,6500],'band')
a=np.clip(sosfiltfilt(butter(1,2.0/(SR/2),output='sos'),(e>.012).astype(float)),0,1)
wet*=np.where(w2<1,np.maximum(w2,.12),1)[:,None]
bed=((mus*1.15+wet*.62)*(1-.42*a)[:,None]+fx*(1-.45*a)[:,None])*.62
tm=np.arange(N)/SR
for p,q_ in []: bed*=(1-np.clip((tm-p+1.2)/1.2,0,1)*np.clip((q_+.8-tm)/.8,0,1))[:,None]
mix=bed+v[:,None]
for tc,x in TONES: i=int(round(tc*SR))-len(x)//2;mix[i:i+len(x)]+=x[:,None]
mix*=np.clip((T-.05-tm)/1.6,0,1)[:,None]*np.clip(tm/.3,0,1)[:,None];mix=np.tanh(mix*1.02)/1.02
rms=lambda q:20*np.log10(np.sqrt((q[q!=0]**2).mean()));print('voice',rms(v[a>.9]),'bed under',rms(bed[a>.9]),'bed alone',rms(bed[a<.1]))
sf.write('audio/mix.wav',mix.astype(np.float32),SR,subtype='FLOAT')
