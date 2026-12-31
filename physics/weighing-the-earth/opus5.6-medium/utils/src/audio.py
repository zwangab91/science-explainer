import json,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve,resample_poly
SR=48000;TL=json.load(open('web/timeline.json'));D=TL['dur'];N=int(D*SR);rg=np.random.default_rng(4);L={l['i']:l for l in TL['lines']}
T=lambda i,k=0:L[i]['t1'] if k<0 else L[i]['s'][k]
vo,_=sf.read('out/vo.wav');vo=resample_poly(vo,2,1);vo=np.pad(vo,(0,max(0,N-len(vo))))[:N]
f=lambda m:440*2**((m-69)/12)
def flt(x,c,t,o=2):return sosfilt(butter(o,c,t,fs=SR,output='sos'),x,axis=0)
lp=lambda x,c,o=2:flt(x,c,'low',o);hp=lambda x,c,o=2:flt(x,c,'high',o)
dry=np.zeros((N,2));wet=np.zeros((N,2))
def put(x,t,g=1,pan=0,w=.4):
    i=int(t*SR)
    if i>=N or i<0:return
    x=x[:N-i];s=np.stack([x*np.sqrt((1-pan)/2),x*np.sqrt((1+pan)/2)],1)*g*1.41;dry[i:i+len(x)]+=s*(1-w*.5);wet[i:i+len(x)]+=s*w
def piano(m,d=4,b=1):
    t=np.arange(int(d*SR))/SR;y=0
    for k in range(1,9):
        fr=f(m)*k*np.sqrt(1+.0004*k*k)
        if fr<16000:y=y+np.sin(2*np.pi*fr*t+k)*(b*.55)**(k-1)/k**.6*np.exp(-t*(1.0+.55*k)*(f(m)/300)**.4)
    return y*np.minimum(1,t/.006)*np.minimum(1,(d-t)/.3)
def bell(m,d=2.5):
    t=np.arange(int(d*SR))/SR;return sum(a*np.sin(2*np.pi*f(m)*r*t)*np.exp(-t*q) for r,a,q in[(1,1,2.2),(2.76,.35,5),(5.4,.15,9),(2,.3,3)])*np.minimum(1,t/.003)
def pad(ms,d):
    t=np.arange(int((d+3)*SR))/SR;Q=np.zeros((len(t),2))
    for m in ms:
        for k,(dt,c) in enumerate([(-.07,0),(.06,1),(0,0),(.02,1)]):
            fr=f(m+dt);ph=rg.random()*6;Q[:,c]+=sum(np.sin(2*np.pi*fr*h*t+ph*h)/h**1.7 for h in range(1,7))*(1+.15*np.sin(2*np.pi*(.11+.03*k)*t+ph))
    return Q*(np.minimum(1,t/2.5)*np.clip((d+3-t)/3,0,1))[:,None]/len(ms)
C={'Am':[33,57,60,64,71],'F':[29,53,57,60,67],'C':[36,55,60,64,67],'G':[31,55,59,62,69],'Em':[28,52,55,59,66],'Dm':[38,53,57,62,64],'Fl':[29,57,60,64,71]}

title=T('h2',-1)+.35;z1=T('z1')
S=[(0,title-.1,['Am','F'],.6,0),(title-.1,T('a1')+.2,['C'],1.15,1),(T('a1')+.2,T('a2')-.3,['Am','F','Dm'],.7,0),(T('a2')-.3,T('a3')-.4,['C','G','Am','F'],.85,1),(T('a3')-.4,T('b1')-.4,['Dm','Am','F','G'],.75,1),(T('b1')-.4,T('c1')-.4,['Em','Am','Dm'],.65,0),(T('c1')-.4,T('c2')-.3,['F','C'],.8,1),(T('c2')-.3,T('c3')-.3,['Am','F','C','G'],.75,1),(T('c3')-.3,T('d1')-.4,['Dm','F'],.85,2),(T('d1')-.4,T('d2')-.3,['Am','Em','F','Dm'],.65,0),(T('d2')-.3,T('d3')-.3,['Dm','Em'],.6,0),(T('d3')-.3,T('d4')-.3,['Am','F','Dm'],.55,0),(T('d4')-.3,T('d5')-.3,['C'],1.05,1),(T('d5')-.3,T('e1')-.4,['F','G'],.75,1),(T('e1')-.4,T('e2')-.3,['Am','Em','F'],.7,0),(T('e2')-.3,T('e3')-.4,['C','G'],.95,1),(T('e3')-.4,T('e4')-.3,['Am','F','Dm','Em'],.8,1),(T('e4')-.3,T('e5')-.3,['Dm','F','G'],.85,2),(T('e5')-.3,T('e5',1)+1.8,['F','G'],1.0,2),(T('e5',1)+1.8,T('f1')-.4,['C'],1.35,1),(T('f1')-.4,T('f2')-.3,['F','C','G'],.85,1),(T('f2')-.3,T('f3')-.3,['Am','F','Dm','G'],.85,1),(T('f3')-.3,z1-.5,['C','G'],1.1,2),(z1-.5,T('z2')-.3,['Am','F','C'],.85,1),(T('z2')-.3,D,['F','G','C'],.95,1)]
for a,b,ch,g,arp in S:
    d=(b-a)/len(ch)
    for i,c in enumerate(ch):
        t0=max(0,a+i*d);V=C[c];p=lp(pad(V[1:],d),700+900*g);j=int(t0*SR);n=min(len(p),N-j);wet[j:j+n]+=p[:n]*.05*g;dry[j:j+n]+=p[:n]*.04*g
        tt=np.arange(int((d+1)*SR))/SR;put((np.sin(2*np.pi*f(V[0]+12*(V[0]<32))*tt)+.35*np.sin(4*np.pi*f(V[0])*tt))*np.minimum(1,tt/1)*np.clip((d+1-tt)/1.5,0,1),t0,.075*g,0,.1)
        if arp:
            st=.75 if arp==1 else .5;pat=[1,3,2,4,3,2,4,3]
            for k in range(int(d/st)):
                if arp==1 and k%4==3:continue
                put(piano(V[pat[k%8]]+12*(k%8==5),3.2,.8),max(0,t0+k*st+rg.normal()*.006),(.052 if arp==1 else .034)*(1+.3*(k%4==0)),.5*np.sin(k*1.1),.6)
        else:put(piano(V[2]+12,5,.7),t0+.05,.07,-.2,.8);put(piano(V[3]+12,5,.7),t0+d*.5,.05,.25,.8)
def noise(d,lo,hi):return flt(rg.standard_normal(int(d*SR)),[lo,hi],'band')

def whoosh(t,g=1,d=1.8,lo=150,hi=1800):
    n=noise(d,lo,hi);q=np.linspace(0,1,len(n));put(n*np.sin(np.pi*q**.7)**2,t-d*.4,.12*g,0,.5)
def zap(t,g=1,pan=0):
    d=.9;tt=np.arange(int(d*SR))/SR;fr=1500*np.exp(-tt*5)+180;x=np.sin(2*np.pi*np.cumsum(fr)/SR)*np.exp(-tt*5);put(x+.35*noise(d,800,5000)*np.exp(-tt*9),t,.10*g,pan,.55)
def boom(t,g=1):
    d=2.2;tt=np.arange(int(d*SR))/SR;put(np.sin(2*np.pi*(48*tt+14*(1-np.exp(-tt*9))))*np.exp(-tt*2.6)+.10*noise(d,900,7000)*np.exp(-tt*14),t,.30*g,0,.35)
def ph(t,m=84,g=1,pan=0):put(bell(m,2.2),t,.045*g,pan,.7)      # a photon
def load(t,g=1,pan=0):put(bell(57,1.6)*.8+bell(64,1.6)*.5,t,.05*g,pan,.6)  # an atom takes on energy
def swallow(t,g=1):
    d=.5;tt=np.arange(int(d*SR))/SR;put(np.sin(2*np.pi*np.cumsum(420*np.exp(-tt*6)+90)/SR)*np.exp(-tt*8),t,.12*g,0,.4)
def step(t,g=1,pan=0):
    d=.16;n=int(d*SR);tt=np.arange(n)/SR;x=noise(d,120,rg.uniform(900,2200))*np.exp(-tt*rg.uniform(32,55))+.7*np.sin(2*np.pi*rg.uniform(70,95)*tt)*np.exp(-tt*40);put(x*np.minimum(1,tt/.002),t,.05*g,pan,.35)

def tick(t,g=1,pan=0,m=1900):
    d=.06;tt=np.arange(int(d*SR))/SR;put(np.sin(2*np.pi*m*tt)*np.exp(-tt*160)+.5*noise(d,1500,7000)*np.exp(-tt*220),t,.05*g,pan,.35)
def thud(t,g=1,pan=0):
    d=.6;tt=np.arange(int(d*SR))/SR;put(np.sin(2*np.pi*(70*tt+3*(1-np.exp(-tt*20))))*np.exp(-tt*11)+.25*noise(d,100,900)*np.exp(-tt*24),t,.22*g,pan,.3)
def creak(t,d=1.2,g=1,pan=0,f0=210):   # wood and rope under load
    n=int(d*SR);tt=np.arange(n)/SR;fr=f0*(1+.25*np.sin(2*np.pi*.7*tt+1)+.05*lp(rg.standard_normal(n),12)/.02);p=np.cumsum(28+22*np.sin(np.pi*tt/d))/SR;im=(np.diff(np.floor(p+.12*np.cumsum(rg.standard_normal(n))/n**.5),prepend=0)>0)*1.;k=np.arange(1500)/SR;y=fftconvolve(im,np.exp(-k*260)*np.sin(2*np.pi*f0*2.7*k)+.7*np.exp(-k*180)*np.sin(2*np.pi*f0*1.3*k))[:n];y/=abs(y).max()+1e-9;put(y*np.sin(np.pi*tt/d)**.5,t,.05*g,pan,.45)
def night(a,b,g=1):       # crickets and a breath of wind
    d=b-a;n=int(d*SR);tt=np.arange(n)/SR;e=np.minimum(1,np.minimum(tt/.6,(d-tt)/.6));x=.5*lp(rg.standard_normal(n),420)
    for fr,r,ph in((4300,.93,0),(4720,1.13,.4),(3900,.71,.2)):
        u=(tt*r+ph)%1;x+=.05*np.sin(2*np.pi*fr*tt)*(u<.42)*np.clip(np.sin(2*np.pi*34*tt),0,1)*np.sin(np.pi*np.clip(u/.42,0,1))
    put(x*e,a,.055*g,.2,.2)
night(0,T('h1')+3.1,1);night(T('h2')-.2,title+.2,.9);night(T('d1',4)-.2,T('d2',1)-.1,.8);night(T('z2')-.5,D,1)
creak(T('h1')+3.0,2,.8,.3);boom(title-.1,.8);whoosh(title-.3,.8);ph(title+.3,72,1)
u=T('a1',1);thud(u+.02,.7);[tick(u+.12+i*.12,.5*.8**i,.1,1200) for i in range(7)];whoosh(T('a1',2)+.9,.7,2.6);tick(T('a1',3)+.3,.6)
for t,m in((T('a2',3)+.1,72),(T('a2',4)+.1,76),(T('a2',4)+1.2,79),(T('a2',5)+.3,64),(T('a2',5)+.65,67),(T('a2',5)+1.0,71)):ph(t,m,.7,rg.uniform(-.5,.5))
load(T('a3',2)+.4,1);creak(T('a3',3)+.0,1.8,.8,.4,130);load(T('a3',4)+.3,1,.3);ph(T('a4',1)+1,79,.7)
thud(T('b1',1)+.2,1.1,.3);tick(T('b1',2)+.5,1,0,3200);ph(T('b1',2)+.6,88,.35);whoosh(T('b2')-.2,.7,2.5,90,900)
creak(T('c1')+.5,2,.5,-.4);load(T('c2',1)+.1,.8,-.5);load(T('c2',1)+.25,.8,.5);ph(T('c2',2)+1.3,84,.5);creak(T('c2',3)+1,2,.4,0,320)
creak(T('c3')-.1,2.9,1.1,.2,120);whoosh(T('c3',1)-.1,.5);load(T('c3',1)+.4,.9,-.5);load(T('c3',1)+.7,.9,.5)
thud(T('d1',1)+1.6,1);creak(T('d1',2)+.1,1.6,1,.4,170);load(T('d1',3)+.2,.6);tick(T('d1',4)+.2,.6)
creak(T('d2')+.2,1.1,1,.5,170);creak(T('d2',1)-.1,2.1,1.2,.1,120)
k=T('d2',2)
while k<T('d4',1)-.3:tick(k,.55,.25,1500 if int(round((k-T('d2',2))/.5))%2 else 1150);k+=.5
load(T('d3',2)+.3,.8);creak(T('d3',3)+.2,1.5,.8,.3,120);load(T('d3',3)+2.6,.8);ph(T('d4')+.7,79,.8);boom(T('d4',1)+.1,.5);creak(T('d5',2),2.4,.9,.2,120)
v=T('e1',2)+.2
for i in range(9):tick(v+i*.55,.6*.8**i,-.5,900)
for d,m in((0,72),(.7,76),(1.5,79)):ph(T('e1',4)+d,m,.7)
tick(T('e2')+.4,.8,0,3200);whoosh(T('e2')+3.2,.9,3.2);ph(T('e2')+5.1,76,1);boom(T('e2',1)+.1,.5)
ph(T('e3',2)+.7,76,.7);whoosh(T('e3',3)+1.6,.8,3,80,900);ph(T('e3',3)+3.4,67,.9);ph(T('e3',4)+.2,79,.9)
ph(T('e4')+.6,79,.7);[ph(T('e4',1)+.7+i*.09,72+i*3,.35) for i in range(4)];boom(T('e4',2)+1.8,.6)
for i in range(4):ph(T('e5')+.7+i*.85,67+[0,5,9,12][i],.8);tick(T('e5')+.6+i*.85,.5)
boom(T('e5',1)+2.1,1.1);ph(T('e5',1)+2.2,84,1)
for i in range(6):thud(T('f1',1)-1.6+i*.62+.45,.5,.5);ph(T('f1',1)-1.6+i*.62+.45,72+[0,2,4,7,9,12][i],.3,.5)
for i in range(29):tick(T('f1',2)-.1+i*.035,.3,-.6+i*.04,2400)
ph(T('f1',2)+1.1,76,.7);ph(T('f1',2)+1.8,79,.7)
ph(T('f2',1)+.1,72,.7);boom(T('f2',2)+1.0,.7);load(T('f2',3)+1.9,.7)
for t,m in((T('f3')+.5,72),(T('f3',1)+1.0,79),(T('f3',1)+1.7,64),(T('f3',1)+2.4,76)):ph(t,m,.8)
creak(T('z1')+.2,1.8,.5,-.3);load(T('z1',2),1);load(T('z1',3),1,.4);ph(D-3.4,72,.9)
tt=np.arange(N)/SR
ir=rg.standard_normal((int(3.2*SR),2))*np.exp(-np.arange(int(3.2*SR))/SR*2.1)[:,None];ir=lp(hp(ir,180),5200);ir/=np.sqrt((ir**2).sum(0))
mus=dry+np.stack([fftconvolve(wet[:,c],ir[:,c])[:N] for c in(0,1)],1)*.9
e=np.sqrt(np.maximum(lp(vo**2,4,1),0));e/=np.percentile(e,95);mus*=(1-.5*np.clip(e*1.6,0,1))[:,None]
v=hp(vo,75);v=v+.18*hp(v,3500);v/=np.sqrt((v[np.abs(v)>.01]**2).mean());v*=.125
mus*=.043/np.sqrt((mus**2).mean());mus*=np.minimum(1,np.clip((D-tt)/2.2,0,1))[:,None]
mix=mus+v[:,None]+.04*np.stack([fftconvolve(v,ir[:,c])[:N] for c in(0,1)],1)
g=10**(3/20);mix*=g;lim=.74;mix=np.where(np.abs(mix)>.6,np.sign(mix)*(.6+(lim-.6)*np.tanh((np.abs(mix)-.6)/(lim-.6))),mix)
mix*=.88;sf.write('out/mix.wav',mix,SR,subtype='PCM_24');print(abs(mix).max())
