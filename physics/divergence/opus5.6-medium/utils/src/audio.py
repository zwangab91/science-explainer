"""Original score, sound effects and mix. Everything is synthesised here (fixed seed)."""
import numpy as np, soundfile as sf, json
from scipy.signal import butter, sosfilt, fftconvolve, resample_poly
SR=48000; J=json.load(open('cues.json')); C={(c['id'],c['i']):(c['t0'],c['t1']) for c in J['cues']}; END=J['dur']; T=json.load(open('times.json'))
S=lambda i,k=0:C[(i,k)][0]; E=lambda i,k=0:C[(i,k)][1]
N=int(END*SR); t=np.arange(N)/SR; rng=np.random.default_rng(1)
def bp(x,lo,hi,o=2): return sosfilt(butter(o,[lo,hi],'band',fs=SR,output='sos'),x)
def lp(x,f,o=2): return sosfilt(butter(o,f,'low',fs=SR,output='sos'),x)
def env(p): return np.interp(t,[q[0] for q in p],[q[1] for q in p])
def put(buf,x,at,g=1.,pan=0.):
    i=int(at*SR)
    if i<0 or i>=N: return
    n=min(len(x),N-i); buf[0,i:i+n]+=x[:n]*g*np.sqrt((1-pan)/2)*1.414; buf[1,i:i+n]+=x[:n]*g*np.sqrt((1+pan)/2)*1.414
f0=lambda m:440*2**((m-69)/12)
mus=np.zeros((2,N)); wet=np.zeros((2,N)); fx=np.zeros((2,N))
def pad(ns,a,b,g=.05,bright=900):
    n=int((b-a+3)*SR); tt=np.arange(n)/SR; e=np.minimum(1,tt/2.4)*np.clip((b-a+3-tt)/3.2,0,1); e=e*e*(3-2*e)
    for m in ns:
        for ch in(0,1):
            x=0
            for d in(-.06,.05): f=f0(m+d*(1 if ch else -1)); ph=2*np.pi*f*tt+rng.uniform(0,6); x=x+sum(np.sin(k*ph)/k**1.7*np.exp(-(k*f/bright)**2) for k in range(1,6))
            i=int(max(a,0)*SR); k=min(n,N-i)
            if k>0: mus[ch,i:i+k]+=(x*e*(1+.12*np.sin(2*np.pi*.15*tt+m)))[:k]*g; wet[ch,i:i+k]+=(x*e)[:k]*g*.7
def pluck(m,at,g=.08,pan=0.,dur=2.8):
    tt=np.arange(int(dur*SR))/SR; f=f0(m); x=sum(a*np.sin(2*np.pi*f*r*tt)*np.exp(-tt*d) for a,r,d in((1,1,1.8),(.35,2.001,3.2),(.16,3.01,5),(.06,5.4,9)))*np.minimum(1,tt/.004); put(mus,x,at,g,pan); put(wet,x,at,g*.9,-pan)
def bass(m,a,b,g=.09):
    n=int((b-a+.8)*SR); tt=np.arange(n)/SR; put(mus,(np.sin(2*np.pi*f0(m)*tt)+.25*np.sin(4*np.pi*f0(m)*tt))*np.minimum(1,tt/.6)*np.clip((b-a+.8-tt)/1.2,0,1),max(a,0),g)
D=dict(Em=(40,[55,59,62,66]),C=(36,[55,59,60,64]),G=(43,[55,59,62,69]),D=(38,[54,57,62,64]),Am=(33,[52,57,59,64]),Bm=(35,[54,57,62,66]),Cs=(36,[55,60,62,67]),B7=(35,[51,57,59,66]))
def sect(a,b,ch,arp=0.,g=.045,step=.5,bright=900):
    n=max(1,round((b-a)/5.)); L=(b-a)/n
    for i in range(n):
        r,ns=D[ch[i%len(ch)]]; x=a+i*L; pad(ns,x,x+L,g,bright); bass(r,x,x+L)
        if arp:
            pat=[0,2,1,3,2,3,1,2]
            for k in range(int(L/step)): pluck(ns[pat[k%8]]+12*(1+(k%16>9)),x+k*step,arp*(1 if k%4==0 else .7),.5*np.sin(k*1.9))
s=T['shots']
sect(0,S('h3')-.2,['Em','C'],0,.05,bright=700); sect(S('h3'),S('b1')-.4,['Am','B7'],.03,.045); sect(S('b1')-.2,S('b4')-.4,['Em','G','C'],0,.03,bright=600); sect(S('b4')-.2,S('s1')-.6,['Am','B7'],0,.035,bright=600)
sect(s[1],S('s3')-.2,['Em','C'],.035,.04); sect(S('s3'),s[2],['Am','Bm','C','D'],.05,.05,step=.31,bright=1200); sect(s[2],s[3],['G','D'],.03,.05); sect(s[3],s[4],['C','D'],.03,.045)
sect(s[4],s[5],['G','Bm','C'],.05,.055,step=.4,bright=1400); sect(s[5],S('x4')-.3,['Em','C','Am'],.0,.035); sect(S('x4')-.1,s[7],['G','D','Em','C'],.045,.045); sect(s[7],s[8],['Em','Bm','C','D'],.04,.045,bright=1100)
sect(s[8],s[9],['Am','Em','C'],.03,.045); sect(s[9],s[10],['G','D'],.05,.05,bright=1300); sect(s[10],S('f3')-.2,['Em','C'],.045,.045); sect(S('f3'),S('f4')-.3,['B7'],0,.03); sect(S('f4')-.2,S('f5')-.4,['Am','C','D'],.055,.05,step=.36,bright=1300); sect(S('f5')-.3,s[11],['G','C'],.06,.065,step=.36,bright=1700)
sect(s[11],S('c2')-.4,['Em','C'],.03,.045); sect(S('c2')-.3,END-2.2,['G','Em'],.03,.05)
def ping(at,m,g,pan=0.): tt=np.arange(int(.35*SR))/SR; x=np.sin(2*np.pi*f0(m)*tt*(1+.03*np.exp(-tt*60)))*np.exp(-tt*18)*np.minimum(1,tt/.003); put(fx,x,at,g,pan); put(wet,x,at,g*.7,pan)
sc=[0,2,4,7,9]
for n in(1,2,3):
    g=.030 if n<3 else .018
    for i,x in enumerate(T[f'in{n}']): ping(x,88+sc[i%5],g,-.35)
    for i,x in enumerate(T[f'out{n}']): ping(x,76+sc[i%5],g*1.2,.35)
def whoosh(at,d=1.3,lo=150,hi=1200,g=.12):
    n=int(d*SR); x=rng.normal(size=n); tt=np.linspace(0,1,n); e=np.sin(np.pi*tt)**2; put(fx,bp(x,lo,hi)*e*(1-tt)+bp(x,lo*.5,hi*.5)*e*tt,at,g); put(wet,bp(x,lo,hi)*e,at,g*.4)
for i,x in enumerate(T['HT']): whoosh(x-.12,.6,200,1600,.13); pluck(64+[0,3,7,8,10,12,15,17,19,20,24][i]-0,x,.10)
def thud(at,g=.3): x=np.arange(int(1.2*SR))/SR; y=np.sin(2*np.pi*(80-25*x)*x)*np.exp(-x*5)+.3*bp(rng.normal(size=len(x)),200,900)*np.exp(-x*12); put(fx,y,at,g); put(wet,y,at,g*.6)
thud(T['HT'][-1]+.7); whoosh(S('b4')-.6,1.8); whoosh(S('d1')+.2,2.2,300,2500,.10); whoosh(S('f3')+.2,1.9,250,3000,.16); whoosh(S('f4',2)-.1,1.8,200,2200,.14); thud(S('f5')+.1,.18)
for x in s[2:]: whoosh(x-.6,1.1,120,900,.09)
def chime(at,ms,g=.05):
    for k,m in enumerate(ms): pluck(m,at+k*.09,g,.3*(-1)**k,3.6)
chime(1.0,[76,79,83,88],.05); chime(S('d2')+.4,[79,83,86,91]); chime(S('b5',1)+.4,[76,81,84]); chime(S('x3',3),[79,83]); chime(S('x6',1)+.4,[74,79,83]); chime(S('m2'),[76,83]); chime(S('f5')+.3,[79,83,86,91,95],.055)
for k,a,ms in((0,'d3',[79,83]),(2,'d3',[76,72]),(5,'d3',[79])): chime(S(a,k),ms,.05)
for a in(1,2,3): chime(S('f1',a),[[74,79],[76,81],[79,86]][a-1],.05)
nz=rng.normal(size=(2,N)); amb=np.zeros((2,N)); w=np.zeros(N)
for a,b in((0,s[4]),(s[5],s[7]),(s[11],END+5)): w=np.maximum(w,np.clip((t-a+.4)/.6,0,1)*np.clip((b+.2-t)/.5,0,1))
spr=np.clip((t-s[5])/.6,0,1)*np.clip((s[7]-t)/.6,0,1); bz=T['burn']; burn=np.clip((t-bz[0])/.25,0,1)*np.clip((bz[1]-t)/.35,0,1); wind=np.clip((t-s[4]+.2)/.5,0,1)*np.clip((s[5]-t)/.4,0,1)
for c in(0,1): amb[c]=(lp(nz[c],260)*.10+bp(nz[c],260,700)*.020*(1+.5*np.sin(2*np.pi*.13*t+c)))*w+bp(nz[c],250,1300)*.035*spr*(1+.3*np.sin(2*np.pi*3.1*t+c))+(bp(nz[c],90,900)*.10+bp(nz[c],900,4000)*.03)*burn*(1+.15*np.sin(2*np.pi*11*t))+bp(nz[c],180,600)*.025*wind
r2=np.random.default_rng(7)
for _ in range(150):                                        # bubbles, only in the water
    x=r2.uniform(0,END)
    if w[int(x*SR)]<.5: continue
    f=r2.uniform(350,900); tt=np.arange(int(.09*SR))/SR; put(fx,np.sin(2*np.pi*(f*tt+f*3.5*tt**2))*np.exp(-tt*38)*np.minimum(1,tt/.004),x,.018*r2.uniform(.3,1),r2.uniform(-.8,.8))
n=int(3.*SR); ir=np.stack([lp(rng.normal(size=n),4800)*np.exp(-np.arange(n)/SR*1.9) for _ in(0,1)]); ir/=np.sqrt((ir**2).sum(1,keepdims=True)); rev=np.stack([fftconvolve(wet[c],ir[c])[:N] for c in(0,1)])
vo,sr=sf.read('audio/vo.wav'); vo=resample_poly(vo,SR,sr); vo=np.pad(vo,(0,max(0,N-len(vo))))[:N]
vo=sosfilt(butter(2,70,'high',fs=SR,output='sos'),vo); vo=vo+.18*bp(vo,2500,6000,1); vo/=np.percentile(np.abs(vo[np.abs(vo)>.02]),95); vo=np.tanh(vo*.62)/np.tanh(1.)*.72
ve=fftconvolve(np.abs(vo),np.ones(int(.09*SR))/int(.09*SR),'same'); k=int(.35*SR); on=np.clip(fftconvolve(np.clip(ve/.05,0,1),np.hanning(k)/np.hanning(k).sum(),'same'),0,1); duck=1-.58*on
vr=np.stack([fftconvolve(vo,ir[c][:int(.9*SR)])[:N] for c in(0,1)])*.03
bed=(mus+rev*.6)*.80; mix=vo+vr+bed*duck+fx*(1-.4*on)+amb*(1-.4*on); mix*=np.clip(t/.4,0,1)*np.clip((END-t)/1.6,0,1)
pk=np.abs(mix).max(); rm=lambda x:20*np.log10(np.sqrt((x**2).mean())); print('peak',pk,'voice',rm(vo[on>.8]),'rest under voice',rm((mix-vo-vr)[:,on>.8]),'rest alone',rm(mix[:,on<.1]))
mix=np.tanh(mix/max(1,pk*.75))*.95; sf.write('audio/mix.wav',mix.T,SR,subtype='PCM_24')
