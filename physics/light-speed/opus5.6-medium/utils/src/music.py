import os;ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import numpy as np,json,soundfile as sf
from scipy.signal import fftconvolve,butter,sosfilt
from math import pi
SR=48000;J=json.load(open(ROOT+'/out/cues.json'));C={c['id']:c for c in J['cues']};TOT=J['total'];n=int(TOT*SR)+SR
rng=np.random.default_rng(0);t=np.arange(n)/SR;dry=np.zeros((n,2),np.float32);wet=np.zeros((n,2),np.float32)
S=lambda i:C[i]['start'];E=lambda i:C[i]['end'];mf=lambda m:440*2**((m-69)/12)
def add(bus,sig,at,g=1,pan=0):
    i=int(at*SR)
    if i<0:sig=sig[-i:];i=0
    sig=sig[:max(0,n-i)];bus[i:i+len(sig),0]+=sig*g*np.cos((pan+1)*pi/4);bus[i:i+len(sig),1]+=sig*g*np.sin((pan+1)*pi/4)
def env(L,a,r):
    k=int(L*SR);x=np.arange(k)/SR;return x,np.minimum(1,x/a)*np.minimum(1,np.maximum(0,(L-x)/r))
def pad(m,at,L,g,br=6):
    x,e=env(L,min(2.5,L/2),min(3,L/2));f=mf(m);out=[0,0]
    for ch in(0,1):
        s=0
        for det in(-.07,.0,.08):
            fd=f*2**((det+rng.uniform(-.02,.02))/12);ph=rng.uniform(0,6.28)
            for h in range(1,br+1):s=s+np.sin(2*pi*fd*h*x+ph*h+.3*np.sin(.7*x+ph))/h**1.7*np.exp(-f*h/2600)
        out[ch]=s*e*g/3
    add(wet,out[0],at,1,-.7);add(wet,out[1],at,1,.7)
def pluck(m,at,g,pan=0,d=2.2):
    x,e=env(d*2,.004,.5);f=mf(m);s=sum(np.sin(2*pi*f*h*(1+.0004*h*h)*x)*np.exp(-x*(1.1+.8*h)/d*2)/h**1.4 for h in range(1,6));add(wet,s*e,at,g,pan);add(dry,s*e,at,g*.35,pan)
def boom(at,g=.7,f0=70,f1=34,d=2.6):
    x,e=env(d*1.6,.004,.6);f=f1+(f0-f1)*np.exp(-x*9);s=np.sin(2*pi*np.cumsum(f)/SR)*np.exp(-x/d*2.3)*e;add(dry,s,at,g);add(wet,s,at,g*.4)
def noise(at,L,f0,f1,g,rise=.7):
    k=int(L*SR);w=rng.standard_normal((k,2));B=4096;out=np.zeros((k,2));zi=None
    for i in range(0,k,B):
        u=i/k;f=f0*(f1/f0)**u;sos=butter(2,[f*.6,min(f*1.6,20000)],'band',fs=SR,output='sos')
        if zi is None:zi=np.zeros((sos.shape[0],2,2))
        out[i:i+B],zi=sosfilt(sos,w[i:i+B],axis=0,zi=zi)
    x=np.arange(k)/k;e=np.where(x<rise,(x/rise)**2,((1-x)/(1-rise))**1.5)[:,None];out*=e*g;i=int(at*SR);j=min(n,i+k);wet[i:j]+=out[:j-i]*.6;dry[i:j]+=out[:j-i]*.6
def riser(at,L,g=.05,f0=110,f1=440):
    x,e=env(L,L*.8,.15);f=f0*(f1/f0)**((x/L)**1.5);s=sum(np.sin(2*pi*np.cumsum(f*q)/SR) for q in(1,1.5,2.005));add(wet,s*e*e,at,g)
def seg(a,b,chs,L,g=.05,arp=None,ag=.05,rate=.5):
    x=a;i=0
    while x<b-.5:
        ch=chs[i%len(chs)];l=min(L,b-x)
        for m in ch:pad(m,x-.8,l+2.4,g*(1.3 if m<50 else .8))
        if arp:
            k=0;tt=x
            while tt<x+l-.1:
                nn=[m+12 for m in ch if m>=50];pluck(nn[arp[k%len(arp)]%len(nn)]+(12 if arp[k%len(arp)]>=len(nn) else 0),tt,ag*(.7+.3*(k%2==0)),.5*np.sin(k*1.3));k+=1;tt+=rate
        x+=L;i+=1
Dm=[38,50,57,62,65];Bb=[34,53,58,62,65];F_=[41,53,57,60,65];C_=[36,52,55,60,67];Gm=[31,50,55,58,62];Am=[33,52,57,60,64];D_=[38,50,57,62,66];G_=[31,50,55,59,62];A_=[33,52,57,61,64]
# hook
noise(0,S('h2'),300,5200,.32,.96);riser(0,S('h2'),.05);boom(S('h2')-.02,.95)
seg(S('h3')-.5,S('h5'),[Dm,Bb],4.6,.05);noise(S('h4')-.4,E('h4')-S('h4')+1.2,200,2500,.16,.75)
sw=S('h5')+.72*(E('h5')-S('h5'));boom(sw,.6);[pad(m,sw-.2,5,.055) for m in(38,57,62,66,69)]
ti=E('h5')+1.7;boom(ti,.8);[pluck(m,ti+.25*i,.09,(-1)**i*.4,3) for i,m in enumerate((62,69,74,77,81))];pad(38,ti,5,.08);pad(57,ti,5,.05)
seg(S('s1')-.4,S('a1')-.2,[Dm,Bb,F_,C_],4.4,.036,[0,1,2,3,2,1],.030,.55)
seg(S('a1'),S('r1')-.6,[Dm,Bb,Gm,Am],5.2,.045,[0,2,1,3,2,4,3,1],.034,.325)
for a,g in(('a1',.55),('a3',.65),('a4',.8)):boom(S(a)+.3,g);noise(S(a)-.1,3.6,180,2600,.15,.6)
# rain bed
i0,i1=int((S('r1')-.4)*SR),int((S('r5')+1.2)*SR);k=i1-i0;w=rng.standard_normal((k,2));w=sosfilt(butter(2,[900,9000],'band',fs=SR,output='sos'),w,axis=0);e=np.minimum(1,np.arange(k)/SR/.6)*np.minimum(1,np.arange(k)[::-1]/SR/1.4);run=1+.8*np.clip((np.arange(k)/SR-(S('r3')-S('r1')+.3))/.8,0,1);dry[i0:i1]+=w*(e*run)[:,None]*.022
ts=S('r3');q=0
while ts+q*.375<S('r5')-.2:
    x,ee=env(.12,.002,.08);add(dry,sosfilt(butter(2,900,'low',fs=SR,output='sos'),rng.standard_normal(len(x)))*ee*np.exp(-x*40),ts+.1+q*.375,.16,(-1)**q*.15);q+=1
seg(S('r1')-.2,S('c1')-.6,[F_,C_,Dm,Bb],5,.034,[0,2,4,2],.026,.6)
seg(S('c1')-.4,S('c3')-.2,[Gm,Bb],5.4,.034);riser(S('c3')-1.2,1.4,.035,146,293);boom(S('c3')+.3,.9);noise(S('c3'),4.2,150,3200,.2,.65)
seg(S('c3')+.2,S('d1')-.5,[Dm,F_,Bb,C_],3.9,.05,[0,1,2,3,4,3,2,1],.04,.26)
seg(S('d1')-.3,S('n1')-.4,[Bb,F_,Gm,C_],6,.034,[0,3,1,4,2,3],.028,.5)
# going dark: thinning
seg(S('n1')-.2,E('n2'),[Gm,Dm,Am],5.2,.045,[4,2,1,0],.026,.8);noise(S('n1'),E('n3')-S('n1')+.6,2600,90,.15,.5);pad(26,S('n2'),E('n3')+2.2-S('n2'),.12,3);pad(38,S('n3'),E('n3')-S('n3')+2,.05,3)
# switch on
on=S('b1')+1.5;boom(on+.6,.9,80,36,4);riser(S('b1')-.3,2.4,.03,73,146)
for i,m in enumerate((38,50,57,62,66,69,74)):pad(m,on+.1*i,6.5,.05)
for i,m in enumerate((74,78,81,86)):pluck(m,on+.7+.42*i,.07,(-1)**i*.5,3)
seg(S('b2'),S('z1')-.6,[D_,G_,D_,A_],6.2,.046,[0,2,3,1],.026,.62)
seg(S('z1')-.3,S('e1')-.9,[Gm,Dm,Am,Bb],6,.032,[0,1],.030,1.0)
seg(S('e1')-.6,S('e3')-.3,[Bb,C_],4,.045,[0,1,2,3,4,3],.036,.33);noise(S('e2'),4,200,2600,.13,.55)
z=S('e3')+1.4;boom(z+.8,.8,80,36,4)
for i,m in enumerate((26,38,50,57,62,66,69,74)):pad(m,z+.12*i,TOT-z-.5,.052)
for i,m in enumerate((62,69,74,78,81,86)):pluck(m,z+1+.5*i,.075,(-1)**i*.5,3.4)
# reverb
L=int(4.2*SR);ir=rng.standard_normal((L,2))*np.exp(-np.arange(L)/SR*1.7)[:,None];ir=sosfilt(butter(1,[180,5200],'band',fs=SR,output='sos'),ir,axis=0);ir/=np.sqrt((ir**2).sum(0))
rv=np.stack([fftconvolve(wet[:,c],ir[:,c])[:n] for c in(0,1)],1);m=dry+wet*.55+rv*.75
m=sosfilt(butter(2,28,'high',fs=SR,output='sos'),m,axis=0)
vo,sr=sf.read(ROOT+'/out/vo.wav');from scipy.signal import resample_poly
vo=resample_poly(vo,2,1);v=np.zeros(n);v[:min(n,len(vo))]=vo[:n]
v=sosfilt(butter(2,75,'high',fs=SR,output='sos'),v);v/=np.sqrt(np.mean(v[np.abs(v)>.02]**2))/.13
v2=v+.0;ivr=ir[:int(1.1*SR),0]*np.exp(-np.arange(int(1.1*SR))/SR*4);ivr/=np.sqrt((ivr**2).sum());v2=v+.05*fftconvolve(v,ivr)[:n]
g=np.sqrt(np.convolve(v**2,np.ones(4800)/4800,'same'));a=np.clip(g/.05,0,1);k=np.hanning(int(.5*SR));a=fftconvolve(a,k/k.sum(),'same');duck=1-.52*np.clip(a,0,1)
m/=np.percentile(np.abs(m),99.7)/.42
mix=m*duck[:,None]*.80+v2[:,None]*.95
f=np.ones(n);k=int(TOT*SR);fl=int(1.6*SR);f[k-fl:k]=np.linspace(1,0,fl);f[k:]=0;mix=np.tanh(mix*f[:,None]*1.1)/1.1
sf.write(ROOT+'/out/mix.wav',mix[:k],SR);r=lambda x:20*np.log10(np.sqrt(np.mean(x**2))+1e-9)
sp=a>.6;print('voice',r(v2[sp]),'music under voice',r((m*duck[:,None]*.62)[sp]),'music in gaps',r((m*duck[:,None]*.62)[a<.05]),'peak',np.abs(mix).max())
