"""Original score, sound effects and mix. Everything is synthesised here."""
import numpy as np, soundfile as sf, json, sys
from scipy.signal import butter, sosfilt, fftconvolve, resample_poly
SR=48000; T=json.load(open('timing.json')); S=lambda i:T[i][0]; E=lambda i:T[i][1]
from cues import END,hook_hits,FALLT,fin_hits,gap_hits,WT,WSP,GT,GSP,T_FZ,T_UF
N=int((END+.3)*SR); t=np.arange(N)/SR; rng=np.random.default_rng(1)
def bp(x,lo,hi,o=2): return sosfilt(butter(o,[lo,hi],'band',fs=SR,output='sos'),x)
def lp(x,f,o=2): return sosfilt(butter(o,f,'low',fs=SR,output='sos'),x)
def env(pts): return np.interp(t,[p[0] for p in pts],[p[1] for p in pts])
def put(buf,x,at,g=1.,pan=0.):
    i=int(at*SR);
    if i<0 or i>=N: return
    n=min(len(x),N-i); buf[0,i:i+n]+=x[:n]*g*np.sqrt((1-pan)/2)*1.414; buf[1,i:i+n]+=x[:n]*g*np.sqrt((1+pan)/2)*1.414
f0=lambda m:440*2**((m-69)/12)
# ---- music
mus=np.zeros((2,N)); wet=np.zeros((2,N))
def pad(notes,a,b,g=.05,bright=900):
    n=int((b-a+3)*SR); tt=np.arange(n)/SR; e=np.minimum(1,tt/2.2)*np.clip((b-a+3-tt)/3.2,0,1); e=e*e*(3-2*e)
    for m in notes:
        for ch in(0,1):
            x=0
            for d in(-.06,.05):
                f=f0(m+d*(1 if ch else -1)); ph=2*np.pi*f*tt+rng.uniform(0,6); x=x+sum(np.sin(k*ph)/k**1.7*np.exp(-(k*f/bright)**2) for k in range(1,7))
            i=int(a*SR); k=min(n,N-i);
            if k>0: mus[ch,i:i+k]+=(x*e*(1+.12*np.sin(2*np.pi*.17*tt+m)))[:k]*g; wet[ch,i:i+k]+=(x*e)[:k]*g*.6
def pluck(m,at,g=.09,dur=2.6,pan=0.):
    tt=np.arange(int(dur*SR))/SR; f=f0(m); x=sum(a*np.sin(2*np.pi*f*r*tt)*np.exp(-tt*d) for a,r,d in((1,1,1.9),(.35,2.001,3.2),(.18,3.01,5),(.08,5.4,9)))*np.minimum(1,tt/.004); put(mus,x,at,g,pan); put(wet,x,at,g*.8,-pan)
def bass(m,a,b,g=.10):
    n=int((b-a+.8)*SR); tt=np.arange(n)/SR; x=(np.sin(2*np.pi*f0(m)*tt)+.25*np.sin(4*np.pi*f0(m)*tt))*np.minimum(1,tt/.5)*np.clip((b-a+.8-tt)/1.2,0,1); put(mus,x,a,g)
D=dict(Dm9=(38,[53,57,60,64]),Bb=(34,[53,57,62,65]),F=(41,[53,57,60,67]),C=(36,[52,55,60,62]),Gm=(43,[53,58,62,65]),Am=(33,[52,55,60,64]),D=(38,[54,57,62,64]),A7=(33,[52,55,57,61]))
def sect(a,b,ch,arp=0.,g=.045,step=.5,bright=900):
    L=4.8; n=max(1,round((b-a)/L)); L=(b-a)/n
    for i in range(n):
        r,ns=D[ch[i%len(ch)]]; x=a+i*L; pad(ns,x,x+L,g,bright); bass(r,x,x+L)
        if arp:
            pat=[0,2,1,3,2,3,1,2]; m=int(L/step)
            for k in range(m): pluck(ns[pat[k%8]]+12*(1+(k%16>9)),x+k*step,arp*(1 if k%4==0 else .7),2.4,.5*np.sin(k*1.9))
sect(0,S('h4')-.4,['Dm9','Bb'],.045); sect(S('h4')-.2,S('h5')-.5,['Gm']); sect(S('h5')-.4,S('g1')-1.4,['Bb','C','Am'],.05)
sect(S('g1')-1.,S('g3')+3.8,['Dm9'],0,.04,bright=600); sect(S('g3')+4,S('g6')-.6,['F','Bb'],.035); sect(S('g6')-.2,S('g9')-.4,['F','C','Dm9','Bb'],.06,.05,.4,1300); sect(S('g9')-.2,S('c1')-1.2,['Gm','F'],.045)
sect(S('c1')-1.,S('c6')-1.,['Dm9','F','Am','Bb'],.032); sect(S('c6')-.8,S('c9')-1.,['Gm','Dm9','Bb'],.026); sect(S('c9')-.8,S('t1')-1.4,['Am','F','C'],.04)
sect(S('t1')-1.2,S('t4')-.6,['Bb','F','C'],.045); sect(S('t4')-.4,S('p1')-1.,['Dm9','A7'],.03)
sect(S('p1')-.8,S('p3')-.4,['Dm9','Bb'],.045,step=.4); sect(S('p3')-.2,S('p5')-.9,['Gm','Dm9','A7'],.035,step=.3); sect(S('p5')-.7,S('r1')-1.3,['Bb','F','C','F'],.065,.055,.4,1500)
sect(S('r1')-1.1,S('r3')-.9,['Bb','C'],.04); sect(S('r3')-.7,END-3.,['Dm9','F'],.05); pad([50,57,62,66],END-3.,END-1.5,.04)
# ---- effects
fx=np.zeros((2,N))
def tok(at,m,g,pan=0.):
    tt=np.arange(int(.5*SR))/SR; f=f0(m); x=(np.sin(2*np.pi*f*tt)*np.exp(-tt*16)+.5*np.sin(2*np.pi*f*2.76*tt)*np.exp(-tt*34)+.25*rng.normal(size=len(tt))*np.exp(-tt*260)); put(fx,x,at,g,pan); put(wet,x,at,g*.5,pan)
scale=[86,84,81,79,77,74,72,69,67,65,62,60]      # always stepping down, folding back an octave: an endless descent
def shep(k,at,g):
    for o in range(3):
        m=scale[k%12]+12*(o-1)-0; pos=(o*12+(11-k%12))/36; tok(at,m,g*np.sin(np.pi*pos)**2,.45*np.sin(k*2*np.pi/18))
for k,h in enumerate(hook_hits):
    if h<FALLT-.01: shep(k,h,.12)
for k,h in enumerate(gap_hits): shep(k,h,.07)
for k,h in enumerate(fin_hits):
    if h<END-1.2: shep(k,h,.075*float(np.clip((END-1.2-h)/2.5,0,1)))
def whoosh(at,d=1.4,lo=200,hi=1800,g=.12):
    n=int(d*SR); x=rng.normal(size=n); tt=np.linspace(0,1,n); e=np.sin(np.pi*tt)**2; put(fx,(bp(x,lo,hi)*e*(1-tt)+bp(x,lo*.5,hi*.5)*e*tt),at,g); put(wet,bp(x,lo,hi)*e,at,g*.4)
tt=np.arange(int(1.8*SR))/SR; put(fx,np.sin(2*np.pi*(700*tt-170*tt**2))*np.exp(-tt*1.5)*np.minimum(1,tt*20),FALLT,.05); whoosh(S('h4'),3.4,120,900,.10)
for a,d in((S('h5')-.9,1.),(S('h6')+.8,.9),(S('g6')-.3,4.),(S('g8')+.0,1.6),(S('g9')-.3,2.8),(S('c1')-1.6,1.2),(S('c10')-1.1,.9),(S('t1')-1.7,1.),(S('t5')-.6,.6),(S('p1')-1.4,1.),(S('r1')-.6,1.),(S('r3')-1.0,3.)): whoosh(a,d)
def chime(at,ms,g=.05):
    for k,m in enumerate(ms): pluck(m,at+k*.09,g,3.4,.3*(-1)**k)
chime(S('g5')+.35,[77,81,84,89]); chime(S('c5')+1.,[74,81,86,88]); chime(S('t4')+.5,[70,77,82]); chime(S('h6')+2.0,[77,84]); chime(S('h6')+3.0,[74,81]); chime(S('r1')+.6,[77,84]); chime(S('r2'),[74,81])
for i in range(24): tok(S('g3')-.1+i*2.7/24,72+i%5,.018)
nz=rng.normal(size=(2,N)); amb=np.zeros((2,N))
wind=env([(0,0),(S('g1')-1.3,0),(S('g1')-.3,1),(S('g6'),.8),(S('g8'),1.),(S('g9')+1,.0),(S('t1')-1.3,0),(S('t1')-.5,.7),(S('t5')-.5,.6),(S('t5'),0)])*(.7+.3*np.sin(2*np.pi*.11*t)*np.sin(2*np.pi*.043*t+1))
rain=env([(0,0),(S('g8')+.8,0),(S('g8')+2.,1),(S('g9')-.2,1),(S('g9')+.8,0)])
riv=env([(0,0),(S('c1')-1.3,0),(S('c1')-.2,1),(S('t1')-1.7,1),(S('t1')-1.2,0)]); steam=env([(0,0),(S('p5')+1.6,0),(S('p5')+2.4,1),(S('p6')-.8,1),(S('p6')-.3,0)])
for c in(0,1):
    amb[c]+=bp(nz[c],140,620)*wind*.10+bp(nz[c],2200,8000)*rain*.022+(bp(nz[c],250,1400)*.05+bp(nz[c],1400,4500)*.018*(1+.4*np.sin(2*np.pi*.9*t+c)*np.sin(2*np.pi*.37*t)))*riv+bp(nz[c],300,2600)*steam*.05
# paddle ticks and generator hum follow the on-screen speed
ph=np.cumsum(np.interp(t,WT,WSP))/SR/(2*np.pi/6); ti=np.where(np.diff(np.floor(ph))>0)[0]
for i in ti:
    if t[i]<S('c9')-1.: x=bp(rng.normal(size=int(.16*SR)),350,1500)*np.exp(-np.arange(int(.16*SR))/SR*28); put(fx,x,t[i],.13,.1)
x=np.arange(int(.9*SR))/SR; put(fx,bp(rng.normal(size=len(x)),180,1300)*np.exp(-x*6)+.5*np.sin(2*np.pi*(150-60*x)*x)*np.exp(-x*9),S('c4')+1.75,.35)
sp=np.interp(t,GT,GSP)*env([(0,0),(S('p1')-.9,0),(S('p1')-.2,1),(S('p6')-.9,1),(S('p6')-.3,0)]); tease=env([(0,0),(S('h5')-.5,0),(S('h5')+.2,.8),(S('h5')+3.2,.8),(S('h5')+3.7,0)]); sp=sp+tease; hp=2*np.pi*np.cumsum(35+23*np.minimum(sp,1.1))/SR
hum=(np.sin(hp)+.6*np.sin(2*hp)+.25*np.sin(4*hp+.4))*sp*(.75+.25*np.sin(2*np.pi*np.cumsum(.83*sp)/SR))*.045; amb+=hum
city=env([(0,0),(S('p6')-.5,0),(S('p6')+1.5,1),(S('r1')-.5,1),(S('r1')-.1,0)]); amb+=lp(nz,220)*city*.05
# ---- reverb
n=int(2.8*SR); ir=np.stack([lp(rng.normal(size=n),5200)*np.exp(-np.arange(n)/SR*2.1) for _ in(0,1)]); ir/=np.sqrt((ir**2).sum(1,keepdims=True)); rev=np.stack([fftconvolve(wet[c],ir[c])[:N] for c in(0,1)])
# ---- voice
vo=np.zeros(N)
for k,(a,b) in T.items():
    x,s=sf.read(f'vo/af_heart/{k}.wav'); x=resample_poly(x,SR,s); i=int(a*SR); vo[i:i+len(x)]+=x
vo=sosfilt(butter(2,70,'high',fs=SR,output='sos'),vo); vo=vo+.18*bp(vo,2500,6000,1); vo/=np.percentile(np.abs(vo[np.abs(vo)>.02]),95); vo=np.tanh(vo*.62)/np.tanh(1.)*.72
ve=np.abs(vo); w=int(.09*SR); ve=fftconvolve(ve,np.ones(w)/w,'same'); on=np.clip(ve/.05,0,1); k=int(.35*SR); on=np.clip(fftconvolve(on,np.hanning(k)/np.hanning(k).sum(),'same'),0,1); duck=1-.58*on
vr=np.stack([fftconvolve(vo,ir[c][:int(.9*SR)])[:N] for c in(0,1)])*.035
bed=(mus*1.0+rev*.55)*.95; mix=vo+vr+bed*duck+fx*(1-.35*on)+amb*(1-.4*on)
mix*=np.clip(t/.3,0,1)*np.clip((END-t)/1.2,0,1); pk=np.abs(mix).max(); print('peak',pk,'bed rms',np.sqrt((bed**2).mean()),'vo rms',np.sqrt((vo[on>.8]**2).mean()),'ducked bed+fx during vo',np.sqrt((((bed*duck+fx*(1-.35*on)+amb*(1-.4*on))[:,on>.8])**2).mean()))
mix=np.tanh(mix/max(1,pk*.75))*.95; sf.write('mix.wav',mix.T,SR,subtype='PCM_24')
