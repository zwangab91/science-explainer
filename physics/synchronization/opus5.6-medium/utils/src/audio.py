# sound: every metronome click, clock tick and heartbeat is placed at the moment the simulation gives; music is synthesized
import json,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve,resample_poly
SR=48000;TL=json.load(open('web/timeline.json'));D=TL['dur'];N=int(D*SR);rg=np.random.default_rng(4);L={l['i']:l for l in TL['lines']};maps=json.load(open('web/maps.json'))
T=lambda i,k=0:L[i]['t1'] if k<0 else L[i]['s'][k]
vo,_=sf.read('out/vo.wav');vo=resample_poly(vo,2,1);vo=np.pad(vo,(0,max(0,N-len(vo))))[:N]
f=lambda m:440*2**((m-69)/12)
def flt(x,c,t,o=2):return sosfilt(butter(o,c,t,fs=SR,output='sos'),x,axis=0)
lp=lambda x,c,o=2:flt(x,c,'low',o);hp=lambda x,c,o=2:flt(x,c,'high',o)
def bus():return np.zeros((N,2))
dry,wet,ck=bus(),bus(),bus()
def put(x,t,g=1,pan=0,w=.4,b=None):
    i=int(t*SR)
    if i>=N or i<0:return
    x=x[:N-i];s=np.stack([x*np.sqrt((1-pan)/2),x*np.sqrt((1+pan)/2)],1)*g*1.41
    if b is not None:b[i:i+len(x)]+=s;return
    dry[i:i+len(x)]+=s*(1-w*.5);wet[i:i+len(x)]+=s*w
def noise(d,lo,hi):return flt(rg.standard_normal(int(d*SR)),[lo,hi],'band')
def click(fr,q=1.):     # small wooden-box metronome
    n=int(.09*SR);t=np.arange(n)/SR;x=sum(a*np.sin(2*np.pi*fr*r*t+p)*np.exp(-t*k) for r,a,k,p in((1,1,75,0),(1.83,.6,120,1),(3.1,.45,210,2),(.41,.5,60,.5)))+.9*noise(.09,1800,9000)*np.exp(-t*420);return x*np.minimum(1,t/.0004)
CK=[click(1150*2**(rg.uniform(-3.2,3.2)/12)) for _ in range(24)]
odd=click(2300)
for k,a,b,s0,s1 in maps:
    J=json.load(open(f'web/sim/{k}.json'));r=(s1-s0)/(b-a);n=len(J)
    for i,q in enumerate(J):
        for s in q:
            t=a+(s-s0)/r
            if a<=t<b:
                g=(.105 if n==24 else .30)*(1+.15*rg.normal());c=CK[i]
                if k in('s','p'):c=CK[0] if i==0 else CK[7]
                if k=='o' and i==11:c=odd;g*=1.9
                put(c,t,g*(.75 if r<.9 else 1),(((i%8)-3.5)/5 if n==24 else (.45 if i==0 and n==2 else -.45 if n==2 else 0)),b=ck)
# a level for the crowd: many clicks at the same instant would clip
# clocks
hz=np.fromfile('web/sim/huy.bin',np.float32).reshape(-1,3);h2=len(hz)//2
def tock(fr):n=int(.12*SR);t=np.arange(n)/SR;return (np.sin(2*np.pi*fr*t)*np.exp(-t*60)+.5*np.sin(2*np.pi*fr*2.6*t)*np.exp(-t*110)+.6*noise(.12,900,5000)*np.exp(-t*260))*np.minimum(1,t/.0006)
t30=T('e2')+2.4
for a,b,o in((T('e1')-.4,T('e2')-.25,0),(T('e2')-.25,t30,0),(t30,T('e3')-.3,h2)):
    off=.05 if a==T('e2')-.25 else 0
    for i in(0,1):
        x=hz[o:o+h2,i];z=np.where(np.sign(x[1:])!=np.sign(x[:-1]))[0]/120
        for s in z:
            if a+s-off<b:put(tock(720 if i else 560),a+s-off,.11,.4*(1 if i else -1),b=ck)
w0=np.sqrt(98.1/2.286)*.8;te=T('e4',1)-.15
for a,b in((T('e4')-.25,te),(te,T('f1')-.45)):
    for n in range(200):
        t=(n+.5)*np.pi/w0
        if a<t<b:put(tock(560),t,.09,-.4,b=ck);put(tock(720),t,.09,.4,b=ck)
# heart: beats of the drawn heart, then beats of the pooled cells
def thump(g=1):n=int(.35*SR);t=np.arange(n)/SR;return np.sin(2*np.pi*(52*t+2.2*(1-np.exp(-t*30))))*np.exp(-t*13)*np.minimum(1,t/.004)*g
tz=T('g1',1)+.75;t=T('g1')-.6
while t<tz-.1:put(thump(),t+.10,.34,0,.2);put(thump(.6),t+.40,.34,0,.2);t+=.95
C=np.fromfile('web/sim/cells.bin',np.float32).reshape(-1,2200)
Z=np.exp(2j*np.pi*C).mean(1)
for i in range(1,len(C)):
    t=T('g1')-1.0+i/30
    if tz<t<T('z1')-.5:
        m=np.floor(C[i])-np.floor(C[i-1]);k=int(m.sum())
        for q in np.where(m>0)[0][::14]:put(np.sin(2*np.pi*(330+q%260)*np.arange(1800)/SR)*np.exp(-np.arange(1800)/300),t+rg.random()/30,.010,rg.uniform(-.7,.7),.6)
        if abs(Z[i])>.35 and np.angle(Z[i-1])<0<=np.angle(Z[i]) and np.angle(Z[i])<1:put(thump(),t,.36*abs(Z[i]),0,.2);put(thump(.6),t+.3,.36*abs(Z[i]),0,.2)
# fireflies: a soft glassy grain for each flash near the front
J=json.load(open('web/sim/fly.json'))
def gl(m,d=.5):n=int(d*SR);t=np.arange(n)/SR;return (np.sin(2*np.pi*f(m)*t)+.3*np.sin(2*np.pi*f(m)*2.01*t))*np.exp(-t*9)*np.minimum(1,t/.004)
G=[gl(m) for m in(79,81,84,86,88,91,93,96)]
for a,b,s0 in((T('f1')-.45,T('f2')-.35,16.55),(T('f3')-.35,T('g1')-.6,0),(T('z2')-.25,T('z2',2)-.15,22.77)):
    for i in range(0,1000,9):
        for s in J['F'][i]:
            t=a+s-s0
            if a<=t<b:put(G[i%8],t,.0075,np.clip(J['P'][i][0]/12,-.9,.9),.8)
def night(a,b,g=1):
    d=b-a;n=int(d*SR);tt=np.arange(n)/SR;e=np.minimum(1,np.minimum(tt/.6,(d-tt)/.6));x=.5*lp(rg.standard_normal(n),420)
    for fr,r,ph in((4300,.93,0),(4720,1.13,.4),(3900,.71,.2)):
        u=(tt*r+ph)%1;x+=.05*np.sin(2*np.pi*fr*tt)*(u<.42)*np.clip(np.sin(2*np.pi*34*tt),0,1)*np.sin(np.pi*np.clip(u/.42,0,1))
    put(x*e,a,.05*g,.2,.2)
night(T('f1')-.6,T('f2')-.2,1);night(T('f3')-.5,T('g1')-.4,1);night(T('z2')-.4,T('z2',2)+.2,.7)
# the lamp test
G0=1.5;F2=T('f2');kA=T('f2',1);kB=T('f2',2)
for a,fl,la in((F2-.35,[.55,2.05],[2.6]),(kA-.55,[.55,2.05,.55+2*G0-.24],[.55+2*G0-.38]),(kB-.35,[.45,.45+G0+.26],[.75])):
    for v in fl:put(gl(88,.7),a+v,.055,-.4,.7)
    for v in la:put(gl(76,.5),a+v,.05,.45,.5)
# music
def piano(m,d=4,b=1):
    t=np.arange(int(d*SR))/SR;y=0
    for k in range(1,9):
        fr=f(m)*k*np.sqrt(1+.0004*k*k)
        if fr<16000:y=y+np.sin(2*np.pi*fr*t+k)*(b*.55)**(k-1)/k**.6*np.exp(-t*(1.0+.55*k)*(f(m)/300)**.4)
    return y*np.minimum(1,t/.006)*np.minimum(1,(d-t)/.3)
def pad(ms,d):
    t=np.arange(int((d+3)*SR))/SR;Q=np.zeros((len(t),2))
    for m in ms:
        for k,(dt,c) in enumerate([(-.07,0),(.06,1),(0,0),(.02,1)]):
            fr=f(m+dt);ph=rg.random()*6;Q[:,c]+=sum(np.sin(2*np.pi*fr*h*t+ph*h)/h**1.7 for h in range(1,7))*(1+.15*np.sin(2*np.pi*(.11+.03*k)*t+ph))
    return Q*(np.minimum(1,t/2.5)*np.clip((d+3-t)/3,0,1))[:,None]/len(ms)
C={'Am':[33,57,60,64,71],'F':[29,53,57,60,67],'C':[36,55,60,64,67],'G':[31,55,59,62,69],'Em':[28,52,55,59,66],'Dm':[38,53,57,62,64],'D':[38,54,57,62,66],'Bm':[35,54,59,62,66]}
S=[(T('h4')-.6,T('a1')-.3,['Am','F'],.6,0),(T('a1')-.3,T('b1')-.35,['Dm','Am'],.55,0),(T('b1')-.35,T('c1')-.3,['C','G','Am','F'],.65,1),(T('c1')-.3,T('c2')-.35,['F','C','Dm'],.7,1),(T('c2')-.35,T('c3',1)-.2,['Am','G'],.75,0),(T('c3',1)-.2,T('d1')-.35,['F','C','G','C'],.85,1),(T('d1')-.35,T('d2',1),['Am','Em'],.6,1),(T('d2',1),T('d3')-.35,['F','G'],1.0,2),(T('d3')-.35,T('e1')-.4,['Am'],.6,0),(T('e1')-.4,T('e2'),['Dm','Am'],.75,0),(T('e2'),T('e3')-.3,['F','Dm'],.75,0),(T('e3')-.3,T('e4')-.25,['Am','Em'],.8,1),(T('e4')-.25,T('f1')-.45,['Dm','F','C'],.8,1),(T('f1')-.45,T('f2')-.35,['Am','F','C'],1.0,1),(T('f2')-.35,T('f3')-.35,['Dm','Am','F'],.65,0),(T('f3')-.35,T('f3',-1),['Am','F'],.8,1),(T('f3',-1),T('g1')-.6,['F','G'],1.2,2),(T('g1')-.6,T('z1')-.5,['C','Am','F'],.8,0),(T('z1')-.5,T('z2')-.25,['F','C','G'],.85,1),(T('z2')-.25,D,['Am','F','C'],.95,0)]
for a,b,ch,g,arp in S:
    d=(b-a)/len(ch)
    for i,c in enumerate(ch):
        t0=max(0,a+i*d);V=C[c];p=lp(pad(V[1:],d),700+900*g);j=int(t0*SR);n=min(len(p),N-j);wet[j:j+n]+=p[:n]*.05*g;dry[j:j+n]+=p[:n]*.04*g
        tt=np.arange(int((d+1)*SR))/SR;put((np.sin(2*np.pi*f(V[0]+12*(V[0]<32))*tt)+.35*np.sin(4*np.pi*f(V[0])*tt))*np.minimum(1,tt/1)*np.clip((d+1-tt)/1.5,0,1),t0,.06*g,0,.1)
        if arp:
            st=.75 if arp==1 else .5;pat=[1,3,2,4,3,2,4,3]
            for k in range(int(d/st)):
                if arp==1 and k%4==3:continue
                put(piano(V[pat[k%8]]+12*(k%8==5),3.2,.8),max(0,t0+k*st),(.045 if arp==1 else .032)*(1+.3*(k%4==0)),.5*np.sin(k*1.1),.6)
        else:put(piano(V[2]+12,5,.7),t0+.05,.055,-.2,.8);put(piano(V[3]+12,5,.7),t0+d*.5,.04,.25,.8)
def boom(t,g=1):
    d=2.2;tt=np.arange(int(d*SR))/SR;put(np.sin(2*np.pi*(48*tt+14*(1-np.exp(-tt*9))))*np.exp(-tt*2.6),t,.22*g,0,.35)
def whoosh(t,g=1,d=1.8,lo=150,hi=1800):
    n=noise(d,lo,hi);q=np.linspace(0,1,len(n));put(n*np.sin(np.pi*q**.7)**2,t-d*.4,.12*g,0,.5)
ti=T('h1',-1)+.35;put(sum(piano(m,6,.8) for m in(48,60,67,72,76)),ti+.1,.055,0,.7);boom(ti,.7);whoosh(T('a1')+1.7,.7);whoosh(T('e1')-.3,.6);whoosh(T('f1')-.3,.6,2.4);whoosh(T('g1')-.5,.5)
# rolling cans
n=int(1.9*SR);q=np.linspace(0,1,n);put(noise(1.9,180,1500)[:n]*np.sin(np.pi*q)*(1+.6*np.sin(2*np.pi*np.cumsum(4+9*q)/SR)),T('a1')+1.0,.10,.2,.3);tt=np.arange(int(.3*SR))/SR;put(np.sin(2*np.pi*(85*tt))*np.exp(-tt*16)+.3*noise(.3,200,1500)*np.exp(-tt*30),T('a1')+2.32,.30,0,.3)
tt=np.arange(N)/SR
ir=rg.standard_normal((int(3.2*SR),2))*np.exp(-np.arange(int(3.2*SR))/SR*2.1)[:,None];ir=lp(hp(ir,180),5200);ir/=np.sqrt((ir**2).sum(0))
rm=rg.standard_normal((int(.5*SR),2))*np.exp(-np.arange(int(.5*SR))/SR*13)[:,None];rm=hp(rm,250);rm/=np.sqrt((rm**2).sum(0))
mus=dry+np.stack([fftconvolve(wet[:,c],ir[:,c])[:N] for c in(0,1)],1)*.9
ck=ck+.22*np.stack([fftconvolve(ck[:,c],rm[:,c])[:N] for c in(0,1)],1);ck=.42*np.tanh(ck/.42)
e=np.sqrt(np.maximum(lp(vo**2,4,1),0));e/=np.percentile(e,95);du=np.clip(e*1.6,0,1)[:,None]
tt=np.arange(N)/SR;ga=np.interp(tt,[0,T('a2',2)-.5,T('b1'),T('z2',2)-1,T('z2',2)+.5],[1.9,1.9,.85,.85,1.6])[:,None]
mus*=1-.45*du;ck*=ga*(1-.62*du)
v=hp(vo,75);v=v+.18*hp(v,3500);v/=np.sqrt((v[np.abs(v)>.01]**2).mean());v*=.125
mus*=.040/np.sqrt((mus**2).mean())
mix=mus+ck*.95+v[:,None]+.04*np.stack([fftconvolve(v,ir[:,c])[:N] for c in(0,1)],1)
mix*=np.minimum(1,np.clip((D-tt)/1.2,0,1))[:,None]
mix*=10**(3/20);lim=.74;mix=np.where(np.abs(mix)>.6,np.sign(mix)*(.6+(lim-.6)*np.tanh((np.abs(mix)-.6)/(lim-.6))),mix)
mix*=.88;sf.write('out/mix.wav',mix,SR,subtype='PCM_24');print(abs(mix).max())
