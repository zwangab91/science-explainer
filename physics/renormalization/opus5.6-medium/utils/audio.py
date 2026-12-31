import numpy as np,soundfile as sf,json
from scipy.signal import butter,sosfilt,sosfiltfilt,fftconvolve,resample_poly
SR=48000;_C=json.load(open('cues.json'));T=_C['dur'];N=int(T*SR);r=np.random.default_rng(8)
TONES=[];SIL=[];mus=np.zeros((N,2),np.float32);fx=np.zeros((N,2),np.float32);send=np.zeros((N,2),np.float32)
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

# ---- score, timed from the narration cues
C={(c['id'],c['i']):(c['t0'],c['t1']) for c in _C['cues']};q=lambda a,i=0,e=0:C[(a,i)][e]
def river(a,b,g=.05):
    d=b-a;n=r.standard_normal((int(d*SR),2));x=tt(d);n=n[:len(x)];y=flt(n,[250,1500],'band')*(.8+.2*np.sin(2*np.pi*.23*x)[:,None])+.5*flt(n,[1800,4200],'band')*(.6+.4*np.sin(2*np.pi*.41*x+1)[:,None])
    y*=(np.clip(x/.9,0,1)*np.clip((d-x)/.9,0,1))[:,None];add(fx,a,y,g)
    for z in np.sort(r.uniform(a+.5,b-.8,int(d*3.2))):
        w=tt(.09);f=r.uniform(480,1150);add(fx,z,np.sin(2*np.pi*np.cumsum(f*(1+1.6*w/.09))/SR)*np.exp(-w*42),g*r.uniform(.15,.55),r.uniform(-.8,.8),.35)
def seq(a,b,dt,notes,g=.018,dec=1.1):
    for i,z in enumerate(np.arange(a,b,dt)): bell(z,notes[i%len(notes)],g,np.sin(i*1.7)*.7,dec)
def chords(a,b,ch,g=.045,br=1200,ov=1.6):
    n=len(ch);d=(b-a)/n
    for i,c in enumerate(ch): pad(a+i*d-(.3 if i else 0),d+ov,c,g,br,min(2.,d*.4),min(2.4,d*.5))
D=dict(Dm=[38,50,57,62,65],Bb=[46,53,58,62,65],F=[41,53,57,60,65],C=[48,52,55,60,64],Gm=[43,50,55,58,62],Am=[45,52,57,60,64],D=[38,50,57,62,66,69],A=[45,52,57,61,64])
ti=q('a4',0,1);river(0,q('a2',1)+.2);river(q('a3')-.4,q('b1')-.2)
chords(.1,q('a2',1),[D['Dm'],D['Bb']],.04,1000);sub(0,q('a3'),38-12+12,.06)
whoosh(q('a2',1)-1.7,2.3,400,3800,.17,.8);boom(q('a2',1)+.35,.28,80,34);chords(q('a2',1),q('a3'),[[50,57,62,64]],.045,1800,.8)
chords(q('a3'),ti,[D['Gm'],D['Dm'],D['Am']],.042,1100);riser(ti-1.8,2.4,50,62,.05);boom(ti+.6,.38,92,33);pad(ti+.5,q('b1')-ti,[38,50,57,62,65,69],.058,2300,.4,2.2);sub(ti+.5,6,38,.09,.4);seq(ti+.7,q('b1')-1,.42,[74,77,81,86,81,77],.022)
# toy world: soft tick on every hop
import zg
nA=zg.nA;k=np.where(np.diff(np.floor(nA))>0)[0];
for i in k:
    z=zg.fA[i+1]/30
    if z<q('b3',1)+.6: add(fx,z,np.sin(2*np.pi*r.choice([1319,1568,1760,2093])*tt(.05))*np.exp(-tt(.05)*110),.05,r.uniform(-.6,.6),.5)
chords(q('b1')-.3,q('b3'),[D['F'],D['C'],D['Gm'],D['F']],.034,1000);seq(q('b1'),q('b3')-.5,.62,[65,72,69,77,72,76],.014)
for a,b in((q('b3')-.2,q('b3',1)+.4),(q('b3',3)-.1,q('b3',3)+1.1),(q('b3',4)-.1,q('b3',4)+1.3),(q('b4',0)+.5,q('b4',1)+1.9)): whoosh(a,b-a+.6,900,260,.10,.45)
chords(q('b3'),q('b5'),[D['Dm'],D['Bb'],D['F'],D['C']],.046,1500);sub(q('b3'),q('b5')-q('b3'),38,.06)
chords(q('b5'),q('c1'),[D['Dm'],D['Bb'],D['F']],.055,2200);bell(q('b5',2)+.3,86,.05,0,2.);seq(q('b5',2)+.4,q('c1')-.6,.40,[74,81,77,86,81,89],.022);sub(q('b5',2),q('c1')-q('b5',2),38,.08)
chords(q('c1'),q('c1',4),[D['Gm'],D['Am']],.036,1000);z=q('c1',4);whoosh(z-.1,3.6,1400,240,.13,.5);pad(z+2.2,q('c2',1)-z-1.4,D['Dm'],.055,2200,1.2,1.5);seq(z+2.6,q('c2',1)-.4,.40,[74,81,77,86],.022)
chords(q('c2',1),q('d1'),[D['Bb'],D['F'],D['C'],D['Dm']],.055,2300);seq(q('c2',1),q('d1')-.8,.40,[77,82,86,89,86,81],.020);sub(q('c2',1),q('d1')-q('c2',1),46-12,.07);boom(q('c3')+.1,.2,85,36,2)
chords(q('d1'),q('d2'),[D['Am'],D['Gm']],.036,1000);chords(q('d2'),q('d3'),[D['F'],D['C'],D['Bb']],.046,1500);seq(q('d2',1),q('d3')-1,.52,[72,77,81,76,84],.015)
import json as _j
try:
    for h in _j.load(open('cache/hits.json')): 
        if h<q('d2',5): add(fx,h,np.sin(2*np.pi*r.choice([392,440,523,587])*tt(.25))*np.exp(-tt(.25)*26),.07,-.3,.4)
except FileNotFoundError: pass
chords(q('d3'),q('e1'),[D['Dm'],D['Bb'],D['F']],.040,1100);sub(q('d3',3),9,34,.05)
chords(q('e1'),q('e2'),[D['Gm'],D['C'],D['F'],D['F']],.05,1700);boom(q('e1',4)+.2,.25,88,35,2.4);seq(q('e1',4),q('e2')-1,.5,[69,72,77,81,84],.016);whoosh(q('e1',1),1.3,900,260,.08,.4);whoosh(q('e1',3),1.3,900,260,.08,.4)
chords(q('e2'),q('e3',1),[D['Am'],D['Dm']],.034,900)
for x in(q('e3',1)+.75,q('e3',2)+.1,q('e3',3)+.1,q('e3',3)+1.25):
    for m in range(14): add(fx,x+r.uniform(0,.35),np.sin(2*np.pi*r.choice([1319,1760,2093,2637])*tt(.05))*np.exp(-tt(.05)*110),.022,r.uniform(-.8,.8),.5)
    whoosh(x+.3,1.,800,240,.10,.4)
chords(q('e3',1),q('e5'),[D['Dm'],D['Gm'],D['Bb'],D['C']],.05,1600);sub(q('e3',1),q('e5')-q('e3',1),38,.07);chords(q('e5'),q('f1'),[D['F'],D['C']],.045,1500);seq(q('e5'),q('f1')-1,.5,[77,81,84,89],.015)
river(q('f1')-.4,q('f2')-.1,.045);chords(q('f1'),q('f2'),[D['Dm'],D['Bb'],D['F'],D['C']],.044,1400);boom(q('f1',2)+1.7,.16,85,38,2)
chords(q('f2'),q('f3'),[D['Gm'],D['Am']],.038,900);sub(q('f2'),10,31,.07)
river(q('f3')-.4,T-.1,.05);chords(q('f3'),T-2.5,[D['Bb'],D['C'],D['D']],.056,2200,2.6);sub(q('f3',2),T-q('f3',2)-.5,38,.09,1.5,3.);seq(q('f3',2,1)+.4,T-2.6,.46,[74,78,81,86,90],.022,1.7)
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
