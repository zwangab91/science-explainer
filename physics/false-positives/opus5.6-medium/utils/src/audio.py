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

CU=json.load(open('web/cues.json'))
B=[(0,'h1',3,['Am'],.45,0),(None,'h3',0,['F','Dm'],.55,0),(None,'h3',1,['Em'],.6,0),(None,CU['tT'],0,['Am'],.6,0),(None,'d1',0,['C'],1.15,1),(None,'a1',0,['Dm','Am','F','G'],.7,1),(None,'a2',0,['Am','F'],.9,1),(None,'a3',0,['C','Em'],.7,0),(None,'a4',0,['Am','F'],.75,1),(None,'a5',0,['Dm','F'],1.0,2),(None,'a6',0,['C','G'],.8,1),(None,'a6',3,['Am'],.75,0),(None,'b1',0,['F','G'],.9,1),(None,'b1',2,['C','Am'],.75,1),(None,'b2',0,['F','G'],1.05,2),(None,'c1',0,['Dm','Em','Am'],.7,0),(None,'c1',2,['Dm'],.55,0),(None,'e1',0,['F','C'],.7,1),(None,'e2',0,['C','G','F'],.85,1),(None,'f1',0,['Am','F'],.9,1),(None,'f1',2,['Dm','G'],.75,1),(None,'f2',0,['C','Am'],.95,2),(None,'f2',2,['Dm'],.6,0),(None,'g1',0,['F','G','Am'],.9,2),(None,'z1',0,['Fl','Em','Dm'],.65,0),(None,'z2',0,['F','G'],.85,1),(None,D,0,['C','F','C'],1.2,2)]
S=[];pv=0
for _,i,k,ch,g,arp in B:
    e=i if not isinstance(i,str) else T(i,k)-.4
    S.append((pv,e,ch,g,arp));pv=e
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
def beep(t,g=1):
    d=.32;tt=np.arange(int(d*SR))/SR;put((np.sin(2*np.pi*3100*tt)+.25*np.sin(2*np.pi*6200*tt))*np.minimum(1,np.minimum(tt/.004,(d-tt)/.01)),t,.030*g,.15,.35)
def lamp(t,g=1,pan=0,m=None):put(bell(m or [72,74,76,79,81,84][rg.integers(6)],1.8),t,.035*g,pan,.7)
tk=T('h1',3);whoosh(tk-.1,.7);ph(tk+.5,76,1.0);boom(tk+.6,.5)
boom(T('h2')+1.0,.4);swallow(T('h3',1)+.25,.9);boom(T('h3',1)+.8,.9);ph(T('h3',1)+.85,69,1)
whoosh(CU['tT']+.3,1.2);boom(CU['tT']+.5,.8);ph(CU['tT']+.7,72,1.1)
for k in range(14):lamp(T('d1',2)+.5+k*.09,.5,rg.uniform(-.6,.6))
for k in range(11):lamp(T('d1',4)+.2+k*.08,.6,rg.uniform(-.6,.6),[79,83,86,91][k%4])
whoosh(T('a1',1)-1.2,1.2,3.5)
for k in range(10):lamp(T('a2',1)+.15+k*.19,1.0,rg.uniform(-.6,.6),[60,64,67,72][k%4])
def sweep(a,b,n,g=1):
    r=noise(b-a+.8,300,2600);q=np.linspace(0,1,len(r));put(r*np.sin(np.pi*q)**1.2,a-.2,.075*g,0,.6)
    for t in np.sort(rg.uniform(a,b,n)):lamp(t+.1,.42*g,rg.uniform(-.8,.8))
sweep(CU['sA'],CU['sB'],48,1)
t=T('a5')-.3
while t<T('a5',1)+3.2:
    for _ in range(3 if t<T('a5',1)-.3 else 7):step(t+rg.uniform(-.2,.2),rg.uniform(.25,.6),rg.uniform(-.7,.7))
    t+=.30
for k in range(4):lamp(T('a5',3)-.1+k*.62,.8,[-.4,.4,.2,-.2][k],76+k)
for k in range(10):lamp(T('a6',1)+.4+k*.1,.9,rg.uniform(-.5,.5),[57,60,64,69][k%4])
for k in range(24):lamp(T('a6',3)+.25+k*.04,.35,rg.uniform(-.7,.7),[79,81,84,88][k%4])
boom(T('a6',5),.7);whoosh(T('b1',2)-.8,1.0,3);boom(T('b1',3)+.3,.5)
ph(T('b2',2),76,1);whoosh(T('b2',3),.9);boom(T('b2',4),.8)
fr=noise(CU['c3']-CU['c2'],60,900);e=np.minimum(1,np.minimum(np.linspace(0,10,len(fr)),np.linspace(10,0,len(fr))));put(fr*e,CU['c2'],.10,-.2,.3)
crk=(rg.random(len(fr))>.9990)*rg.random(len(fr));put(flt(fftconvolve(crk,np.exp(-np.arange(500)/60))[:len(fr)],900,'high')*e,CU['c2'],.35,-.2,.3)
t=CU['B0']
while t<CU['beepEnd']-1.2:
    for x in(0,.5,1.0):beep(t+x)
    t+=2.2
ss=noise(5,3000,9000);put(ss*np.minimum(1,np.minimum(np.linspace(0,8,len(ss)),np.linspace(4,0,len(ss)))),CU['c3'],.012,-.2,.3)
ph(T('e1',2)+.2,69,1);whoosh(T('e1',3)-.2,.7);boom(T('e1',3)+.1,.5);ph(T('e1',4)+.6,79,1);ph(T('e1',6),84,.8)
t=T('e2',1)+.1
while t<T('e2',1)+.1+7/1.36:step(t,1.1,-.1);t+=.617
ph(T('e2',1)+.1+7/1.36,76,1.2);boom(T('e2',1)+.1+7/1.36,.4)
sweep(CU['qa'],CU['qb'],0,.9)
for k in range(10):lamp(T('f1',2)+.1+k*.08,.9,rg.uniform(-.5,.5),[57,60,64,69][k%4])
ph(T('f1',3)+1.9,88,1.1,-.3);boom(T('f1',4)+1.0,.6)
for k in range(40):lamp(T('f2',2)+1+k*.058,.35,rg.uniform(-.8,.8),[60,64,67,72,76][k%5])
sweep(CU['q0'],CU['q0']+2.2,30,.8);boom(T('f2',5)+.9,.6)
for k in range(22):lamp(CU['mam']+k*.065,.45,rg.uniform(-.7,.7))
for k in range(5):lamp(T('g1',2)+.3+k*.09,1.0,rg.uniform(-.4,.4),[60,64,67,72,76][k])
for k in range(16):lamp(T('g1',4)+.1+k*.05,.35,rg.uniform(-.7,.7),[79,84,88][k%3])
ph(T('z1',1),76,.9);ph(T('z1',2),81,1);whoosh(T('z2')+.6,1.1,4)
for k in range(26):lamp(T('z2')+2+k*.06,.4,rg.uniform(-.7,.7),[72,76,79,84][k%4])
ph(D-3.6,72,1.1)
tt=np.arange(N)/SR
ir=rg.standard_normal((int(3.2*SR),2))*np.exp(-np.arange(int(3.2*SR))/SR*2.1)[:,None];ir=lp(hp(ir,180),5200);ir/=np.sqrt((ir**2).sum(0))
mus=dry+np.stack([fftconvolve(wet[:,c],ir[:,c])[:N] for c in(0,1)],1)*.9
e=np.sqrt(np.maximum(lp(vo**2,4,1),0));e/=np.percentile(e,95);mus*=(1-.5*np.clip(e*1.6,0,1))[:,None]
v=hp(vo,75);v=v+.18*hp(v,3500);v/=np.sqrt((v[np.abs(v)>.01]**2).mean());v*=.125
mus*=.043/np.sqrt((mus**2).mean());mus*=np.minimum(1,np.clip((D-tt)/2.2,0,1))[:,None]
mix=mus+v[:,None]+.04*np.stack([fftconvolve(v,ir[:,c])[:N] for c in(0,1)],1)
g=10**(3/20);mix*=g;lim=.74;mix=np.where(np.abs(mix)>.6,np.sign(mix)*(.6+(lim-.6)*np.tanh((np.abs(mix)-.6)/(lim-.6))),mix)
sf.write('out/mix.wav',mix,SR,subtype='PCM_24');print(abs(mix).max())
