import json,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve,resample_poly
from tl import *
SR=48000;D=TL['dur'];N=int(D*SR);rg=np.random.default_rng(21)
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

# chords: root, then upper notes (D minor / F major)
C={'Dm':[38,57,62,65,69],'Bb':[34,53,58,62,65],'F':[29,53,57,60,65],'C':[36,55,60,64,67],'Gm':[31,55,58,62,67],'Am':[33,57,60,64,69],'F9':[29,57,60,65,67],'Bb9':[34,58,62,65,72]}
tm=CUT['title'];S=[(0,T('h2')-.2,['Dm','Bb'],.75,1),(T('h2')-.2,tm-.5,['F','C'],.85,1),(tm-.5,T('a1')-.3,['F9'],1.25,0),(T('a1')-.3,T('a2')-.3,['Bb9','F'],.9,1),(T('a2')-.3,T('a3')-.2,['Dm','Gm','Am'],.75,1),(T('a3')-.2,T('a4',-1),['Bb','Dm','F'],.85,1),(T('a4',-1),T('a5'),['C'],1.05,2),(T('a5'),T('a6',1)+1.5,['Dm','Bb','F'],1.,2),(T('a6',1)+1.5,CUT['crowd'],['Gm','C'],.9,2),
(CUT['crowd'],T('b1')-.2,['F9'],1.0,1),(T('b1')-.2,T('b2')-.2,['Dm','Bb','F','C'],.85,1),(T('b2')-.2,Q[33],['Gm','Am'],.75,0),(Q[33],T('c1')-.2,['F9'],1.2,0),(T('c1')-.2,T('c3')-.3,['Bb','F','Gm','C'],.85,1),(T('c3')-.3,T('c3',3)-.1,['Dm','Bb'],.95,1),(T('c3',3)-.1,T('c3',-1)-.6,['F','C'],1.2,2),(T('c3',-1)-.6,T('d1'),['Bb9'],1.0,0),
(T('d1'),T('d2')-.3,['Gm','Dm','Am'],.7,1),(T('d2')-.3,T('d2',1)-.1,['Bb'],.8,0),(T('d2',1)-.1,T('d3')-.3,['F','C'],1.1,1),(T('d3')-.3,CUT['let'],['Dm','Bb9'],.85,1),(CUT['let'],T('e2')-.3,['Gm','C','F'],.7,1),(T('e2')-.3,T('e3')-.2,['Dm','Am'],.65,0),(T('e3')-.2,T('e4')-.4,['Bb','C'],.8,1),(T('e4')-.4,T('e4',3)-.2,['F','Gm','Dm','Bb'],.85,1),(T('e4',3)-.2,T('e5')-.4,['C'],1.05,2),(T('e5')-.4,CUT['wall'],['Gm','Am','Dm'],.8,1),
(CUT['wall'],T('f1',4),['Bb','F','C'],1.05,2),(T('f1',4),CUT['crowd2'],['Dm','Bb'],1.15,2),(CUT['crowd2'],T('g2')-.4,['Gm','C'],.8,0),(T('g2')-.4,T('g2',1)+1.2,['F','Bb'],1.0,1),(T('g2',1)+1.2,D,['F9'],1.2,1)]
def pluck(m,d=2.6,b=1):
    t=np.arange(int(d*SR))/SR;F=f(m);return (np.sin(2*np.pi*F*t)*np.exp(-t*2.6)+.32*b*np.sin(2*np.pi*F*3.01*t)*np.exp(-t*7)+.14*b*np.sin(2*np.pi*F*6.2*t)*np.exp(-t*16))*np.minimum(1,t/.003)*np.minimum(1,(d-t)/.2)
for a,b,ch,g,arp in S:
    d=(b-a)/len(ch)
    for i,c in enumerate(ch):
        t0=max(0,a+i*d);V=C[c];p=lp(pad(V[1:],d),650+850*g);j=int(t0*SR);n=min(len(p),N-j);wet[j:j+n]+=p[:n]*.05*g;dry[j:j+n]+=p[:n]*.04*g
        tt=np.arange(int((d+1)*SR))/SR;put((np.sin(2*np.pi*f(V[0]+12*(V[0]<33))*tt)+.35*np.sin(4*np.pi*f(V[0])*tt))*np.minimum(1,tt/1)*np.clip((d+1-tt)/1.5,0,1),t0,.075*g,0,.1)
        if arp:
            st=.6 if arp==1 else .3;pat=[1,2,3,4,2,3,4,3] if arp==1 else [1,3,2,4,3,1,4,2]
            for k in range(int(d/st)):
                if arp==1 and k%8==7:continue
                put(pluck(V[pat[k%8]]+12*(arp==2 and k%2),2.4,.8),max(0,t0+k*st+rg.normal()*.005),(.050 if arp==1 else .030)*(1+.3*(k%4==0))*g,.55*np.sin(k*1.3),.6)
        else:put(piano(V[1]+12,5,.6),t0+.05,.07,-.2,.8);put(piano(V[3]+12,5,.6),t0+d*.5,.05,.25,.8)
music=(dry+wet*.7).copy()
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

# every halving is one bell, climbing a five-note scale from the first answer to the last
PEN=[2,5,7,9,12]
def half(q,t,g=1,pan=0):
    m=50+12*((q-1)//9)+PEN[((q-1)%9)*5//9 if 0 else (q-1)%5]+(0 if (q-1)%9<5 else 12);m=50+[0,3,5,7,10][(q-1)%5]+12*((q-1)//5)*.5;m=50+12*((q-1)//10)+([0,3,5,7,10]+[12,15,17,19,22])[(q-1)%10]
    put(bell(m,2.6),t,.060*g,pan,.65)
    n=noise(.7,200,2600);put(n*np.exp(-np.arange(len(n))/SR*8),t,.035*g,pan,.5)
def click(t,g=1,pan=0):
    d=.09;tt=np.arange(int(d*SR))/SR;put(noise(d,1200,7000)*np.exp(-tt*90)+.8*np.sin(2*np.pi*190*tt)*np.exp(-tt*70),t,.16*g,pan,.18)
for q in range(1,34):
    g=1.25 if q<5 else .75 if q<24 else 1.0
    half(q,Q[q],g,0 if q<5 else .4*(-1)**q)
    if q<5:boom(Q[q],.55)
for i in range(11):put(bell(74-2*i,1.6),CUT['title']-.5+i*.115,.030,.5*(-1)**i,.6)
boom(CUT['title']+.75,1.0);put(piano(65,6,.7),CUT['title']+.75,.10,0,.8);put(piano(72,6,.7),CUT['title']+.80,.08,.1,.8)
whoosh(T('a1')-.4,.8,2.6);whoosh(Q[7],.8,3.2);whoosh(Q[14],.9,3.4);whoosh(Q[22],.7,2.2);boom(Q[33],1.0)
# crowd murmur of the square (soft filtered noise)
for a,b in((0,CUT['title']+.4),(CUT['crowd'],Q[28])):
    n=noise(b-a,180,900);e=1+.35*lp(rg.standard_normal(len(n)),3)*40;put(n*np.clip(e,.3,2)*np.minimum(1,np.linspace(0,8,len(n)))*np.minimum(1,np.linspace(6,0,len(n))),a,.020,0,.5)
# forks
for i in range(10):put(bell(62+PEN[i%5]+12*(i//5),1.6),T('c3',1)-.1+i*.27,.028,.5*(-1)**i,.6)
t0=T('c3',3)+.2;t1=T('c3',-1)-1.2;r=noise(t1-t0,120,2400);u=np.linspace(0,1,len(r));put(r*np.sin(np.pi*u**1.4)**1.5,t0,.16,0,.4)
kk=t0
while kk<t1:put(bell(rg.choice([74,77,79,81,84,86,89]),.7),kk,.016,rg.uniform(-.8,.8),.6);kk+=.085
boom(t1+.4,.8);put(bell(77,3.5),T('c3',-1)-.9,.07,0,.8)
# the Pope
whoosh(T('d1')+.6,.9,4.4);put(bell(57,1.5),T('d1',3)+.55,.05,.1,.5);boom(T('d2')+1.55+0,1.3);whoosh(T('d2')+2.2,1.2,3.6)
for i in range(33):put(bell(86-i,.9),T('d2')+1.55+i*.02,.014,rg.uniform(-.7,.7),.6)
# switches and letters
e1=T('e1');sw=T('e1',2);e8=T('e1',3)
fz=lambda u:((math.floor((u-e1+.2)/1.15)%2==1) if u<sw+.1 else 0 if u<sw+1 else 1 if u<sw+2.1 else 0)
u=CUT['let'];pv=fz(u)
while u<e8:
    v=fz(u)
    if v!=pv:click(u,1.0 if v else .8);put(bell(69 if v else 57,1.2),u,.03,0,.5)
    pv=v;u+=.02
for i in range(8):click(e8+.95+i*.07,.55,-.6+.17*i)
whoosh(e8+2.6,.6);LT=json.load(open('weblet/letters.json'));iQ=LT['text'].rfind(' ')+2
for i in range(iQ-1):click(T('e2')-.1+i*.085,.35,-.6+i*.05)
for i,t in((iQ,T('e3',1)+.25),(iQ+1,T('e3',2)+1.3),(iQ+2,T('e3',3)+1.35)):
    click(t,.8,.2);b=LT['bits'][i]
    for j in range(int(math.ceil(b))):put(bell(69+[0,3,5,7,10,12][j],1.4),t+.15+j*.13,.04,.2,.5)
for i in range(3):put(bell(81,.5),T('e2',2)+1.9+i*.8,.018,0,.5)
z=T('e4',3)
whoosh(z+1.6,1.0,3.0)
for i in range(23):put(bell(62+PEN[i%5]+12*(i%3),1.0),z+1.3+i*.09,.018,.7-i*.06,.6)
boom(z+3.4,.6)
for i in range(23):click(T('e5',1)+.2+i*.07,.5,rg.uniform(-.6,.6));put(bell(62+int(rg.integers(24)),.8),T('e5',1)+.35+i*.07,.018,rg.uniform(-.6,.6),.5)
# lamp wall: a rush of small clicks
kk=CUT['wall']
while kk<CUT['crowd2']-.4:click(kk,.10*rg.random()+.03,rg.uniform(-.9,.9));kk+=rg.exponential(.035)
half(20,T('g1',2)+.95,1.3);boom(T('g1',2)+.95,.5)
x=T('g2',1)+1.35;boom(x,1.1);put(bell(65,4),x+.1,.07,0,.8);put(bell(72,4),x+.35,.05,.1,.8)
sf.write('out/music.wav',music/abs(music).max()*.8,SR)
tt=np.arange(N)/SR
ir=rg.standard_normal((int(3.2*SR),2))*np.exp(-np.arange(int(3.2*SR))/SR*2.1)[:,None];ir=lp(hp(ir,180),5200);ir/=np.sqrt((ir**2).sum(0))
mus=dry+np.stack([fftconvolve(wet[:,c],ir[:,c])[:N] for c in(0,1)],1)*.9
e=np.sqrt(np.maximum(lp(vo**2,4,1),0));e/=np.percentile(e,95);mus*=(1-.5*np.clip(e*1.6,0,1))[:,None]
v=hp(vo,75);v=v+.18*hp(v,3500);v/=np.sqrt((v[np.abs(v)>.01]**2).mean());v*=.125
mus*=.043/np.sqrt((mus**2).mean());mus*=np.minimum(1,np.clip((D-tt)/2.2,0,1))[:,None]
mix=mus+v[:,None]+.04*np.stack([fftconvolve(v,ir[:,c])[:N] for c in(0,1)],1)
g=10**(3/20);mix*=g;lim=.74;mix=np.where(np.abs(mix)>.6,np.sign(mix)*(.6+(lim-.6)*np.tanh((np.abs(mix)-.6)/(lim-.6))),mix)
sf.write('out/mix.wav',mix,SR,subtype='PCM_24');print(abs(mix).max())
