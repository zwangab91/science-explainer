"""Voice + synthesized music + taps, mixed to audio/mix.wav. No recordings or samples besides the voice."""
import numpy as np, soundfile as sf, sys, os
from scipy.signal import resample_poly, butter, sosfilt, fftconvolve
sys.argv=[sys.argv[0]]
from times import *
import film as F
SR=48000; N=int((END+.05)*SR); r=np.random.default_rng(5); mus=np.zeros((N,2)); fx=np.zeros((N,2)); voc=np.zeros(N)
def put(b,x,t,g=1,p=0):
    i=int(t*SR)
    if i<0 or i>=N: return
    x=x[:N-i]; b[i:i+len(x),0]+=x*g*np.sqrt((1-p)/2); b[i:i+len(x),1]+=x*g*np.sqrt((1+p)/2)
hz=lambda m:440*2**((m-69)/12)
def lp(x,f,o=2): return sosfilt(butter(o,f,"low",fs=SR,output="sos"),x)
def hp(x,f,o=2): return sosfilt(butter(o,f,"high",fs=SR,output="sos"),x)
def marimba(m,d=1.3):
    t=np.arange(int(d*SR))/SR; f=hz(m); return (np.sin(2*np.pi*f*t)*np.exp(-t*4.2)+.32*np.sin(2*np.pi*f*3.93*t)*np.exp(-t*13)+.10*np.sin(2*np.pi*f*9.2*t)*np.exp(-t*34))*np.minimum(1,t/.003)
def kal(m,d=2.):
    t=np.arange(int(d*SR))/SR; f=hz(m); return (np.sin(2*np.pi*f*t)*np.exp(-t*2.8)+.22*np.sin(2*np.pi*f*2.0*t)*np.exp(-t*4)+.12*np.sin(2*np.pi*f*5.4*t)*np.exp(-t*22))*np.minimum(1,t/.002)
def bass(m,d=1.1):
    t=np.arange(int(d*SR))/SR; f=hz(m); x=sum(np.sin(2*np.pi*f*k*t)/k**1.5*np.exp(-t*(2.4+k*1.3)) for k in range(1,7)); return x*np.minimum(1,t/.006)
def pad(ms,d):
    n=int((d+1.2)*SR); t=np.arange(n)/SR; x=np.zeros(n)
    for m in ms:
        for c in(-.06,.05): 
            f=hz(m+c); x+=sum(np.sin(2*np.pi*f*k*t+r.random()*6)/k**1.9 for k in range(1,6))
    return lp(x,1500)*np.minimum(1,t/.9)*np.minimum(1,(d+1.2-t)/1.2)/len(ms)
BEAT=.60; CH=dict(C=(48,[60,64,67,71]),Am=(45,[57,60,64,67]),F=(41,[57,60,65,69]),G=(43,[55,59,62,67]),Em=(40,[55,59,64,67]),Dm=(38,[57,62,65,69]),E=(40,[56,59,64,68]),Bb=(46,[58,62,65,70]))
SEC=[(0,T["b1"]-.5,["C","Am","F","G"],.9,1),(T["b1"]-.5,T["c1"]-.4,None,0,0),(T["c1"]-.4,T["d1"]-.4,["Am","F","C","G"],.7,1),(T["d1"]-.4,T["e1"]-.4,["Dm","G","C","Am"],.9,1),(T["e1"]-.4,T["f1"]-.4,["C","Em","F","G"],1.1,2),(T["f1"]-.4,T["g1"]-.4,["Am","Dm","E","Am"],.62,0),(T["g1"]-.4,T["h1"]-.4,["Am","F","Dm","E"],.8,1),(T["h1"]-.4,END,["C","Am","F","G"],.95,1)]
for a,b,ch,g,rh in SEC:
    if ch is None: continue
    k=0; t=a+(.25 if a==0 else 0)
    while t<b-.3:
        c=CH[ch[(k//1)%4]] if t<END-3.2 else CH["C"]; d=min(3*BEAT,b-t+.4); put(mus,pad([m-0 for m in c[1]],d),t,.085*g)
        put(mus,bass(c[0]),t,.20*g)
        pat=[(0,0),(.5,2),(1,1),(1.5,3),(2,2),(2.5,1)] if rh else [(0,0),(1,2),(2,1)]
        for q,n in pat:
            u=t+q*BEAT
            if u<b-.15: put(mus,marimba(c[1][n]+(12 if (k%4==3 and q>=2) else 0)),u+r.normal()*.006,.105*g*(1 if q%1==0 else .7),.35*np.sin(k+q*2))
        if rh and k%2==0: put(mus,kal(c[1][(k//2)%4]+24),t+BEAT*2,.045*g,-.4)
        if rh==2:
            for q in(1,2): x=hp(r.normal(size=int(.05*SR)),6500)*np.exp(-np.arange(int(.05*SR))/SR*90); put(mus,x,t+q*BEAT,.018*g,.2)
        k+=1; t+=3*BEAT
# endless staircase: Shepard's ever-rising notes, one note a step, silent when the camera walks round
a,b=T["b1"]-.4,T["c1"]-.5; turn=T["b6"]+2.6; i=0; t=a
while t<turn:
    fast=T["b5"]-.3<t<T["b6"]-.3; st=.2 if fast else .4; n=i%12
    for o in range(1,9):
        m=12*o+n+4; w=np.exp(-((m-66)/15.)**2); put(mus,kal(m,1.2),t,.15*w,.3*np.sin(i*.8+o))
    if i%6==0: put(mus,pad([52+n%12,64+n%12],1.8),t,.05)
    i+=1; t+=st
t=np.arange(int((b-turn+1)*SR))/SR; put(mus,lp(sum(np.sin(2*np.pi*hz(m)*2**(-.35*np.minimum(t/6,1)/1)*t) for m in(45,52,57,63)),900)*np.minimum(1,t/1.2)*np.minimum(1,np.maximum(0,(b-turn+1-t)))/4,turn,.13)
# ---------- small sounds
def tap(p=1.,g=1.):
    t=np.arange(int(.14*SR))/SR; f=r.uniform(620,820)*p; return g*(np.sin(2*np.pi*f*t)*np.exp(-t*55)+.6*np.sin(2*np.pi*f*2.7*t)*np.exp(-t*90)+.5*lp(r.normal(size=len(t)),3000)*np.exp(-t*160))
def plate_(): t=np.arange(int(.5*SR))/SR; return np.sin(2*np.pi*170*t)*np.exp(-t*28)+.25*np.sin(2*np.pi*2350*t)*np.exp(-t*16)+.15*np.sin(2*np.pi*3710*t)*np.exp(-t*20)
def ding(m=84): return kal(m,1.8)+.6*kal(m+7,1.8)
def slide(d=.6): t=np.arange(int(d*SR))/SR; x=lp(hp(r.normal(size=len(t)),250),1500); return x*np.sin(np.pi*t/d)**1.5
def pop(): t=np.arange(int(.12*SR))/SR; return np.sin(2*np.pi*(300*t+1900*t*t))*np.exp(-t*30)
def clunk(): t=np.arange(int(.25*SR))/SR; return np.sin(2*np.pi*210*t)*np.exp(-t*30)+.7*np.sin(2*np.pi*480*t)*np.exp(-t*50)+.4*lp(r.normal(size=len(t)),2500)*np.exp(-t*90)
def hopsnd(t,n=1,d=.34,g=.10,p=0):
    for k in range(n): put(fx,tap(),t+d*(k+1),g,p)
A={k:T[k] for k in T}
for k,t,n in(("ana",A["a3"]+.75,1),("ben",A["a3"]+.95,2),("cleo",A["a3"]+.85,3),("ben",A["a4"]+.7,3),("cleo",A["a4"]+.9,3),("ana",A["a5"],1),("ben",A["a5"]+.15,1),("cleo",A["a5"]+.1,1),("ben",A["a7"]-.15,1),("cleo",A["a7"]-.05,1),("ana",A["a8"]+.35,2),("ben",A["a8"]+.45,1),("cleo",A["a8"]+.55,2)): hopsnd(t,n,p=dict(ana=-.4,ben=0,cleo=.4)[k])
for t in(A["a3"]-.5,A["a4"]-.45,A["a5"]-.05,A["a6"]-.3,A["a8"]+.15,A["h5"]-.3): put(fx,slide(.7),t,.10)
for t,m in((A["a3"]+1.75,84),(A["a4"]+1.75,86),(A["a7"]+.45,79)): put(fx,ding(m),t,.055); put(fx,plate_(),t+.36,.11)
for i in range(3): put(fx,ding(76+4*i),A["a8"]+1.25+.55*i,.04)
for s0,i0,n,d in((A["b2"]+.05,0,4,1.75),(A["b3"]+.05,4,5,1.75),(A["b4"]+.05,9,5,2.0)):
    for k in range(n): put(fx,tap(1+.03*(i0+k)),s0+d*(k+.88)/n,.09,.3)
for j in range(9): put(fx,plate_(),A["c2"]+1.45+(j%3)*.75+.45,.05,(j//3-1)*.6)
for a_,b_,who,t0,t1 in(("pizza","sushi",(0,2),A["c3"],2.2),("s","t",(0,1),A["c4"],1.1),("t","p",(1,2),A["c5"],1.1)):
    for k in who: put(fx,tap(),t0+t1+.12*k+.36,.11,(k-1)*.6)
    put(fx,ding(81),t0+t1,.035)
for n,(a_,b_,c_,l) in enumerate(F.RUN):
    t0=T[l]; e=.95 if n else .75; put(fx,slide(.6),(T["d2"]+.2 if n==0 else t0-.45),.10); put(fx,slide(.6),t0+e,.10,-.2); put(fx,slide(.6),t0+e+1.,.10,.3); put(fx,plate_(),t0+e+1.75+.32,.12,.5); put(fx,ding(79+2*n),t0+e+1.75,.05,.4)
for i in range(55): put(fx,tap(r.uniform(.8,1.3)),T["e1"]+.5+.030*((i*29)%55)+.42,.05,r.uniform(-.7,.7))
K,seq,duel,dend=F.plan()
for j in range(2,len(K)+1):
    a0,P0=K[j-1]; Pq=K[j-2][1]
    for i in range(55):
        d=np.hypot(*(np.array(P0[i])-Pq[i]))
        if d>1e-6: 
            for k in range(int(np.ceil(d/1.6))): put(fx,tap(r.uniform(.8,1.3)),a0+.010*((i*17)%23)+.17*(k+1),.016,np.clip(P0[i][0]/7,-.8,.8))
for t,m in((T["e3"]+1.15,79),(T["e4"]+1.55,81),(seq[-1][0]+.35,83),(T["e6"]+1.7,84),(dend+.05,86)): put(fx,ding(m),t,.055)
for i in range(5): put(fx,ding(76+[0,2,4,7,9][i]),T["e8"]+.3+.42*i,.045,(i-2)*.3)
for t,i,on in F.tile_events():
    if on: put(fx,clunk(),t+.60,.16,(i-1.5)*.35)
    else: put(fx,pop(),t,.15,(i-1.5)*.35); put(fx,clunk(),t+.60,.12,(i-1.5)*.35)
for i in range(3): put(fx,tap(),T["f3"]+1.86+.08*i,.10,(-.5,-.3,.3)[i])
put(fx,ding(74),T["g2"]+3.9,.08); put(fx,ding(81),T["g2"]+4.05,.05)
for t,p in((T["g4"]+.3,-.3),(T["g4"]+2.,.3),(T["g4"]+3.6,0),(T["g5"]+.7,0)): put(fx,tap(.7,1.2),t+.42,.14,p); put(fx,ding(76),t,.035,p)
for d,n in((2.2,1),(2.3,2),(2.4,2)): hopsnd(T["h1"]+d,n)
put(fx,plate_(),T["h1"]+3.66,.10); put(fx,plate_(),T["h1"]+4.55+1.9+.42,.10)
t=T["h3"]+.2
while t<T["h5"]-.5: 
    for i in range(3): put(fx,tap(1+.1*i),t+.42,.045,(i-1)*.5)
    t+=.42
for i in range(3):
    put(fx,tap(),T["h5"]-.45+.06*i+.62,.09,(i-1)*.4)
    for k in(1,2): put(fx,tap(),T["h5"]+1.45+.1*i+.4*k,.09,(i-1)*.4)
put(fx,ding(84),T["h5"]+3.2,.05)
# ---------- voice, room, mix
for id,g,x in L: y,s=sf.read(f"{R}/audio/lines/{id}.wav"); y=resample_poly(y,SR,s); i=int(T[id]*SR); voc[i:i+len(y)]+=y[:N-i]
voc=hp(voc,75); voc*=.13/np.sqrt(np.mean(voc[np.abs(voc)>.02]**2))
ir=r.normal(size=(int(1.6*SR),2))*np.exp(-np.arange(int(1.6*SR))/SR*4.2)[:,None]; ir=np.stack([lp(ir[:,i],4200) for i in(0,1)],1); ir/=np.sqrt((ir**2).sum(0))
wet=lambda b:np.stack([fftconvolve(b[:,i],ir[:,i])[:N] for i in(0,1)],1)
mus=mus+.35*wet(mus); fx=fx+.22*wet(fx)
env=np.sqrt(np.maximum(lp(voc**2,4,1),0)); duck=1-.50*np.clip(env/.07,0,1); mus*=duck[:,None]
fo=np.minimum(1,np.maximum(0,(END-np.arange(N)/SR)/1.6))[:,None]
mix=(voc[:,None]+mus*.80+fx*.95)*fo; 
if __name__=="__main__":
    sf.write(R+"/work/voice.wav",voc,SR); sf.write(R+"/work/pre.wav",mix*.8/np.abs(mix).max(),SR,subtype="PCM_24")
    os.system(f"ffmpeg -y -loglevel error -i {R!r}/work/pre.wav -af 'loudnorm=I=-14.5:TP=-1.8:LRA=11:linear=false,aresample=48000' -c:a pcm_s24le {R!r}/audio/mix.wav && ffmpeg -hide_banner -i {R!r}/audio/mix.wav -af ebur128=peak=true -f null - 2>&1 | tail -14")
