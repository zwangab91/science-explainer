# original score and sound design, synthesised from scratch and locked to the narration cues
import sys,json,numpy as np,soundfile as sf; from scipy.signal import fftconvolve,butter,sosfilt,resample_poly
SR=48000; J=json.load(open('audio/cues.json')); C={c[0]:c[1:] for c in J['cues']}; T=J['total']; N=int(T*SR); rng=np.random.default_rng(7)
A=lambda k:C[k][0]
B=lambda k:C[k][1]
mus=np.zeros((N,2)); fx=np.zeros((N,2)); dry=np.zeros((N,2))
hz=lambda m:440*2**((m-69)/12)
def lp(x,f,o=2): return sosfilt(butter(o,f,fs=SR,output='sos'),x,axis=0)
def bp(x,a,b,o=2): return sosfilt(butter(o,[a,b],'band',fs=SR,output='sos'),x,axis=0)
def add(buf,x,t,g=1.,pan=0.):
    i=int(t*SR)
    if i>=N: return
    if i<0: x=x[-i:];i=0
    x=x[:N-i]
    if x.ndim==1: x=np.stack([x*np.cos((pan+1)*np.pi/4),x*np.sin((pan+1)*np.pi/4)],1)*1.2
    buf[i:i+len(x)]+=x*g
def env(n,a,r): e=np.ones(n);a=int(a*SR);r=int(r*SR);a=min(a,n//2);r=min(r,n//2);e[:a]=np.sin(np.linspace(0,np.pi/2,a))**2;e[-r:]*=np.cos(np.linspace(0,np.pi/2,r))**2;return e
def pad(notes,t0,t1,g=.05,cut=900,a=2.5,r=3.):
    n=int((t1-t0+r)*SR);t=np.arange(n)/SR;o=np.zeros((n,2))
    for m in notes:
        for d,p in((-.05,-.7),(.04,.7),(.0,0)):
            f=hz(m+d)*(1+.0012*np.sin(2*np.pi*(.13+.05*p)*t+m)); ph=2*np.pi*np.cumsum(f)/SR+rng.uniform(0,6); x=sum(np.sin(k*ph)/k**1.6 for k in range(1,8)); o+=np.stack([x*(1-p)/2,x*(1+p)/2],1)
    o=lp(o,cut); o*=(.8+.2*np.sin(2*np.pi*.09*t+notes[0]))[:,None]*env(n,a,r)[:,None]; add(mus,o,t0,g/len(notes)**.6)
def bell(m,t,g=.1,pan=0,d=2.6,br=1.):
    n=int(d*2*SR);x=np.arange(n)/SR;f=hz(m); y=np.sin(2*np.pi*f*x+1.4*br*np.exp(-x*5)*np.sin(2*np.pi*f*2.0*x))*np.exp(-x*2.6/d)+.25*br*np.sin(2*np.pi*f*3.01*x)*np.exp(-x*8/d); y*=np.minimum(1,x/.004); add(mus,y,t,g,pan)
def sub_(t,g=.5,f0=70,f1=32,d=2.2): n=int(d*SR);x=np.arange(n)/SR;f=f1+(f0-f1)*np.exp(-x*7); add(dry,np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-x*2.2)*np.minimum(1,x/.005),t,g)
def riser(t0,t1,g=.12,lo=200,hi=5000,down=False):
    n=int((t1-t0)*SR);w=rng.normal(size=(n,2));o=np.zeros((n,2));K=24
    for k in range(K):
        u=(k+.5)/K; u=1-u if down else u; f=lo*(hi/lo)**u; b=bp(w,f*.75,min(f*1.35,20000)); e=np.interp(np.linspace(0,1,n),[(k-1)/K,(k+.5)/K,(k+2)/K],[0,1,0]); o+=b*e[:,None]
    o*=np.linspace(0,1,n)[:,None]**(1.6 if not down else 0)*(np.linspace(1,0,n)[:,None]**1.4 if down else 1)*env(n,.05,.12)[:,None]; add(fx,o,t0,g)
def tick(t,g,f,pan): n=int(.09*SR);x=np.arange(n)/SR;add(fx,np.sin(2*np.pi*f*x*(1+.4*np.exp(-x*90)))*np.exp(-x*70)*np.minimum(1,x/.001),t,g,pan)
def crowd(t0,t1,rate,g,flo=180,fhi=900,ramp=1.):
    t=t0
    while t<t1: t+=rng.exponential(1/rate); u=np.clip(min((t-t0)/ramp,(t1-t)/ramp),0,1); tick(t,g*u*rng.uniform(.2,1),np.exp(rng.uniform(np.log(flo),np.log(fhi))),rng.uniform(-.9,.9))
    n=int((t1-t0)*SR); w=lp(rng.normal(size=(n,2)),260); add(fx,w*env(n,ramp,ramp)[:,None],t0,g*1.1)
# --- score (D minor / F, ending in D major)
pad([38,50,57,62],0,A('zoom1')-.6,.075,700,.6); pad([38,45,57,60,64],A('zoom1')-.8,A('zoom2'),.07,900); pad([34,46,53,62,65],A('zoom2')-.3,A('zoom3'),.07,1000); pad([36,48,55,60,67],A('zoom3')-.4,A('you1')-.8,.065,1000)
pad([41,53,60,64,69],A('you1')-1,A('you2')+.2,.07,1200); pad([38,50,57,65,69],A('you2'),A('you2')+5.5,.065,1100); pad([34,46,58,62,69],A('you2')+5.4,A('liq1')-1,.065,1100)
q=A('liq1')
for ch,a,b in(([38,50,57,62],q+.8,A('liq3')),([34,46,53,62],A('liq3')-.2,A('liq4')),([36,43,55,64],A('liq4')-.2,A('liq5')),([41,53,60,69],A('liq5')-.3,A('liq6')+3.6),([38,50,57,65],A('liq6')+3.4,A('esc1'))): pad(ch,a,b,.06,800,1.2,2)
pad([34,46,53,60],A('esc1')-.3,A('esc2'),.06,800);pad([33,45,52,57,64],A('esc2')-.2,B('esc2')+2.4,.075,1100,3,.6)
pad([38,57,62,66,69,74],A('esc3')-.15,A('esc4')+2,.085,2200,.05,4); pad([43,55,62,66,71],A('esc4')+1.4,B('esc4')+.6,.055,1200)
pad([50,57,64,69],A('gas1')+.6,A('gas3')-.5,.045,900,3); pad([47,54,62,69],A('gas3')-.6,A('ice1')-.6,.045,900,2)
pad([43,55,62,67,71],A('ice1')-.3,A('ice2'),.06,1100);pad([40,52,59,67,71],A('ice2')-.2,A('ice3'),.06,1100);pad([45,57,61,64,69],A('ice3')-.3,A('ice4'),.06,1300);pad([38,50,57,62,66],A('ice4')-.3,A('out1')+.2,.06,1300)
pad([43,55,59,62,69],A('out1'),A('out2')+3.4,.075,1600);pad([45,57,61,64,71],A('out2')+3.2,A('out3'),.075,1700);pad([47,54,62,66,69],A('out3')-.2,A('out4')-.4,.075,1700);pad([43,55,62,66,71],A('out4')-.5,A('out4')+2.6,.08,1900);pad([38,50,57,62,66,69,74],A('out4')+2.4,T-3.0,.09,2000,1,3)
# motif: three notes = one molecule
def motif(t,tr=0,g=.11,s=.42): [bell(m+tr,t+i*s,g*(1-.12*i),(-.35,.0,.35)[i]) for i,m in enumerate((74,81,78))]
motif(A('hook3')+.1,0,.10); motif(A('you1')+.15,0,.13,.95); motif(A('esc3')-.15,0,.16,.14); motif(A('out4')+.1,0,.13,.6); motif(B('out4')+.4,-12,.10,.7)
for k in range(8): bell(62+[0,3,7,10,12,15,19,22][k],A('zoom1')-.2+k*1.7,.05,(-1)**k*.5,1.6)     # one note per decade of the zoom
t=q+1.2;i=0
while t<A('esc1')-1: bell([50,57,62,57,65,62,57,60][i%8]+(0 if i%16<8 else -2),t,.030+.012*(i%4==0),rng.uniform(-.6,.6),.5,.6); t+=.3;i+=1   # restless ostinato inside the liquid
t=A('ice3')-.6;i=0
while t<B('ice4')+.8: bell([74,78,81,86,81,78][i%6],t,.040,np.sin(i*np.pi/3)*.7,1.6,1.2); t+=.42;i+=1   # six-note ring for ice
for k,t in enumerate(np.arange(A('gas1')+.8,A('ice1')-1,2.35)): bell([86,81,88,78,83,90][k%6],t,.028,rng.uniform(-.8,.8),4)
# --- effects
crowd(3.9,A('hook3')-.35,55,.10); riser(3.0,3.95,.10); sub_(3.95,.55); sub_(A('hook3')-.3,.35)
riser(A('zoom1')-.6,31,.055,120,3000); n=int(5*SR);x=np.arange(n)/SR;add(fx,np.stack([np.sin(2*np.pi*110*x)*np.sin(2*np.pi*1.2*x)**2,np.sin(2*np.pi*110.7*x)*np.sin(2*np.pi*1.2*x+.6)**2],1)*env(n,2,2)[:,None],A('zoom2')+1,.05)
sub_(35.3,.35); crowd(34.5,A('you1')-.6,40,.045); sub_(A('you1')-.3,.30)
sub_(A('liq1')+1.55,.6); riser(A('liq1')+.4,A('liq1')+1.55,.12); crowd(A('liq1')+1.5,A('esc1')+1,60,.085); crowd(A('liq6'),A('esc1')-1,50,.05,300,1600,2); crowd(A('esc1'),A('esc3')-.4,50,.075,ramp=.3)
riser(B('esc2')+.2,A('esc3')-.2,.17,300,7000); sub_(A('esc3')-.2,.7,90,34,3)
hits=json.load(open('src/cfg.json')).get('hits',[]) 
for t in hits: sub_(t,.45,140,48,1.2); bell(57,t,.12,.2,1.2,2); bell(69,t+.01,.06,-.2,2,2)
riser(A('ice1')-1.7,A('ice1')-.2,.07,400,6000)
for t in(cfg_l for cfg_l in json.load(open('src/cfg.json')).get('lands',[])): sub_(t,.25,120,50,.8); bell(86,t,.07,.1,2,1.6)
riser(A('out1')+.6,A('out2')+3.2,.075,150,4500); sub_(A('out2')+3.3,.35)
for t in(A('out3')-.2,A('out3')+2.55,A('out3')+4.95,A('out4')-.4): sub_(t,.22,80,40,1)
n=N;w=bp(rng.normal(size=(n,2)),300,2600);room=np.interp(np.arange(n)/SR,[0,3.8,4,A('hook3')-.4,A('hook3'),A('zoom1')+1,A('zoom1')+4,A('out2')+3,A('out2')+5,A('out3')-.5,A('out3'),A('out4')+3,A('out4')+5,T-2,T],[1,1,0,0,1,1,0,0,1,1,0,0,1,1,0]);fx+=w*room[:,None]*.006
# reverb
L=int(4.2*SR);ir=rng.normal(size=(L,2))*np.exp(-np.arange(L)/SR*1.75)[:,None];ir=lp(ir,5200);ir[:int(.012*SR)]=0;ir/=np.sqrt((ir**2).sum(0))
wet=np.stack([fftconvolve((mus*.8+fx*.35+dry*.08)[:,k],ir[:,k])[:N] for k in(0,1)],1)
M=mus*.75+fx*.8+dry*.55+wet*.55
v,sr=sf.read('audio/voice_%s.wav'%(sys.argv[1] if len(sys.argv)>1 else 'af_heart')); v=resample_poly(v,2,1); V=np.zeros(N);V[:min(N,len(v))]=v[:N]
hp=butter(2,75,'high',fs=SR,output='sos');V=sosfilt(hp,V); V=V+.18*bp(V,2500,6500); e=np.sqrt(np.maximum(lp(V**2,12),0)+1e-9); V=V*(np.maximum(e,.03)/.12)**-.25; V*=.115/np.sqrt((V[e>.02]**2).mean()); V=np.where(np.abs(V)>.45,np.sign(V)*(.45+.35*np.tanh((np.abs(V)-.45)/.35)),V); e=np.sqrt(np.maximum(lp(V**2,12),0)+1e-9)
duck=np.clip(lp((e>.02).astype(float),2.2),0,1); 
M/=np.sqrt((M[int(5*SR):]**2).mean())/.060
M*=(1-.66*duck)[:,None]
rv=np.stack([fftconvolve(V,ir[:,k]*np.exp(-np.arange(L)/SR*3))[:N] for k in(0,1)],1)
out=M+V[:,None]+rv*.035; f=int(2.4*SR);out[-f:]*=np.cos(np.linspace(0,np.pi/2,f))[:,None]**2; out=np.tanh(out*1.0)
sf.write('audio/mix_raw.wav',out,SR); print('voice rms',np.sqrt((V[e>.02]**2).mean()),'music under voice',np.sqrt((M[e>.02]**2).mean()))
