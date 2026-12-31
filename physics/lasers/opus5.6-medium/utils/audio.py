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

title=T('h3',-1)+.5;z1=T('z1')
S=[(0,T('h3',-1)+.1,['Am','F','Dm'],.6,0),(title-.2,T('a1')-.4,['C'],1.15,1),(T('a1')-.4,T('a2')-.3,['Am','F'],.7,0),(T('a2')-.3,T('b1')-.5,['C','G','Am','F'],.95,2),(T('b1')-.5,T('b2')-.3,['Dm','Am','F'],.7,1),(T('b2')-.3,T('b2',2)-.2,['Em','Am'],.6,0),(T('b2',2)-.2,T('c1')-.2,['C','G'],.9,1),(T('c1')-.2,T('d1')-.4,['F','C','G','Am'],.9,2),(T('d1')-.4,T('d3')-.3,['Em','Am','Dm'],.65,0),(T('d3')-.3,T('e0')-.4,['Dm','Em'],.75,0),(T('e0')-.4,T('e1')-.4,['Am','C'],.75,0),(T('e1')-.4,T('e2')-.2,['F','G'],.8,1),(T('e2')-.2,T('f1')-.3,['Am','F','C','G'],.9,2),(T('f1')-.3,T('f2'),['Fl','C'],.7,1),(T('f2'),T('f3'),['Am','F','G'],1.0,2),(T('f3'),T('f4')-.3,['G'],1.1,2),(T('f4')-.3,T('g1')-.3,['C'],1.25,1),(T('g1')-.3,T('g2')-.3,['F','G','Em','Am'],.85,1),(T('g2')-.3,z1-.4,['F','G'],.95,2),(z1-.4,T('z2')-.2,['Am','F','G'],.85,1),(T('z2')-.2,D,['F','G','C','C'],1.2,2)]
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
# opening
zap(T('h1')+3.0,1.5,.1);boom(T('h1')+3.0,.6);zap(T('h2')+.75,.8);ph(T('h2')+1.0,79,.8)
q=T('h2',1)+.1;whoosh(q,.6);ph(q+1.28,76,.6,.6);ph(q+2.56,84,1.0,-.6);ph(q+2.72,88,.5,-.5)
whoosh(T('h3')+.55,.9);zap(T('h3',1)+.15,.7,-.5);ph(T('h3',1)+1.43,76,.6,.6);whoosh(title,1.2);boom(title,.7);ph(title+.4,72,1)
# random crowd: footsteps at random times; marching crowd: all together
for k in range(420):step(T('a1')-.4+rg.random()*(T('a1',2)-T('a1')+.3),rg.uniform(.10,.34),rg.uniform(-.9,.9))
def marchs(a,b,g,ramp=0):
    k=int(np.ceil(a/.56))
    while k*.56<b:
        t=k*.56;e=g*(min(1,(t-a)/ramp) if ramp else 1)
        for _ in range(9):step(t+rg.normal()*.007,.62*e,rg.uniform(-.7,.7))
        k+=1
for k in range(90):step(T('d1')-.3+rg.random()*2.2,rg.uniform(.10,.34),rg.uniform(-.9,.9))
marchs(T('a2')-.2,T('a3')-.35,1);marchs(T('a4')-.1,T('b1')-.45,.7)
put(bell(60,.6),T('a1',2),.05);zap(T('a3')+.5,.5,-.2)
# one atom
b=T('b1',2);c=T('b1',3)
load(T('b1',1)+1.15);load(b+4.15,.8);load(c+.75,.8);ph(b+2.0,84,1.2,.4);ph(c+.1,84,1.2,-.3);ph(c+1.75,84,1.2,-.6)
x0=T('b2',1)+4.0;whoosh(x0-1.6,.5);ph(x0,84,1.4,-.2);ph(x0+.12,84,1.4,.2)
ph(T('b2',3)+.1,72,.8,-.4);ph(T('b2',4)+.1,76,.8,0);ph(T('b2',5)+.1,79,.9,.4);ph(T('b3')+.7,84,1)
for i in range(14):ph(T('c1',1)+.55+i*.16,[72,76,79,81,84][i%5],.32,(-1)**i*.5)
t10=T('c1',4)+.35
for i in range(10):ph(t10+i*.13,72+[0,2,4,7,9][i%5]+12*(i//5),.35,.5)
whoosh(t10+2.6,.7);boom(T('c1',5)+.35,.7);whoosh(T('c1',5)+.4,1.1)
for d in(.7,1.6,2.4):ph(T('c2')+d,84,.9,.4)
ev=T('d1',3)+.55;swallow(ev,1.2);load(ev+.1,.7);e2=T('d1',4)+2.2;ph(e2,84,1,.4);ph(e2+.1,84,1,.4);swallow(e2,.9)
SA=json.load(open('web/a/simA.json'))
n=0
for s in SA['seg']:
    if s[8]==0 and s[7]<90:
        t=(s[7]-.8)/2.3+T('d2')-.4
        if T('d2')<t<T('d3')-.3:swallow(t,.28);n+=1
h=T('d3',1)+.3;he=T('d3',-1);r=noise(he-h+.6,60,420);put(r*np.linspace(0,1,len(r))**1.5*np.minimum(1,np.linspace(12,0,len(r))),h,.16,0,.3)
for i in range(8):load(T('e0',1)-.4+i*.11,.35,-.6+i*.17)
whoosh(T('e0',1)+1.4,.5)
# ruby and flash
f0=T('e2')+.15;whoosh(f0-.5,.8);boom(f0,1.5)
for i in range(5):ph(T('e2')+.8+i*.28,67+2*i,.5,-.6+.1*i);load(T('e2')+.75+i*.28+1.8-i*.12,.5,-.5)
for i in range(26):load(T('e2')+4+i*.28,.22,rg.uniform(-.7,.7))
# avalanche: one bell for each time the crowd doubles
load(T('f1')+1.3,.4)
for a_,m,g in((T('f1')+1.3,72,1.),(T('f1',1)+.75,76,1),(T('f1',2)+.65,79,1.05),(T('f1',3)+.6,84,1.1)):ph(a_,m,1.2*g)
SB=json.load(open('web/a/simB.json'));cn=np.array(SB['cnt']);TX=[T('f2')+1.2,T('f3')+1.0,T('f3',-1)+1.6];TY=[9.4,29.2,37.8]
for t in np.arange(T('f2')+1.3,T('f4')-.6,.21):
    k=cn[min(len(cn)-1,int(np.interp(t,TX,TY)/.02))];g=min(1,.15+k/420);ph(t,[72,74,76,79,81,84,86,88][rg.integers(8)]+(12 if rg.random()<g*.4 else 0),.30*g,rg.uniform(-.7,.7))
r=noise(T('f4')-T('f2')-1.4,50,240);put(r*np.linspace(0,1,len(r))**2,T('f2')+1.2,.24,0,.3)
zap(T('f3')+1.0,1.0,.3);boom(T('f4')-.25,1.2);zap(T('f4')-.2,1.6,.3)
for i,d in enumerate((0,.55,1.5,2.25,2.9)):ph(T('f4')+d,[72,76,79,81,84][i],.8)
zap(T('g1',2)+.3,.6,.4);zap(T('g1',3)+.55,1.2,.1);boom(T('g1',3)+.55,.4);ph(T('g1',3)+3.95,84,1.1,.2)
g2=T('g2')
for i in range(10):ph(g2-.2+i*.33,84+[0,3,7,10,12][i%5],.25,rg.uniform(-.8,.8))
tt=np.arange(int(.13*SR))/SR;put(np.sin(2*np.pi*2350*tt)*np.minimum(1,np.minimum(tt/.004,(.13-tt)/.01)),g2+4.1,.05,0,.15)
r=noise(2.4,2500,12000);cr=(rg.random(len(r))>.9985)*rg.random(len(r));cr=fftconvolve(cr,np.exp(-np.arange(900)/120))[:len(r)];e=np.minimum(1,np.minimum(np.linspace(0,12,len(r)),np.linspace(12,0,len(r))));put((r*.35+r*cr*3)*e,g2+5.0,.06,.1,.2)
for i in range(6):load(T('z1',1)+.1+i*.11,.4,-.5+i*.2)
x=T('z1',2)-.25+.62;ph(x,84,1,-.2);ph(x+.1,84,1,.2)
for i in range(14):ph(T('z1',3)+i*.24,[72,76,79,84][i%4],.3,rg.uniform(-.6,.6))
st=T('z2')+.35;ph(st-.5,84,1.3);k=int(np.ceil((st-.5)/.56))
while k*.56<D-.4:
    t=k*.56;nn=1 if t<st+.5 else int(min(10,2+(t-st)*3))
    for _ in range(nn):step(t+rg.normal()*.006*(nn>1),.75,rg.uniform(-.6,.6)*(nn>1))
    k+=1
ph(D-4.0,72,1.1)
tt=np.arange(N)/SR
ir=rg.standard_normal((int(3.2*SR),2))*np.exp(-np.arange(int(3.2*SR))/SR*2.1)[:,None];ir=lp(hp(ir,180),5200);ir/=np.sqrt((ir**2).sum(0))
mus=dry+np.stack([fftconvolve(wet[:,c],ir[:,c])[:N] for c in(0,1)],1)*.9
e=np.sqrt(np.maximum(lp(vo**2,4,1),0));e/=np.percentile(e,95);mus*=(1-.5*np.clip(e*1.6,0,1))[:,None]
v=hp(vo,75);v=v+.18*hp(v,3500);v/=np.sqrt((v[np.abs(v)>.01]**2).mean());v*=.125
mus*=.043/np.sqrt((mus**2).mean());mus*=np.minimum(1,np.clip((D-tt)/2.2,0,1))[:,None]
mix=mus+v[:,None]+.04*np.stack([fftconvolve(v,ir[:,c])[:N] for c in(0,1)],1)
g=10**(3/20);mix*=g;lim=.74;mix=np.where(np.abs(mix)>.6,np.sign(mix)*(.6+(lim-.6)*np.tanh((np.abs(mix)-.6)/(lim-.6))),mix)
sf.write('out/mix.wav',mix,SR,subtype='PCM_24');print(abs(mix).max())
