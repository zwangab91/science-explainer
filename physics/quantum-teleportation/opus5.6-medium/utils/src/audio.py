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
C={'Am':[33,57,60,64,71],'F':[29,53,57,60,67],'C':[36,55,60,64,67],'G':[31,55,59,62,69],'Em':[28,52,55,59,66],'Dm':[38,53,57,62,64],'Fl':[29,57,60,64,71],'Bb':[34,53,58,62,65],'D':[38,54,57,62,66]}
title=T('a3',-1)+.45
S=[(0,title,['Am','F','C','G'],.75,1),(title,T('b1')-.35,['C'],1.2,1),(T('b1')-.35,T('b4')-.4,['F','C','Dm','Am'],.75,1),(T('b4')-.4,T('c1')-.4,['Dm','Em','Am'],.65,0),(T('c1')-.4,T('d1')-.4,['F','G','Am','C'],.85,2),(T('d1')-.4,T('d2')-.4,['Dm','Em'],.75,2),(T('d2')-.4,T('d5')-.5,['F','G','C'],1.0,1),(T('d5')-.5,T('e1')-.4,['Am','F'],.7,0),(T('e1')-.4,T('f1')-.3,['Dm','G','Em','Am'],.75,2),(T('f1')-.3,T('f2')-.3,['Em','Am'],.6,0),(T('f2')-.3,T('f4')-.3,['Dm','F','G'],.8,2),(T('f4')-.3,T('g1')-.4,['Am','F','C'],1.05,1),(T('g1')-.4,T('g3')-.3,['Dm','Am'],.65,0),(T('g3')-.3,T('h0')-.4,['F','G','C'],.85,1),(T('h0')-.4,T('i1')-.4,['Am','F','C','G','Dm','F','G'],.85,2),(T('i1')-.4,T('j1')-.4,['Dm','Bb','Am'],.7,0),(T('j1')-.4,T('j4')-.2,['F','Em','Dm'],.9,1),(T('j4')-.2,D,['G','C','C'],1.15,1)]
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
def chime(t,m,pan=0,g=1):
    for i,k in enumerate([0,7,12]):put(bell(m+k,3),t+i*.05,.05*g,pan,.7)
def whoosh(t,g=1,d=1.8):
    n=noise(d,150,1800);q=np.linspace(0,1,len(n));put(n*np.sin(np.pi*q**.7)**2,t-d*.4,.12*g,0,.5)
tt=np.arange(N)/SR;A=lambda *a:chime(*a)
wnd=lp(hp(noise(D,120,900)[:N] if True else 0,120),900);wenv=np.interp(tt,[0,.5,4.6,5.2],[0,1,1,0]);dry+=(wnd*wenv*.05)[:,None]
def tick(t,m=88,g=1,p=0):put(bell(m,.35),t,.03*g,p,.35)
def hum(t,d,m=45,g=1):
    n=np.arange(int(d*SR))/SR;put(sum(np.sin(2*np.pi*f(m+q)*n)*k for q,k in[(0,1),(12.05,.5),(19,.25)])*np.sin(np.pi*np.clip(n/d,0,1))**.7,t,.03*g,0,.5)
hum(1.0,4.2,50);whoosh(T('a1')+4.05);whoosh(T('a3')-.25)
whoosh(title,1.2);A(title+1.8,72,.3,1.1);A(title+.4,64,-.3,.7);whoosh(T('b1',1)-.12,.6)
snap=T('b5',1)+2.0;A(snap,79,-.2,1.1);tick(T('b5')+.7);x=T('b6',1)+.95;put(bell(47,.8),x,.09,.2,.3);put(bell(46,.8),x+.03,.07,.2,.3)
A(T('c1')+.9,76,0,.8);whoosh(T('c1',1)-.4,.8);hum(T('c1',1)-.5,4,57)
s0=T('c2',1)+.15;dt=(T('c2',-1)+.35-s0)/3
for i in range(3):A(s0+dt*(i+.4),72+2*i,-.6,.7);A(s0+dt*(i+.4),65+2*i,.6,.7)
hum(T('d1',2)+1.4,T('d2')+1.0-T('d1',2)-1.4,52,1.3);A(T('d2')+1.0,76,0,1.4);whoosh(T('d2')+.9,.7)
A(T('d3',1)+1.3,67,.1,.6);A(T('d3',3)+1.3,72,.5,1);whoosh(T('d4')-.4,.8);A(T('d4')+.5,84,0,.8)
for i in range(4):tick(T('e1',2)+i*.28,76+3*i,1.3,-.5+i*.33)
for k in range(3):t=T('e2',1)+1.75+k*1.05;whoosh(t+.3,.45,1.0);A(t+.9,[69,65,62][k],-.1+.3*k,.6)
A(T('f1',1)+2.2,57,0,.9)
for i in range(22):tick(T('f1',2)+.5+i/7,[72,65][int(rg.random()*2)],.55,0)
tick(T('f2')-.2,79,1.2);tick(T('f2'),84,1.2);hum(T('f3')-.2,7.5,45,1)
for i in range(14):tick(T('f3')+i*(T('f3',-1)-T('f3')-.4)/14,91,.6,-.7+i*.1)
tick(T('f4')-.1,79,1.2);tick(T('f4')+.1,84,1.2);h0=T('f4',1)+.75;whoosh(h0+.8,1.1,2.2);A(h0+1.9,72,0,1.7);A(h0+1.95,79,0,1.2);A(T('f5',1)+1.0,76,0,1)
A(T('g1',1)+.1,57,-.4,.9);A(T('g2',1)+1.05,72,.5,1);whoosh(T('g3',3)-.2,.6)
whoosh(T('h0')-.35);A(T('h0',2)+.4,76,.2,.9);A(T('h1')+3.0,76,.5,.9)
for t,m in[(T('h2')+1.4,60),(T('h2',2)+.85,72),(T('h2',3)+1.7,67)]:A(t,m,0,.7)
whoosh(T('h3')-.35);whoosh(T('h4')-.35);A(T('h4',2)+.9,79,.4,.9)
kA=T('i1',2)+.5
for i in range(46):put(bell(72+[0,2,4,7,9][int(rg.random()*5)]+12*int(rg.random()*2),.9),kA+rg.random()*3.2,.012,rg.random()*1.6-.8,.7)
whoosh(kA+.6,1.1,2.6);on=T('j4')+2.75;A(on+.4,72,0,1.8);A(on+.5,79,0,1.3);A(on+.6,84,0,1.0);whoosh(on+.2,1)
ir=rg.standard_normal((int(3.2*SR),2))*np.exp(-np.arange(int(3.2*SR))/SR*2.1)[:,None];ir=lp(hp(ir,180),5200);ir/=np.sqrt((ir**2).sum(0))
mus=dry+np.stack([fftconvolve(wet[:,c],ir[:,c])[:N] for c in(0,1)],1)*.9
e=np.sqrt(np.maximum(lp(vo**2,4,1),0));e/=np.percentile(e,95);mus*=(1-.5*np.clip(e*1.6,0,1))[:,None]
v=hp(vo,75);v=v+.18*hp(v,3500);v/=np.sqrt((v[np.abs(v)>.01]**2).mean());v*=.125
mus*=.040/np.sqrt((mus**2).mean());mus*=np.minimum(1,np.clip((D-tt)/2.2,0,1))[:,None]
mix=mus+v[:,None]+.04*np.stack([fftconvolve(v,ir[:,c])[:N] for c in(0,1)],1)
from scipy.signal import resample_poly
from scipy.ndimage import minimum_filter1d,uniform_filter1d
mix=mix*10**(3/20);lim=.74
tp=np.abs(resample_poly(mix,4,1,axis=0)).max(1)[:4*len(mix)].reshape(-1,4).max(1)
w=int(.006*SR)|1;gr=uniform_filter1d(minimum_filter1d(np.minimum(1,lim/np.maximum(tp,1e-9)),2*w+1),w);gr=np.minimum(gr,minimum_filter1d(gr,3));mix=mix*gr[:,None]
sf.write('out/mix.wav',mix,SR,subtype='PCM_24');print(abs(mix).max())
