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

title=T('h3',-1)+.55;REL=T('a1',2)+1.75;TP=16.423
S=[(0,T('h2')-.3,['Am','F'],.6,0),(T('h2')-.3,title-.1,['Dm','Am','G'],.6,0),(title-.1,T('a1')-.2,['C'],1.2,1),(T('a1')-.2,T('a1',1),['F','C'],.8,1),(T('a1',1),REL,['Dm','G'],.5,0),(REL,T('a3')-.3,['Am','F','C'],.9,1),(T('a3')-.3,T('a3',4)-.3,['Dm','Am'],.7,0),(T('a3',4)-.3,T('b1')-.4,['F','G'],.85,1),(T('b1')-.4,T('b2')-.5,['Em','Am','Dm'],.55,0),(T('b2')-.5,T('c1')-.5,['G'],.8,0),(T('c1')-.5,T('c2')-.5,['F','C','G'],.8,1),(T('c2')-.5,T('d1')-.5,['Am','F','Dm','G'],.75,1),(T('d1')-.5,T('d1',1)+.5,['C','Em'],.9,2),(T('d1',1)+.5,T('e1')-.6,['F','G','C'],1.25,2),(T('e1')-.6,T('f1')-.7,['Am','F','C','G'],.8,1),(T('f1')-.7,T('f2')-.5,['Dm','Em'],.6,0),(T('f2')-.5,T('f4')-.4,['F','C','F','G'],.8,1),(T('f4')-.4,T('g1')-.7,['Am','F','C','G'],.9,1),(T('g1')-.7,T('g2')-.7,['F','C','Dm','G'],1.1,2),(T('g2')-.7,T('z1')-.6,['Am','F'],.75,0),(T('z1')-.6,T('z2')-.5,['Dm','F','G'],.8,1),(T('z2')-.5,D,['C','F','C'],1.15,1)]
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
def swish(t,g=1,pan=0,d=2.6):whoosh(t+d*.4-d*.35,g,d,90,620)
def rumble(a,b,g=1):   # a big building turning
    d=b-a;n=int(d*SR);tt=np.arange(n)/SR;x=lp(rg.standard_normal(n),75,3);x/=abs(x).max();x+=.35*np.sin(2*np.pi*41*tt)*(.7+.3*np.sin(2*np.pi*.23*tt));put(x*np.sin(np.pi*np.clip(tt/d,0,1))**.8,a,.16*g,0,.3)
def room(a,b,g=1):     # the hush of a large hall
    d=b-a;n=int(d*SR);tt=np.arange(n)/SR;put(lp(hp(rg.standard_normal(n),90),480)*np.minimum(1,np.minimum(tt/1,(d-tt)/1)),a,.035*g,0,.4)
def scrape(t,g=1):
    d=.5;tt=np.arange(int(d*SR))/SR;put(noise(d,1800,7500)*np.sin(np.pi*np.clip(tt/d,0,1))**2,t-d/2,.035*g,.1,.3)
def purr(a,b,g=1,f0=62): # little car
    d=b-a;n=int(d*SR);tt=np.arange(n)/SR;p=2*np.pi*f0*tt+1.2*np.sin(2*np.pi*.4*tt);put(lp(np.tanh(1.5*np.sin(p)+.8*np.sin(2*p)+.5*np.sin(3*p)),420)*np.minimum(1,np.minimum(tt/.5,(d-tt)/.5)),a,.020*g,-.3,.2)
room(0,T('h1',2),1);room(T('h2')-.3,T('c1')-.5,1);room(T('d1')-.5,T('e1')-.6,.8);room(T('g1')-.7,T('g2')-.7,.7);room(T('z1')-.6,D,1)
swish(5.0-TP/4,1);whoosh(T('h1',2)-.2,.7);swish(8-TP/4+TP/2,.9);swish(T('h3')+1.6+TP/4,.9)
boom(title-.1,.8);whoosh(title-.4,.7);ph(title+.2,72,1)
whoosh(T('a1')+3.2,.9,5.5,70,500);creak(T('a1',1)+.4,1.4,.7,.3,170)

tick(REL,1.2,.2,900);creak(REL-.7,.7,.9,.2,260);thud(REL+.45,.5,.4)
for i in(1,3):swish(REL+TP*i/4,1,0)
scrape(REL+TP,1.3)
for i in range(1,6):scrape(REL+TP+.9+(i*TP-.9)/20,1.1);tick(REL+TP+.9+(i*TP-.9)/20,.3)
ph(T('a3',4)+3.2,79,.8);rumble(T('a3',4)-.2,T('b1')-.4,.5)
thud(T('b1',2),.8);creak(T('b1',3),.9,.7,.1,330);whoosh(T('b1',4)+.2,.4,3);ph(T('b1',5)+.1,64,.6);boom(T('b2')+.2,.6);rumble(T('b2')-.4,T('c1')-.4,.8)
thud(T('c1',1)+.2,.7);tw=1.03;k=T('c1')-.4
while k<T('c3')-.5:tick(k,.35,.5*np.sin((k-T('c1'))*6),1250);k+=tw/2
creak(T('c1',2)+.5,2.2,.5,-.2,120);whoosh(T('c2')-.5,.5);load(T('c3',2),.7);load(T('c3',3)+.2,.7)
boom(T('d1')+.0,.6);rumble(T('d1')+.8,T('e1')-.2,1.5)
whoosh(T('e1')-.4,.7);ph(T('e1',1)+.3,76,.6);whoosh(T('e2')-.4,.7);ph(T('e2',1)+2.0,79,.8)
for i,m in enumerate((72,67,60)):ph(T('f1')+[1.2,0,0][i]+[0,T('f1',1)-T('f1')+.9,T('f1',3)-T('f1')][i],m,.7)
whoosh(T('f2')-.4,.6);purr(T('f2')+.3,T('f3')-.4,1,60);purr(T('f3')-.4,T('f4')-.4,1,74);purr(T('f4')-.4,T('f5')-.4,1,66)
ph(T('f3',1)+.6,79,.8);ph(T('f4',2)+2.0,76,.8);load(T('f5')+.3,.7);load(T('f5',1),.7,.3)
v0,v1=T('g1')+.3,T('g2')-2.7
for i in range(37):tick(v0+(v1-v0)*np.interp(i/36,[0,.25,.5,.75,1],[0,.36,.5,.64,1]),.22,.6*np.sin(i*.17),1700+12*i)
ph(v1,84,.7);ph(T('g2')+3.4,76,.8)
z=T('z1')-.6
swish(z+.5/ (2*np.pi/TP)+TP/4,1);swish(z+.5/(2*np.pi/TP)+3*TP/4,1);boom(T('z2',1)+.1,.8);ph(T('z2',1)+1.1,72,.9);rumble(T('z2'),D-.5,1.1)
tt=np.arange(N)/SR
ir=rg.standard_normal((int(3.2*SR),2))*np.exp(-np.arange(int(3.2*SR))/SR*2.1)[:,None];ir=lp(hp(ir,180),5200);ir/=np.sqrt((ir**2).sum(0))
mus=dry+np.stack([fftconvolve(wet[:,c],ir[:,c])[:N] for c in(0,1)],1)*.9
e=np.sqrt(np.maximum(lp(vo**2,4,1),0));e/=np.percentile(e,95);mus*=(1-.5*np.clip(e*1.6,0,1))[:,None]
v=hp(vo,75);v=v+.18*hp(v,3500);v/=np.sqrt((v[np.abs(v)>.01]**2).mean());v*=.125
mus*=.043/np.sqrt((mus**2).mean());mus*=np.minimum(1,np.clip((D-.2-tt)/2.2,0,1))[:,None]
mix=mus+v[:,None]+.04*np.stack([fftconvolve(v,ir[:,c])[:N] for c in(0,1)],1)
g=10**(3/20);mix*=g;lim=.74;mix=np.where(np.abs(mix)>.6,np.sign(mix)*(.6+(lim-.6)*np.tanh((np.abs(mix)-.6)/(lim-.6))),mix)
mix*=.88;sf.write('out/mix.wav',mix,SR,subtype='PCM_24');print(abs(mix).max())
