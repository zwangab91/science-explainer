# Music, effects and voice, all calculated: python music.py  (run inside src/). Writes audio/mix.wav
import json,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve,resample_poly
SR=48000;C=json.load(open('cues.json'));D=C['dur'];N=int(D*SR);rg=np.random.default_rng(7)
q={(c['id'],c['i']):c for c in C['cues']};a_=lambda i,k=0:q[i,k]['t0'];z_=lambda i,k=0:q[i,k]['t1']
vo,_=sf.read('audio/vo.wav');vo=resample_poly(vo,2,1);vo=np.pad(vo,(0,max(0,N-len(vo))))[:N]
f=lambda m:440*2**((m-69)/12)
lp=lambda x,c,o=2:sosfilt(butter(o,c,fs=SR,output='sos'),x,axis=0);hp=lambda x,c,o=2:sosfilt(butter(o,c,'high',fs=SR,output='sos'),x,axis=0)
dry=np.zeros((N,2));wet=np.zeros((N,2))
def put(x,t,g=1,pan=0,w=.4):
    i=int(t*SR)
    if i>=N or i<0:return
    x=x[:N-i];s=np.stack([x*np.sqrt((1-pan)/2),x*np.sqrt((1+pan)/2)],1)*g*1.41;dry[i:i+len(x)]+=s*(1-w*.5);wet[i:i+len(x)]+=s*w
def piano(m,d=4,b=1):
    t=np.arange(int(d*SR))/SR;y=0
    for k in range(1,9):
        fr=f(m)*k*np.sqrt(1+.0004*k*k)
        if fr<16000:y=y+np.sin(2*np.pi*fr*t+k)*(b*.5)**(k-1)/k**.6*np.exp(-t*(1.0+.55*k)*(f(m)/300)**.4)
    return y*np.minimum(1,t/.006)*np.minimum(1,(d-t)/.3)
def bell(m,d=2.5):
    t=np.arange(int(d*SR))/SR;return sum(a*np.sin(2*np.pi*f(m)*r*t)*np.exp(-t*k) for r,a,k in[(1,1,2.2),(2.76,.35,5),(5.4,.12,9),(2,.3,3)])*np.minimum(1,t/.003)
def pad(ms,d):
    t=np.arange(int((d+3)*SR))/SR;L=np.zeros((len(t),2))
    for m in ms:
        for k,(dt,c) in enumerate([(-.07,0),(.06,1),(0,0),(.02,1)]):
            fr=f(m+dt);ph=rg.random()*6;L[:,c]+=sum(np.sin(2*np.pi*fr*h*t+ph*h)/h**1.6 for h in range(1,7))*(1+.15*np.sin(2*np.pi*(.11+.03*k)*t+ph))
    return L*(np.minimum(1,t/2)*np.clip((d+3-t)/3,0,1))[:,None]/len(ms)
def noise(d,lo,hi):return sosfilt(butter(2,[lo,hi],'band',fs=SR,output='sos'),rg.standard_normal(int(d*SR)))
def whoosh(t,g=.13,d=1.8,lo=150,hi=1800):
    n=noise(d,lo,hi);k=np.linspace(0,1,len(n));put(n*np.sin(np.pi*k**.7)**2,t,g,0,.5)
def boom(t,g=.3):
    x=np.arange(int(2.2*SR))/SR;put(np.sin(2*np.pi*(38*x+10*(1-np.exp(-x*14))))*np.exp(-x*2.2)*np.minimum(1,x/.004),t,g,0,.3)
# B minor; opens to D major at the answer
Ch={'Bm':[35,54,59,62,66],'G':[31,55,59,62,66],'D':[38,54,57,62,69],'A':[33,57,61,64,69],'Em':[40,55,59,64,67],'F#m':[42,54,57,61,66],'Gmaj':[31,54,59,62,69]}
S=[(0,a_('b1')-.9,['Bm','G','Bm'],.55,0),(a_('b1')-.9,a_('b2')-.4,['Em','G'],.8,2),(a_('b2')-.4,a_('b4',1)-.2,['Bm','F#m','G','Em'],.55,1),(a_('b4',1)-.2,a_('m1')-.45,['A'],.5,0),
(a_('m1')-.45,a_('m2')-.4,['D','A','G'],.95,1),(a_('m2')-.4,a_('m3')-.4,['Em','G'],.6,1),(a_('m3')-.4,a_('m5')-.2,['Bm','G','Em','F#m'],.75,2),(a_('m5')-.2,a_('m6')-.1,['F#m'],.5,3),(a_('m6')+.05,a_('w1')-.4,['G','A','Bm'],.95,0),
(a_('w1')-.4,a_('w3')-.3,['Bm','G','Em'],.6,1),(a_('w3')-.3,a_('w5')-.3,['Em','F#m','G','A'],.75,2),(a_('w5')-.3,a_('r1')-.4,['Bm','G'],.6,0),(a_('r1')-.4,a_('r2')-.4,['Em','F#m'],.6,2),(a_('r2')-.4,a_('r4')-.4,['G','A','D'],.95,2),(a_('r4')-.4,a_('e1')-.5,['Bm','G'],.8,1),(a_('e1')-.5,a_('e2')-.4,['G','A'],.75,1),(a_('e2')-.4,z_('e2')+.62,['F#m'],.4,0),(z_('e2')+.62,D,['G','A','D'],.9,0)]
for a,b,ch,g,arp in S:
    d=(b-a)/len(ch)
    for i,c in enumerate(ch):
        t0=a+i*d;v=Ch[c];p=lp(pad(v[1:],d),650+950*g);j=int(t0*SR);n=min(len(p),N-j);wet[j:j+n]+=p[:n]*.055*g;dry[j:j+n]+=p[:n]*.04*g
        x=np.arange(int((d+1)*SR))/SR;put((np.sin(2*np.pi*f(v[0])*x)+.35*np.sin(4*np.pi*f(v[0])*x))*np.minimum(1,x/.8)*np.clip((d+1-x)/1.5,0,1),t0,.075*g,0,.1)
        if arp in(1,2):
            st=.6 if arp==1 else .4;pat=[1,3,2,4,3,2,4,3]
            for k in range(int(d/st)):
                if arp==1 and k%4==3:continue
                put(piano(v[pat[k%8]]+12*(k%8==5),3,.8),t0+k*st,(.046 if arp==1 else .032)*(1+.3*(k%4==0)),.5*np.sin(k*1.1),.6)
        elif arp==3:
            for k in range(int(d/.3)):put(piano(v[1]-12+(k%2)*12,1,.7),t0+k*.3,.02+.04*k/(d/.3),0,.4)
        else:put(piano(v[2]+12,5,.7),t0+.05,.06,-.2,.8);put(piano(v[4]+12,5,.7),t0+d*.5,.045,.25,.8)
for m,k in[(59,0),(66,.16),(71,.32),(73,.5)]:put(piano(m,6,.9),.45+k,.1,0,.8)
# muons: a small glassy ping with a falling air sound
def muon(t,g=1,pan=0,m=83):
    n=noise(.3,2500,9000);k=np.linspace(0,1,len(n));put(n*k**3,t-.29,.05*g,pan,.4);put(bell(m,2.2),t,.06*g,pan,.7)
for i,t in enumerate([6.35,7.5,8.25,9.6,10.75,11.35,12.7,14.05,15.6,16.35,17.7,19.1]):muon(t,.75,(-.3,.3)[i%2],[83,86,78,85][i%4])
b=a_('b4',1)
for i,x in enumerate([.05,.62,1.0,1.75,2.2]):muon(b+x,.7,(-.3,.3)[i%2],[83,86,78,85][i%4])
whoosh(.1,.1,3);boom(a_('b1',1)+3.35,.35);whoosh(a_('b1',1)+3.0,.16,3.4,300,5000);put(bell(78,3),a_('b2',2)+.35,.1,0,.7);whoosh(a_('b2',2)+.3,.08,1.2,500,4000)
put(bell(71,2),z_('b3')-1.4,.07,0,.6);boom(a_('m1',1),.2)
for L in(2.35,1.15,3.2):put(bell(76,1.6),a_('m2')+.1+L,.06,0,.6)
r0=a_('m2',1)+1.0
for k in(1,2,3):put(bell(85-3*k,2),r0+1.7*k,.07,.2,.6)
t0,t1=a_('m3',1)+.1,z_('m3',1)-.2
for k in range(40):put(bell(90,.25),t0+(t1-t0)*k/40,.012,.4,.3)
f0,f1=a_('m4')+2.3,z_('m4',1)+.15;whoosh(f0,.1,f1-f0+.6,200,2500)
for k in(1,2,3,4):put(bell(82-3*k,2),f0+(f1-f0)*k*1.523/6.39,.075,.3,.6)
whoosh(a_('m5')+.1,.07,2.2);whoosh(z_('m5')-1.0,.2,2.5,250,5000);boom(a_('m6')-.05,.42)
for i,m in enumerate([74,78,81,86]):put(bell(m,4),a_('m6')+.0+i*.07,.05,0,.8)
# clock ticks (light clock)
tk=lambda t,g=1,p=0,m=88:put(bell(m,.5),t,.05*g,p,.35)
s=a_('w1',1)+.7;k=1
while s+.62*k<a_('w2')-.3:tk(s+.62*k,.8,(-.3,.3)[k%2]);k+=1
s=a_('w4')-.15
for k in range(1,11):tk(s+2.35*k/10.2,.8,-.5)
tk(s+2.35,1.6,.5,81);whoosh(a_('w3',1)+.1,.12,3.8,150,1500)
x=np.arange(int(1.6*SR))/SR;put((np.sin(2*np.pi*185*x)+np.sin(2*np.pi*196*x))*np.sin(np.pi*x/1.6)**2,a_('w5',1)+.2,.05,0,.5)
whoosh(a_('r1'),.1,2.5,600,6000);whoosh(a_('r2',1),.16,4,300,5000);whoosh(a_('r2',2)+.1,.14,3,120,900);boom(z_('r2',2)+.3,.3);whoosh(a_('r3',1)-.6,.16,2,500,6000)
put(bell(78,3),z_('r4',2)-.25,.08,-.4,.7);put(bell(83,3),z_('r4',2)-.25,.08,.4,.7)
h=z_('e2')+.62;muon(h,1.5,0,83);put(bell(71,5),h,.08,0,.9);whoosh(a_('e3')+1.4,.1,4)
ir=rg.standard_normal((int(3.2*SR),2))*np.exp(-np.arange(int(3.2*SR))/SR*2.1)[:,None];ir=lp(hp(ir,180),5200);ir/=np.sqrt((ir**2).sum(0))
mus=dry+.9*np.stack([fftconvolve(wet[:,c],ir[:,c])[:N] for c in(0,1)],1)
env=np.sqrt(np.maximum(lp((vo**2)[:,None],4,1)[:,0],0));env/=np.percentile(env,95);mus*=(1-.5*np.clip(env*1.6,0,1))[:,None]
v=hp(vo[:,None],75)[:,0];v=v+.18*hp(v[:,None],3500)[:,0];v/=np.sqrt((v[np.abs(v)>.01]**2).mean());v*=.125
mus*=.038/np.sqrt((mus**2).mean());mus=np.tanh(mus*2.2)/2.2
fade=np.clip((D-np.arange(N)/SR)/2.0,0,1)
mix=mus*fade[:,None]+v[:,None]+.04*np.stack([fftconvolve(v,ir[:,c])[:N] for c in(0,1)],1)
sf.write('audio/mix.wav',np.tanh(mix*1.05)/1.05,SR,subtype='PCM_24');print(D,abs(mix).max())
