import numpy as np, json, soundfile as sf
from scipy.signal import butter,sosfilt,sosfiltfilt,fftconvolve,resample_poly,hilbert
from scipy.ndimage import uniform_filter1d as uf
SR=48000; TL={e['id']:(e['t0'],e['t1']) for e in json.load(open('tl.json'))}
t0=lambda i:TL[i][0]; t1=lambda i:TL[i][1]
END=t1('i5')+4.4; N=int(END*SR); T=np.arange(N)/SR; rng=np.random.default_rng(1)
TM=t1('e4e')+.95
ss=lambda a,b,x:(lambda q:q*q*(3-2*q))(np.clip((x-a)/(b-a),0,1))
def flt(x,f,k,o=2): return sosfilt(butter(o,f,k,fs=SR,output='sos'),x,axis=0)
def env(P): return np.interp(T,[p[0] for p in P],[p[1] for p in P])
def put(bus,x,t,g=1,pan=0):
    i=int(t*SR); 
    if x.ndim==1: x=np.stack([x*np.cos((pan+1)*np.pi/4),x*np.sin((pan+1)*np.pi/4)],1)*1.414
    if i<0: x=x[-i:]; i=0
    n=min(len(x),N-i)
    if n>0: bus[i:i+n]+=x[:n]*g
def verb(x,sec=3.5,pre=.02,lp=5000,seed=0):
    r=np.random.default_rng(seed); n=int(sec*SR); e=np.exp(-np.arange(n)/SR*6.9/sec); ir=r.standard_normal((n,2))*e[:,None]; ir=flt(flt(ir,lp,'low',1),180,'high',1); ir/=np.sqrt((ir**2).sum(0)); 
    y=np.stack([fftconvolve(x[:,c],ir[:,c])[:len(x)] for c in(0,1)],1); return np.roll(y,int(pre*SR),0)
hz=lambda m:440*2**((m-69)/12)
# ---- voice ----
vo=np.zeros((N,2))
for i in TL:
    a,sr=sf.read(f'/tmp/gw/vo/{i}.wav'); a=resample_poly(a,2,1); a[-400:]*=np.linspace(1,0,400); put(vo,a,t0(i))
vo=flt(vo,75,'high'); vo+= .22*flt(vo,3200,'high',1) - .10*(flt(vo,420,'low',1)-flt(vo,220,'low',1))
e=np.sqrt(1e-12+uf((vo**2).mean(1),960)); g=np.minimum(1,(np.maximum(e,1e-5)/.10)**-.35); g=uf(g,1200); vo*=g[:,None]
vo/=np.sqrt((vo[np.abs(vo[:,0])>.01]**2).mean()); vo*=.125
vo+=verb(vo,1.3,.015,4500,3)*.055
act=uf((np.abs(vo[:,0])>.012).astype(float),int(.35*SR)); duck=1-.45*np.clip(act*2.5,0,1); duck=uf(duck,int(.25*SR))
# ---- pads ----
pad=np.zeros((N,2)); 
def padnote(m,t,d,g,br=1.0,at=1.8,rl=2.6):
    n=int((d+rl)*SR); q=np.arange(n)/SR; e=ss(0,at,q)*(1-ss(d,d+rl,q)); o=np.zeros((n,2)); f=hz(m)
    for k,dt in enumerate((-.0035,-.0012,.0015,.0038)):
        ph=2*np.pi*f*(1+dt)*q+rng.random()*6; w=sum(np.sin(h*ph)/h**(1.9/br) for h in range(1,7) if f*h<7000); p=(k-1.5)/2; o+=np.stack([w*(1-p)*.5,w*(1+p)*.5],1)
    put(pad,o*e[:,None]*(1+.12*np.sin(q*2*np.pi*.17+m))[:,None],t,g*.030)
C={'Dm':(38,50,57,60,65,69),'Bb':(34,46,53,57,62,65),'F':(41,48,53,57,60,64),'C':(36,48,55,60,64,67),'Gm':(43,50,55,58,62,65),'Am':(33,45,52,57,60,64),'Dsus':(38,50,55,57,62,64),'D':(38,50,57,62,66,69)}
def chords(seq,t,d,g,br=1.0,up=0):
    for i,c in enumerate(seq):
        for j,m in enumerate(C[c]): padnote(m+(up if j>1 else 0),t+i*d,d,g*(1.25 if j==0 else .75),br)
    return t+len(seq)*d
chords(['Dm'],2.2,8.3,.75,.8); chords(['Bb','Dm'],10.6,5.0,.85,.85); chords(['Gm'],20.8,5.2,.7,.8)
tt=t1('a5')+.1; chords(['D'],tt,2.8,1.5,1.25)
def span(ids,a,b,g,br=1.0,up=0): chords(ids,a,(b-a)/len(ids),g,br,up)
span(['Bb','F','C','Dm','Bb'],t0('b1')-.3,t0('c1')-.4,.95,.95)
span(['F','C','Dm','Bb','F'],t0('c1')-.4,t0('d1')-.5,.9,1.0)
span(['Gm','Bb','Am'],t0('d1')-.5,t0('d4')-.4,.75,.85)
span(['Dm','Dm','Bb'],t0('d4')-.4,t0('e2')-.3,1.0,.9)
span(['Gm','Bb','Am','Am'],t0('e2')-.3,TM-.3,1.0,1.05)
span(['Bb','F'],t0('e5')-.4,t0('f1')-.5,.85,1.0,12)
span(['Dm','C'],t0('f1')-.5,t0('g1')-.3,.85,.95)
span(['Bb','F','C','Gm','Am'],t0('g1')-.3,t0('h1')-.3,.8,.95)
span(['Dm','Bb'],t0('h1')-.3,t0('h3a')-.4,.9,1.0)
span(['Gm','Dm'],t0('h3a')-.4,t0('h4')-.2,.7,.9)
span(['Dm','Gm','F'],t0('i1')-.2,t0('i3')-.4,.95,1.0)
span(['Bb','F','C','Bb'],t0('i3')-.4,t0('i5')-.2,1.05,1.05)
span(['F','D'],t0('i5')-.2,END-2.5,1.15,1.1)
pad=flt(pad,3800,'low',1)
# ---- plucks (soft piano-ish) ----
pl=np.zeros((N,2))
def pluck(m,t,g=1,pan=0,dec=1.6):
    n=int(dec*2.2*SR); q=np.arange(n)/SR; f=hz(m); w=sum(np.sin(2*np.pi*f*h*np.sqrt(1+.0004*h*h)*q)*np.exp(-q*(1.6+.9*h)/dec)/h**1.5 for h in range(1,8) if f*h<12000); w*=np.minimum(1,q/.004); put(pl,w,t,g*.075,pan)
def arp(ids,a,b,step,g,pat=(1,3,4,5,4,3),up=12):
    d=(b-a)/len(ids); k=0; t=a
    while t<b-.05:
        c=C[ids[min(len(ids)-1,int((t-a)/d))]]; pluck(c[pat[k%len(pat)]]+up,t,g*(1 if k%len(pat)==0 else .65),.5*np.sin(k*1.3)); k+=1; t+=step
arp(['Bb','F','C','Dm','Bb'],t0('b1')-.3,t0('c1')-.4,.80,.6,(1,3,5,4))
arp(['F','C','Dm','Bb','F'],t0('c1')-.4,t0('d1')-.5,.46,.55)
arp(['Bb','F','C','Gm','Am'],t0('g1')-.3,t0('h1')-.3,.42,.45,(2,4,3,5,4,3,5,2))
arp(['Dm','C'],t0('f1')-.5,t0('g1')-.3,.5,.45)
arp(['Bb','F','C','Bb'],t0('i3')-.4,t0('i5')-.2,.52,.7); arp(['F'],t0('i5')-.2,t1('i5')+1.0,.78,.6,(1,3,5,4))
for k,m in enumerate((62,66,69,74,78)): pluck(m,tt+.1+k*.14,1.0,(k-2)*.3,2.6); pluck(m,t1('i5')+1.5+k*.22,.8,(k-2)*.3,2.8)
for i in range(3): pluck((74,69,65)[i],t0('d3')+3.7+i*.9,.6,0,2.4)
# ---- fx ----
fx=np.zeros((N,2))
def boom(t,g=1,f0=62,d=3.2):
    n=int(d*1.6*SR); q=np.arange(n)/SR; w=np.sin(2*np.pi*(f0*.45*q+f0*.55*(1-np.exp(-q*7))/7))*np.exp(-q*2.6/d*1.6); w+=.25*flt(rng.standard_normal(n),260,'low')*np.exp(-q*5)*3; w*=np.minimum(1,q/.004); put(fx,np.tanh(w*1.3),t,g*.42)
def whoosh(t,d,g=1,f=(200,2200),up=True):
    n=int(d*SR); q=np.linspace(0,1,n); z=rng.standard_normal((n,2)); o=np.zeros((n,2)); K=10
    for k in range(K):
        fc=f[0]*(f[1]/f[0])**((k+.5)/K); w=np.exp(-((q if up else 1-q)*K-k-.5)**2/1.6); o+=flt(z,[fc*.75,fc*1.35],'band',1)*w[:,None]
    put(fx,o*(np.sin(np.pi*q)**1.2)[:,None],t,g*.12)
def chirp(tm,L,f0,f1,g,ring=.35):
    n=int((L+1.4)*SR); q=np.arange(n)/SR; tau=np.maximum(L-q,0); f=np.minimum(f0*(np.maximum(tau,1e-4)/L)**-.375,f1); f=np.where(q>L,f1*1.02,f); a=(f/f1)**.75*np.minimum(1,q/.25); a=np.where(q>L,np.exp(-(q-L)/ring*4),a)
    ph=2*np.pi*np.cumsum(f)/SR; w=(np.sin(ph)+.45*np.sin(2*ph)+.22*np.sin(3*ph)+.10*np.sin(4*ph))*a; put(fx,np.tanh(w*1.2),tm-L,g*.26)
boom(1.95,.9)
boom(tt,.8,50,4); whoosh(tt-1.3,1.4,.9)
whoosh(t0('b3')+1.0,3.4,1.0,(110,900)); whoosh(t0('b3')+3.2,2.4,.6,(110,700),False)
whoosh(t0('b5')-.4,3.6,.8,(140,1100)); whoosh(t0('b6')+1.4,3,.5,(140,800),False)
s=t0('c3')+3.55
for a_,u in((s,True),(s+1.75,False),(s+3.45,True)): whoosh(a_-.1,1.7,.5,(180,900),u)
whoosh(15.8,4.6,.9,(100,900)); whoosh(10.6,4,.6,(200,1600))
whoosh(t0('d2')+.4,3.5,.8,(150,2600))
for k in range(20): 
    n=int(.05*SR); q=np.arange(n)/SR; put(fx,np.sin(2*np.pi*(1500-45*k)*q)*np.exp(-q*110),t0('d1')+1.3+k*.1,.045)
# orbit pulses speeding up to the merger
import phys; La=t0('e4a')-.15; rL=phys.tau_of(8.4/.925)/(TM-La); g_=np.arange(t0('e2'),TM-.4,.002)   # same orbits as on screen
ph_=np.where(g_<La,phys.phi((g_-La-.9)*110)-phys.phi(-99.),phys.phase((TM-g_)*rL)-phys.phase((TM-La)*rL)); kk=np.floor(ph_/np.pi); Tb=TM-t0('e2')
for n_i,j_ in enumerate(np.nonzero(np.diff(kk)>0)[0]):
    x=g_[j_]; pr=1-(TM-x)/Tb; n=int(.5*SR); q=np.arange(n)/SR; f=48+60*pr**3; put(fx,np.sin(2*np.pi*(f*q+18*(1-np.exp(-q*30))/30))*np.exp(-q*(7+9*pr))*np.minimum(1,q/.003),x,.12+.24*pr,.35*(-1)**n_i*pr)
chirp(TM,2.2,50,300,1.15); whoosh(TM-2.6,2.6,1.1,(150,3500)); boom(TM,1.35,58,5)
boom(TM+1.75,.55,44,5); whoosh(TM+1.7,3.6,.7,(120,900),False)
whoosh(t0('e5')+3.35,2.4,.6,(300,2500)); boom(t0('e6')+.55,.8,50,4); whoosh(t0('e6')+3.2,2.9,.7,(200,2600)); boom(t1('e6')-.15,.35,60,2)
whoosh(t0('f1')-.3,6,.6,(150,1200))
boom(t0('i1')+8.6,.6,55,4); whoosh(t0('i1')+8.6,2.6,.6,(140,1200)); whoosh(t0('i4')+3.3,1.6,.5,(180,900)); whoosh(t0('i4')+5.2,1.6,.5,(180,900),False)
# laser hum + detector flicker
hum=(np.sin(2*np.pi*110*T)+.5*np.sin(2*np.pi*220.4*T)+.25*np.sin(2*np.pi*331*T))*ss(t0('g2')+.1,t0('g2')+.5,T)*(1-ss(t0('h1')-.7,t0('h1')-.2,T)); fx+=(hum*.010)[:,None]
q=T-t0('g4')-.7; h=np.where((q>0),np.sin(q*2*np.pi/2.3),0)*ss(0,1,q)*(1-ss(t1('g4')+.1,t1('g4')+.8,T)); fl=np.sin(h*np.pi/2)**2
fx+=((np.sin(2*np.pi*587.3*T)+.4*np.sin(2*np.pi*880*T))*fl*.022)[:,None]
for tx,m in((t0('h1')+3.35,74),(t0('h1')+6.6,81)):
    n=int(2.2*SR); q=np.arange(n)/SR; put(fx,sum(np.sin(2*np.pi*hz(m)*r*q)*np.exp(-q*(2.5+r))/r for r in(1,2.01,3.02)),tx,.085)
# real signal, read along the on-screen cursor
D='/home/user/gwastro/gw150914_investigation/'; HT,HV=np.loadtxt(D+'fig1-observed-H.txt').T; MT,MV=np.loadtxt(D+'fig1-waveform-H.txt').T
def sonify(segs,pitch,g):
    an=hilbert(HV); an=hilbert(sosfiltfilt(butter(3,[35,320],'band',fs=16384,output='sos'),HV)); am=np.abs(an); p=np.unwrap(np.angle(hilbert(MV))); fi=np.clip(np.gradient(np.convolve(p,np.ones(60)/60,'same'),MT)/2/np.pi,25,260); A=np.interp
    for a,b,u,v in segs:
        n=int((b-a)*SR); c=np.linspace(u,v,n); f=np.interp(c,MT,fi); f=np.where(c<.33,np.minimum(f,45),f); ph=2*np.pi*np.cumsum(f*pitch)/SR; e=np.interp(c,HT,am)
        w=(np.sin(ph)+.4*np.sin(2*ph)+.18*np.sin(3*ph))*e+.05*np.interp(c*1.0,HT,HV); e2=np.minimum(1,np.minimum(np.arange(n),n-np.arange(n))/(.03*SR)); put(fx,w*e2,a,g*.30)
sonify([(0.05,1.95,.2525,.4225),(1.95,2.30,.4225,.4540)],2.,1.25)   # opening: the published waveform, last 0.17 s
H3=[(t0('h3b')-.1,t0('h3c')-.1,.29,.355),(t0('h3c')-.1,t0('h3d')-.05,.355,.390),(t0('h3d')-.05,t0('h3e')-.05,.390,.408),(t0('h3e')-.05,t1('h3e')-.25,.408,.4225),(t1('h3e')-.25,t1('h3e')+.6,.4225,.445)]
sonify(H3,2.0,.28)
for j,off in enumerate((1.15,2.55)): sonify([(t0('h4')+off,t0('h4')+off+1.0,.27,.455)],(2.,3.)[j],1.0); boom(t0('h4')+off+.83,.35,60,1.6)
for k in range(46): pluck(rng.choice([74,77,81,84,86,89]),t0("i2")+.077*k**.8,.16,rng.uniform(-.9,.9),.9)
chirp(t0('i5')+1.6,1.0,90,420,.16,.3); whoosh(t0('i5')+1.6,5,.5,(120,800),False)
# ---- mix ----
sil=1-np.interp(T,[TM-.02,TM+.06,TM+2.0,TM+4.2],[0,1,1,0]); sil=np.where((T<TM-.02)|(T>TM+4.2),1,sil)
mus=pad*1.0+pl+verb(pl,3.2,.03,5200,5)*.5+verb(pad,4.5,.03,4200,6)*.35
mus*=(sil*duck)[:,None]; q4=1-.75*(ss(t0('h4')-.4,t0('h4')+.2,T)*(1-ss(t0('i1')-.6,t0('i1')+.2,T))); mus*=q4[:,None]
fxw=fx+verb(fx,4.0,.02,3500,7)*.40; fxw*=(.55+.45*duck)[:,None]
mix=vo+mus*1.3+fxw*.85; mix*=(1-ss(END-1.6,END-.05,T))[:,None]
print('rms vo',np.sqrt((vo**2).mean()),'mus',np.sqrt((mus**2).mean()),'fx',np.sqrt((fxw**2).mean()),'peak',np.abs(mix).max())
mix=np.tanh(mix*1.05); sf.write('/tmp/gw/mix.wav',mix,SR,subtype='PCM_24')
for n,x in(('mus',mus),('fx',fxw),('vo',vo)): 
    r=[round(20*np.log10(np.sqrt((x[int(a*SR):int((a+10)*SR)]**2).mean())+1e-9),1) for a in range(0,int(END)-9,10)]; print(n,r)
