import numpy as np,soundfile as sf,json
from scipy.signal import butter,sosfilt,sosfiltfilt,resample_poly,fftconvolve
SR=48000;D=235.4;N=int(D*SR);t=np.arange(N)/SR;rng=np.random.default_rng(0)
def curve(K):return np.interp(t,[a for a,_ in K],[b for _,b in K])
def bp(x,lo,hi):return sosfilt(butter(2,[lo,hi],'band',fs=SR,output='sos'),x)
def lp(x,f):return sosfilt(butter(2,f,fs=SR,output='sos'),x)
def ntf(m):return 440*2**((m-69)/12)
mus=np.zeros((N,2));fx=np.zeros((N,2))
def add(b,s,at,g=1.,pan=0.):
    i=int(at*SR);n=min(len(s),N-i)
    if n>0:b[i:i+n,0]+=s[:n]*g*np.cos((pan+1)*np.pi/4)*1.2;b[i:i+n,1]+=s[:n]*g*np.sin((pan+1)*np.pi/4)*1.2
# ---- pads: chord progression, changes aligned to scenes
def pad(notes,dur,bright=1.,at=2.2,rel=3.5):
    n=int((dur+rel)*SR);x=np.arange(n)/SR;o=np.zeros((n,2))
    env=np.clip(x/at,0,1)**1.5*np.clip((dur+rel-x)/rel,0,1)**1.5
    for m in notes:
        f=ntf(m)
        for ch in(0,1):
            for det in(-.0022,.0017,.0005):
                ph=rng.uniform(0,6.28);w=2*np.pi*f*(1+det*(1 if ch else -1))*x+ph+.6*np.sin(2*np.pi*.17*x+ph)*.3
                s=np.sin(w)+.32*bright*np.sin(2*w+ph)+.13*bright*np.sin(3*w)+.05*bright*np.sin(4*w)
                o[:,ch]+=s*(60/m)**1.2
    return o*env[:,None]/len(notes)/3
Am=(45,57,60,64,71);F=(41,57,60,64,69);C=(48,55,64,67,74);G=(43,55,59,62,69);Dm=(38,57,60,65,69);Em=(40,55,59,64,71);Fm7=(41,60,64,67,72);Csus=(36,55,62,67,72)
prog=[(0,8,Am,.5),(8,8.5,F,.6),(18.4,9.5,Am,.4),(28.2,8,F,.7),(36.2,4.4,Am,.6),(40.6,5,C,1.1),(45.6,4.2,Em,.6),(49.8,4.4,G,1.),(54.2,8.4,C,.8),(62.6,5,G,.8),(67.7,7.4,Dm,.7),(75.1,3.5,Am,.8),(78.6,5.4,F,1.1),
(84,8.4,Dm,.4),(92.4,7.6,F,.7),(100,6.2,G,.9),(106.2,6.6,C,1.2),(112.8,7.2,Am,.7),(120,3.6,F,.8),(125.2,1.4,Dm,.3),(126.7,7.6,Am,.7),(134.3,8.2,Em,.6),(142.5,4.6,G,1.),(147.1,3,Dm,.8),(151.2,7,Am,.6),
(158.4,4.4,Fm7,.9),(162.8,6.6,C,1.),(169.4,2.9,Fm7,1.1),(172.3,3.2,G,1.2),(175.5,7.6,Am,.9),(183.1,8.5,F,.8),(191.6,8.6,Dm,.8),(200.2,4.7,G,1.),(204.9,5.2,C,1.1),(210.1,7.5,F,.8),(217.6,5,G,1.),(224,3.9,Am,.4),(228.2,6.,C,1.3)]
for a,d,c,br in prog:
    p=pad(c,d,br);i=int(a*SR);n=min(len(p),N-i);mus[i:i+n]+=p[:n]*.30
# soft pulse arpeggio
def pluck(m,g=1.):
    n=int(1.6*SR);x=np.arange(n)/SR;f=ntf(m);return g*(np.sin(2*np.pi*f*x)+.35*np.sin(4*np.pi*f*x)*np.exp(-x*6)+.12*np.sin(2*np.pi*f*3.01*x)*np.exp(-x*12))*np.exp(-x*3.6)*np.clip(x/.004,0,1)
beat=.4
for a,d,c,br in prog:
    if a<28 or br<.65 or a>232:continue
    k=0;seq=[c[1]+12,c[2]+12,c[3]+12,c[4]+12,c[3]+12,c[2]+12]
    for q in np.arange(a+.1,a+d-.2,beat):
        add(mus,pluck(seq[k%6]),q+rng.uniform(-.006,.006),.052*br*(1. if k%3==0 else .65),.55*np.sin(k*1.3));k+=1
def reverb(b,g,dec=2.6):
    n=int(3.2*SR);x=np.arange(n)/SR;o=b.copy()
    for ch in(0,1):
        ir=np.random.default_rng(ch+7).normal(size=n)*np.exp(-x*dec)*np.clip(x/.02,0,1);ir=lp(ir,4200);ir/=np.sqrt((ir**2).sum());o[:,ch]+=g*fftconvolve(b[:,ch],ir)[:N]
    return o
mus=reverb(mus,.45)
# ---- effects
wn=rng.normal(size=N);wn2=rng.normal(size=N)
def st(s,g):fx[:,0]+=s*g;fx[:,1]+=np.roll(s,331)*g
# torch
tor=(bp(wn,250,2600)*.5+lp(wn2,220)*1.6)*(1+.25*lp(rng.normal(size=N),9)*12);st(tor*curve([(0,0),(3.3,0),(3.6,1),(15.9,1),(16.35,0),(D,0)]),.045)
add(fx,bp(rng.normal(size=int(.25*SR)),500,5000)*np.exp(-np.arange(int(.25*SR))/SR*18),3.3,.35)
def metal(freqs,dec,dur=1.6,seed=0):
    x=np.arange(int(dur*SR))/SR;r=np.random.default_rng(seed);return sum(np.sin(2*np.pi*f*x+r.uniform(0,6))*np.exp(-x*dec*(1+i*.35))/(1+i*.5) for i,f in enumerate(freqs))*np.clip(x/.0006,0,1)
NF=(2140,3380,5230,7110,1290)
def clink(at,g,s=0):add(fx,metal(np.array(NF)*(1+.02*s),9,seed=s),at,g);add(fx,lp(rng.normal(size=int(.06*SR)),900)*np.exp(-np.arange(int(.06*SR))/SR*60),at,g*2.2)
r0=16.62;t1=np.sqrt(2*1.15/42);v=42*t1*.28;clink(r0,.05,3);clink(r0+t1,.22,0);clink(r0+t1+2*v/42,.09,1);clink(r0+t1+.78,.24,2);clink(r0+t1+.78+.21,.09,1);clink(r0+t1+.78+.42,.04,2)
def boom(at,g,f=46):
    x=np.arange(int(2.6*SR))/SR;add(fx,np.sin(2*np.pi*(f*x+18*(1-np.exp(-x*9))/9*2))*np.exp(-x*2.1)*np.clip(x/.004,0,1),at,g)
boom(r0,.34)
def whoosh(at,dur,g,lo=300,hi=2400):
    n=int(dur*SR);x=np.arange(n)/n;s=bp(rng.normal(size=n),lo,hi)*np.sin(np.pi*x**1.4)**2;add(fx,s,at,g)
whoosh(28.7,2.0,.30);whoosh(40.5,1.2,.14);whoosh(79,4.4,.12,200,1500);whoosh(141.8,1.7,.12);whoosh(169.3,2.1,.22,200,1500);whoosh(172.2,2.2,.26,150,1200);whoosh(188.6,2.4,.12);whoosh(29.8,1.,.0)
# coins: clicks at the real flip times
try:
    F=np.load('sim/flips.npz');T,X_=F['t'],F['x']
    for a,xx in zip(T,X_):
        f=3000+rng.uniform(-700,900);x=np.arange(int(.12*SR))/SR;add(fx,(np.sin(2*np.pi*f*x)+.5*np.sin(2*np.pi*f*1.51*x))*np.exp(-x*55),a+.36,.022*rng.uniform(.4,1),float(np.clip(xx/9,-1,1)))
except FileNotFoundError:print('no flips')
clink(65.75+.38,.10,1)
# sonified simulation: hiss level follows disorder, chord swells with |m|
c=np.load('sim/cool2.npz');tw=np.interp(t,[0,95.4,111,114,D],[0,95.4,107.2,109,D]);mc=np.interp(tw,(np.arange(len(c['m']))+c['f0'])/24,np.abs(c['m']))
h=np.load('sim/heat.npz');mh=np.interp(t,(np.arange(len(h['m']))+h['f0'])/24,np.abs(h['m']))
g=lambda a,b_,f=.6:np.clip((t-a)/f,0,1)*np.clip((b_-t)/f,0,1)
cold=np.interp(t,[0,93,96.5,104,D],[1,1,.35,.06,.06])
his=bp(wn2,900,7500);st(his*(g(83.8,112.5)*np.maximum(cold*(1-mc)+.0,0)),.050);st(his*(g(113,127)*(1-mh)**1.5),.05)
th=np.interp(t,[0,217.3,221.8,222.6,224.0,225.4,D],[114,114,121.6,123.3,125.3,126.6,126.6]);m2=np.interp(th,(np.arange(len(h['m']))+h['f0'])/24,np.abs(h['m']));st(his*g(217.6,225.6)*(1-m2)**1.5,.05)
def chord(ns):return sum(np.sin(2*np.pi*ntf(n)*t+i)*(1+.3*np.sin(2*np.pi*(.11+.03*i)*t)) for i,n in enumerate(ns))/len(ns)
st(chord((48,55,60,64,67,72))*(g(95,113.5,1.5)*mc**1.3),.075);st(chord((45,52,57,60,64,69))*(g(113,127,1.)*mh**1.5),.075)
st(chord((43,50,55,59,62,67))*(g(217.6,225.6)*m2**1.5),.06)
boom(123.75,.30,50);boom(222.7,.22,50)
clink(143.5,.16,1);boom(150.0,.2)
# low simmering heat under coins / hot atoms
rum=lp(wn,130);st(rum*curve([(0,0),(68.6,0),(69.8,1),(75.2,1),(76.2,0),(76.8,0),(77.2,1),(78.6,0),(147,0),(149,1),(156.5,.7),(158,0),(215.9,0),(216.3,1),(217.6,0),(D,0)]),.35)
# final snap
clink(226.6+39.5/24,.34,0);clink(226.6+39.5/24+.05,.12,2);boom(228.26,.30,55);whoosh(226.6,1.5,.07)
fx=reverb(fx,.22,3.4)
vo,sr=sf.read('vo.wav');_i=int(228.0*sr);_t=vo[_i:].copy();vo[_i:]=0;_n=int(.42*sr);vo=np.concatenate([vo[:_i],np.zeros(_n),_t]);vo=resample_poly(vo,2,1);vo=np.pad(vo,(0,max(0,N-len(vo))))[:N]
vo=sosfilt(butter(2,75,'high',fs=SR,output='sos'),vo);r=np.sqrt(np.mean(vo[np.abs(vo)>.01]**2));vo*=.115/r
def lim(x):return np.tanh(x*1.1)/1.1
e=np.sqrt(sosfiltfilt(butter(1,3,fs=SR,output='sos'),vo**2).clip(0));duck=1-.50*np.clip(e/.05,0,1)
fade=np.clip((D-t)/1.6,0,1)
mus*=.115*.55/np.sqrt((mus**2).mean())
out=vo[:,None]*1.0+mus*(duck*fade)[:,None]+fx*((1-.3*(1-duck)/.5)*fade)[:,None]
room=np.zeros((N,2));room[:,0]=vo;room[:,1]=vo;out+=(reverb(room,.05,7)-room)*1.
out=lim(out);sf.write('mix.wav',out,SR,subtype='PCM_24')
v=np.abs(vo)>.01
print('vo',np.sqrt((vo[v]**2).mean()),'mus under vo',np.sqrt(((mus*duck[:,None])[v]**2).mean()),'fx under vo',np.sqrt((fx[v]**2).mean()),'peak',np.abs(out).max())
