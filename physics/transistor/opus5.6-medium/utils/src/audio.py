import numpy as np,json,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve,resample_poly
SR=48000;J=json.load(open('app/timeline.json'));L=J['lines'];DUR=J['dur'];N=int((DUR+4)*SR);rng=np.random.default_rng(4);T=lambda i:L[i]['t0'];E=lambda i:L[i]['t1'];MT=json.load(open('app/d/meta.json'))
mus=np.zeros((N,2));fx=np.zeros((N,2));f=lambda m:440*2**((m-69)/12)
def filt(x,fc,b='low',o=2):return sosfilt(butter(o,np.array(fc)/(SR/2),b,output='sos'),x,axis=0)
def add(b,x,t,g=1,p=0):
    i=int(t*SR)
    if i<0:x=x[-i:];i=0
    if x.ndim==1:x=np.stack([x*np.sqrt((1-p)/2),x*np.sqrt((1+p)/2)],1)*1.0
    n=min(len(x),N-i)
    if n>0:b[i:i+n]+=x[:n]*g
def env(n,a,r):t=np.arange(n)/SR;return np.clip(t/a,0,1)*np.clip((n/SR-t)/r,0,1)
def pad(ms,d,br=900):
    n=int(d*SR);t=np.arange(n)/SR;o=np.zeros((n,2))
    for m in ms:
        for c in(0,1):
            for de in(-.05,.04):
                fr=f(m+de*(1+.5*c));ph=rng.random()*6;o[:,c]+=sum(np.sin(2*np.pi*fr*k*t+ph*k+.3*np.sin(.7*t+k))/k**1.6 for k in(1,2,3,4))
    return filt(o,br)*(env(n,2.2,2.6)**1.3)[:,None]
def pluck(m,d=2.2,b=3.):n=int(d*SR);t=np.arange(n)/SR;return sum(np.sin(2*np.pi*f(m)*k*(1+.0004*k*k)*t)*np.exp(-t*(b+k*1.6))/k**1.2 for k in(1,2,3,5))*np.minimum(1,t/.003)
def bell(m,d=3,k=2.):n=int(d*SR);t=np.arange(n)/SR;return (np.sin(2*np.pi*f(m)*t)+.35*np.sin(2*np.pi*f(m)*2.76*t)*np.exp(-t*5))*np.exp(-t*k)*np.minimum(1,t/.004)
def boom(d=2.5,m=42):n=int(d*SR);t=np.arange(n)/SR;return np.sin(2*np.pi*(m*t+18*(1-np.exp(-t*9))/9*2))*np.exp(-t*2.2)*np.minimum(1,t/.005)
def thud(m=70):n=int(.35*SR);t=np.arange(n)/SR;return np.sin(2*np.pi*(m*t+4*(1-np.exp(-t*30))))*np.exp(-t*14)+.15*filt(rng.standard_normal(n),900)*np.exp(-t*40)
def whoosh(d,a,b,pk=.5):
    n=int(d*SR);x=rng.standard_normal((n,2));t=np.linspace(0,1,n);o=np.zeros((n,2));K=8
    for k in range(K):
        fc=a*(b/a)**(k/(K-1));o+=filt(x,[fc*.75,fc*1.3],'band')*np.exp(-((t-k/(K-1))*K*.55)**2)[:,None]
    return o*(np.where(t<pk,(t/pk)**2,((1-t)/(1-pk))**1.5))[:,None]
def tick():n=int(.05*SR);t=np.arange(n)/SR;return np.sin(2*np.pi*rng.uniform(1100,2300)*t)*np.exp(-t*120)
def click():n=int(.09*SR);t=np.arange(n)/SR;return (np.sin(2*np.pi*620*t)+.6*rng.standard_normal(n)*np.exp(-t*300))*np.exp(-t*60)
# ---- music: D major-ish, slow
CH=[[50,57,62,66],[47,54,62,66],[43,55,59,66],[45,52,61,64],[50,57,62,69],[52,55,59,67],[43,50,59,62],[45,57,61,64]]
bar=6.0;k=0;t=0.
tn=T(2)-.2
while t<DUR+2:
    c=CH[k%8];low=t<tn-3;add(mus,pad([c[0]-12]+c,bar+2.6,700 if low else 950),t,.10 if low else .12)
    if t>T(3)-1 and t<DUR-9:
        g=.10 if T(11)<t<T(24) or t>T(28) else .07;seq=[c[1],c[2],c[3],c[2]+12,c[3],c[2],c[1]+12,c[3]]
        for i,m in enumerate(seq):add(mus,pluck(m+12),t+i*bar/8,g*(.8+.3*rng.random()),.5*np.sin(i*1.9+k))
    if T(11)<t<T(24)-3:
        for i in range(4):add(mus,boom(1.2,52),t+i*bar/4,.10)
    t+=bar;k+=1
for i,m in enumerate((62,66,69,74,78,81)):add(mus,bell(m,5,.9),T(2)+1.7+i*.22,.10,-.5+i*.2)
add(fx,boom(4),E(2)-.05,.7);add(fx,whoosh(3.2,900,6500,.6),E(2)-.2,.12)
# ---- effects
sea=filt(rng.standard_normal((int(9*SR),2)),[200,1700],'band');tt=np.arange(len(sea))/SR;add(fx,sea*(env(len(sea),1,2)*(.45+.4*np.sin(2*np.pi*tt/6.5-1.2)))[:,None],0,.10)
add(fx,bell(81,2,3),T(1)+.75,.12);add(fx,bell(86,2,3),T(1)+.87,.10);[add(fx,tick(),T(1)+2.4+i*.045,.05,rng.uniform(-.8,.8)) for i in range(60)]
add(fx,whoosh(2.8,300,3000,.7),T(3)+4.6,.16);[add(fx,bell(74+[0,4,7,12,16][i%5],1.4,4),T(3)+5+i*.2,.035,rng.uniform(-.6,.6)) for i in range(12)]
add(fx,bell(69,2.5,2),T(5)+.6,.12);add(fx,whoosh(1.8,500,2500,.5),T(5)+5.5,.12);add(fx,bell(64,2.5,2),T(6)+.6,.12);add(fx,thud(110),T(6)+5.0,.5);add(fx,bell(76,2,3),T(6)+5.0,.12)
add(fx,whoosh(2.6,60,420,.7),T(8)-.3,.5);add(fx,whoosh(1.8,90,300,.6),E(9)+.1,.25)
add(fx,whoosh(1.2,2500,700,.8),T(10)+3.2,.12);add(fx,bell(93,2,3),T(10)+4.4,.09);add(fx,thud(85),T(10)+8.55,.8);add(fx,bell(57,3,2),T(10)+8.55,.10)
# hum of a charged gate + patter of electrons that get across, both driven by the calculated curves
def gate(name,key,g=1,pan=0):
    m=MT[name];q=np.array(m['ctl'][key])/.65;t=m['t0']+np.arange(m['n'])/24;ts=np.arange(int(m['n']/24*SR))/SR;qq=np.interp(ts,t-m['t0'],q);ph=2*np.pi*np.cumsum(f(45)*(1+.5*qq))/SR
    add(fx,(np.sin(ph)+.4*np.sin(2*ph+.4)+.2*np.sin(3*ph))*qq**1.5,m['t0'],.045*g,pan)
    d=np.diff(q);i=1
    while i<len(d):
        if abs(d[i])>.004 and abs(d[i-1])<=.004:
            j=i
            while j<len(d) and abs(d[j])>.004:j+=1
            ln=max(.9,(j-i)/24+.3);add(fx,whoosh(ln,420,70,.6) if d[i]>0 else whoosh(ln,70,420,.6),t[i],.42*g,pan);i=j
        i+=1
    return t,q
def patter(t,on,r=26,g=.06):
    for a,b in zip(t,on):
        for _ in range(rng.poisson(max(0,b)*r/24)):add(fx,tick(),a+rng.random()/24,g*rng.uniform(.3,1),rng.uniform(-.7,.7))
s=lambda q:np.clip((q-.72)/.2,0,1)
patter(*(lambda t,q:(t,s(q)))(*gate('main','vg')))
ta,qa=gate('and','a',1,-.4);tb,qb=gate('and','b',1,.3);patter(ta,s(np.minimum(qa,qb)));add(fx,thud(95),T(18)+.75,.6);add(fx,click(),T(19)+.15,.35)
n=int((E(19)+3.4-T(19)-2.4)*SR);x=np.sin(2*np.pi*np.cumsum(np.linspace(90,135,n))/SR);add(fx,filt(x+.3*np.sign(x),600)*env(n,.5,.6),T(19)+2.4,.07,.6);add(fx,bell(88,2,2.5),E(19)+3.0,.10,.5)
to,q1=gate('or','a',1,.2);_,q2=gate('or','b',1,-.2);patter(to,s(np.maximum(q1,q2)))
t1,a1=gate('not1','a',1,-.5);t2,a2=gate('not2','a',.8,.5);patter(t2,s(a2),16);patter(t1,s(a1)*(a2>.03),30)
for i in(16,19,20,22):add(fx,bell(74 if i!=22 else 69,3,1.6),E(i)-.35,.09 if i!=16 else 0)
for d,m in((.1,74),(.6,78),(1.0,81)):add(fx,bell(m,2.5,2),T(23)+d,.08)
add(fx,thud(60),T(24)+.1,.4);add(fx,whoosh(3.5,200,2200,.6),T(25)-.3,.2);[add(fx,tick(),T(25)+3+rng.random()*3.4,.04,rng.uniform(-.8,.8)) for i in range(170)]
patter(*(lambda t,q:(t,s(q)))(*gate('fin','a')))
add(fx,bell(62,3,1.6),T(27)+2,.08);[add(fx,tick(),T(28)+4.7+3.2*rng.random()**.8,.06,rng.uniform(-.9,.9)) for i in range(260)];add(fx,whoosh(3.6,150,2500,.7),T(28)+4.5,.2)
patter(*(lambda t,q:(t,s(q)))(*gate('end','vg',.8)))
add(fx,bell(74,2.5,2),E(29)-1.3,.09);add(fx,bell(69,2.5,2),E(29)-.3,.09);sea=filt(rng.standard_normal((int(9*SR),2)),[200,1700],'band');tt=np.arange(len(sea))/SR;add(fx,sea*(env(len(sea),3,2.5)*(.45+.4*np.sin(2*np.pi*tt/6.5-2)))[:,None],DUR-8.6,.10)
for i,m in enumerate((62,69,74,78,81)):add(mus,bell(m,6,.7),E(30)+.4+i*.2,.10,-.4+i*.2)
n=int(2.6*SR);t=np.arange(n)/SR;ir=filt(rng.standard_normal((n,2)),4200)*np.exp(-t*2.4)[:,None];ir/=np.sqrt((ir**2).sum(0))
wet=np.stack([fftconvolve(mus[:,c]+.6*fx[:,c],ir[:,c])[:N] for c in(0,1)],1)
v,sr=sf.read('out/vo.wav');v=resample_poly(v,2,1);V=np.zeros(N);V[:min(N,len(v))]=v[:N]
V=filt(V,75,'high');lvl=np.sqrt(filt(V*V,8).clip(0));V=V/np.maximum(1,(lvl/.09)**.45);V/=np.abs(V).max();V*=.8
w=np.hanning(int(.7*SR));en=np.clip(fftconvolve((np.abs(V)>.02).astype(float),w/w.sum(),'same')*3,0,1)
Bm=mus+.5*wet;Bm/=np.percentile(np.abs(Bm),99.9);Fx=fx/np.percentile(np.abs(fx),99.95)*.5
mix=np.stack([V,V],1)*.9+Bm*.31*(1-.80*en)[:,None]+Fx*(1-.60*en)[:,None]
k=int(2.6*SR);e=int(DUR*SR);fo=np.ones(N);fo[e-k:e]=np.linspace(1,0,k)**1.4;fo[e:]=0
mix=np.tanh(mix*fo[:,None]);sf.write('out/mix.wav',mix[:e],SR);r=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9)
print('voice',r(V[en>.6]),'music under',r((Bm*.31*(1-.80*en)[:,None])[en>.6]),'fx under',r((Fx*.4)[en>.6]))
