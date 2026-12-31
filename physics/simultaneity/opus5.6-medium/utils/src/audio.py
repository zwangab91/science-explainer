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
title=T('h5',-1)+.5
S=[(0,title,['Am','F'],.5,0),(title,T('a1')-.4,['C'],1.15,1),(T('a1')-.4,T('b1')-.5,['Am','F','C','G'],.75,2),(T('b1')-.5,T('b3')-.5,['Dm','Am','F'],.7,0),(T('b3')-.5,T('b4')-.4,['C','G'],.8,1),(T('b4')-.4,T('c1')-.4,['Em'],.6,0),(T('c1')-.4,T('c4')-.3,['Am','F','G'],.8,2),(T('c4')-.3,T('e1')-.6,['C','G','Am','F','Fl'],.9,2),(T('e1')-.6,T('f1')-.5,['C','Em','F','G','Am'],.85,1),(T('f1')-.5,T('g1')-.5,['Dm','F','G'],.75,2),(T('g1')-.5,T('g3')-.5,['Am','F','C','G'],.85,1),(T('g3')-.5,T('z1')-.6,['Fl','Em'],.8,0),(T('z1')-.6,D,['F','G','C','C'],1,1)]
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
def thunder(t,g=1,pan=0):
    n=int(5*SR);tt=np.arange(n)/SR;x=rg.standard_normal(n);cr=hp(x,900)*np.exp(-tt*16)*.5;ro=lp(rg.standard_normal(n),130,3)*8*np.exp(-tt*.9)*(.6+.4*np.abs(np.interp(tt,np.arange(0,5.2,.13),rg.random(40))));put((cr+ro*np.minimum(1,tt/.01)*.45),t,.22*g,pan,.45)
def chime(t,m,pan=0,g=1):
    for i,k in enumerate([0,7,12]):put(bell(m+k,3),t+i*.05,.05*g,pan,.7)
def whoosh(t,g=1,d=1.8):
    n=noise(d,150,1800);q=np.linspace(0,1,len(n));put(n*np.sin(np.pi*q**.7)**2,t-d*.4,.12*g,0,.5)
# rain bed: only in the first second (then the world slows) and on the ordinary train
r=hp(noise(D,500,9000),500);r=r[:N];tt=np.arange(N)/SR
env=np.interp(tt,[0,.3,T('h1')+.1,T('h1')+1.5,T('b3')-.5,T('b3')+.3,T('b4')-.6,T('b4')-.1],[0,1,1,0,0,.8,.8,0]);dry+=(r*env*.030)[:,None]
thunder(T('h1'),1.15,-.5);thunder(T('h1')+.012,1.15,.5)
A=lambda *a:chime(*a)
A(T('h3')+1.4,72,0,.7);A(T('h4')+1.9,76,.4,.7);whoosh(title,1.2);chime(title+.1,72,0,1.1)
thunder(T('a2')+.15,.7,-.6);thunder(T('a2')+.16,.7,.6)
A(T('a3',2)+.9,72,-.4);A(T('a3',2)+.92,76,.4);thunder(T('b1')+.3,.35,0)
tA=T('b1',1)+.7;A(tA,76,.4);tb=T('b1',2)+1.5;A(tb,69,-.4)
def tick(t):x=noise(.12,300,2600);put(x*np.exp(-np.arange(len(x))/SR*45),t,.5,0,.2)
t0b=T('b3',1)-.7;tick(t0b+2);tick(t0b+6)
whoosh(T('c1')-.4);A(T('c3')+.9,76,.3);thunder(T('c4',1)+.4,.75,.6);thunder(T('c5',1)+.1,.75,-.6)
A(T('c6',1)-.2+0,72,-.3,.8);whoosh(T('e1')-.4)
for i in range(15):put(bell(60+[0,2,4,7,9][i%5]+12*(i//5),1.2),T('e1',1)-.2+(T('e1',2)-T('e1',1)-.2)*(i+.5)/15,.022,(i-7)/9,.6)
A(T('e2',1)+.3,72,0);
A(T('e3',1)+.8,76,.4);A(T('e3',-1)-.3,69,-.4);A(T('e4',1)+1.0,69,-.4);A(T('e4',1)+3.2,76,.4)
whoosh(T('g1')-.4)
s0=T('g2',1)+.8;s1=T('g2',1)+6.2
for i in range(24):put(bell(84,.4),s0+(s1-s0)*i/24,.018,0,.4)
A(s1+.1,67,0);whoosh(T('g3')-.5);A(T('g3',3)+.1,72,-.4,.8);A(T('g3',3)+1.1,76,.4,.8);whoosh(T('z1')-.5);A(T('z2',3)+1.6,72,0,1.2)
ir=rg.standard_normal((int(3.2*SR),2))*np.exp(-np.arange(int(3.2*SR))/SR*2.1)[:,None];ir=lp(hp(ir,180),5200);ir/=np.sqrt((ir**2).sum(0))
mus=dry+np.stack([fftconvolve(wet[:,c],ir[:,c])[:N] for c in(0,1)],1)*.9
e=np.sqrt(np.maximum(lp(vo**2,4,1),0));e/=np.percentile(e,95);mus*=(1-.5*np.clip(e*1.6,0,1))[:,None]
v=hp(vo,75);v=v+.18*hp(v,3500);v/=np.sqrt((v[np.abs(v)>.01]**2).mean());v*=.125
mus*=.040/np.sqrt((mus**2).mean());mus*=np.minimum(1,np.clip((D-tt)/2.2,0,1))[:,None]
mix=mus+v[:,None]+.04*np.stack([fftconvolve(v,ir[:,c])[:N] for c in(0,1)],1)
g=10**(3/20);mix*=g;lim=.84;mix=np.where(np.abs(mix)>.6,np.sign(mix)*(.6+(lim-.6)*np.tanh((np.abs(mix)-.6)/(lim-.6))),mix)
sf.write('out/mix.wav',mix,SR,subtype='PCM_24');print(abs(mix).max())
