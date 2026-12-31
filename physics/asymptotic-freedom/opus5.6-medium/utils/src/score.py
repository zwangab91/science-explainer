import numpy as np,json,soundfile as sf
from scipy.signal import fftconvolve,butter,sosfilt,resample_poly
SR=48000;c=json.load(open('web/cues.json'));e=lambda k:c[k][1];at=lambda k,w:c[k][0]+(c[k][1]-c[k][0])*c[k][2].index(w)/len(c[k][2]);D=c['END'][0]+.0;N=int((D+4)*SR);s=lambda k:c[k][0]
rng=np.random.default_rng(3)
dry=np.zeros((N,2));wet=np.zeros((N,2));sfx=np.zeros((N,2));sfw=np.zeros((N,2))
def put(b,t,x,g=1,pan=0):
    i=int(t*SR)
    if i<0 or i>=N:return
    if x.ndim==1:x=np.stack([x*np.cos((pan+1)*np.pi/4),x*np.sin((pan+1)*np.pi/4)],1)*1.2
    n=min(len(x),N-i);b[i:i+n]+=g*x[:n]
f=lambda m:440*2**((m-69)/12)
def lp(x,fc,o=2):return sosfilt(butter(o,fc,'low',fs=SR,output='sos'),x,axis=0)
def hp(x,fc):return sosfilt(butter(2,fc,'high',fs=SR,output='sos'),x,axis=0)
def pad(m,d,br):
    n=int((d+2.6)*SR);t=np.arange(n)/SR;out=np.zeros((n,2))
    for ch in(0,1):
        for det in(-.09,.02,.08):
            fr=f(m+det*(1 if ch else -1));ph=rng.random()*6.28
            for h in range(1,9):
                if fr*h>6000:break
                out[:,ch]+=np.sin(2*np.pi*fr*h*t+ph*h+.6*np.sin(2*np.pi*.17*t+h))*(1/h**(2.4-1.0*br))
    a=np.minimum(t/1.3,1)**1.5*np.clip((d+2.6-t)/2.6,0,1)**1.5
    return out*a[:,None]*.05
def piano(m,v=1,d=3.2):
    n=int(d*SR);t=np.arange(n)/SR;fr=f(m);x=0
    for h in range(1,9):
        fh=fr*h*np.sqrt(1+.0004*h*h)
        if fh>9000:break
        x=x+np.sin(2*np.pi*fh*t+h)*np.exp(-t*(1.1+.55*h)*(fr/260)**.35)*(.75**(h-1))/h
    x*=np.minimum(t/.006,1)*np.clip((d-t)/.4,0,1);th=lp(rng.standard_normal(2400),500)*np.exp(-np.arange(2400)/400);x[:2400]+=th*.25
    return x*.2*v
def bass(m,d):
    n=int((d+.6)*SR);t=np.arange(n)/SR;fr=f(m);x=np.sin(2*np.pi*fr*t)+.35*np.sin(4*np.pi*fr*t)+.12*np.sin(6*np.pi*fr*t);return x*np.minimum(t/.25,1)*np.clip((d+.6-t)/.6,0,1)*.16
def pulse(m,v):
    n=int(.34*SR);t=np.arange(n)/SR;fr=f(m);x=sum(np.sin(2*np.pi*fr*h*t)/h for h in range(1,6));return lp(x*np.exp(-t*13)*np.minimum(t/.004,1),900)*.16*v
# chords: (bass, notes)
Dm=(38,[57,62,65,69]);Bb=(34,[58,62,65,70]);F=(41,[57,60,65,69]);C_=(36,[55,60,64,67]);Gm=(43,[58,62,67,70]);A=(33,[57,61,64,69]);Am=(33,[57,60,64,69]);DM=(38,[57,62,66,69]);G=(43,[59,62,67,71]);Bm=(35,[59,62,66,71]);Dsus=(38,[57,62,67,69])
end=D
# (t0,t1,chords,chordlen,pad,arp,pulse,bass,bright)
SEC=[(0,s('h3'),[Dm,Bb],4.6,.55,.5,0,.4,.1),
(s('h3'),s('h4')+.9,[Gm,A],3.6,.8,.35,.5,.7,.3),
(s('h4')+.9,s('h4b'),[Dm],5,1.0,0,.9,1.1,.55),
(s('h4b'),s('z1')-.2,[Bb,F],2.7,1.0,.7,0,.9,.45),
(s('z1')-.2,s('z3'),[Dm,F,Bb,C_],2.8,.7,.9,.55,.7,.35),
(s('z3'),s('z5'),[Dm,Gm,Bb,A],4.4,.55,.45,.7,.6,.25),
(s('z5'),s('e1')-.3,[Gm,A],2.9,.9,.3,0,.9,.4),
(s('e1')-.3,s('g1')-.4,[F,C_,Dm,Bb],3.8,.5,.85,0,.5,.2),
(s('g1')-.4,s('g4'),[Dm,Bb,F,C_],4.2,.55,.6,.45,.55,.25),
(s('g4'),s('g5')-.3,[A],2.8,1.0,0,0,.9,.5),
(s('g5')-.3,s('g8'),[Dm,Bb,Gm,F,C_],3.7,.85,.75,.6,.85,.4),
(s('g8'),s('p1')-.2,[Bb],5,.4,.45,0,.3,.1),
(s('p1')-.2,s('p3')-.2,[F,C_,Bb,F],3.3,.75,.85,0,.7,.35),
(s('p3')-.2,s('p5'),[Dm,Gm,Bb,A],2.95,.7,.2,.9,.9,.4),
(s('p5'),s('p6')-.1,[A],4.3,1.1,0,1.3,1.1,.75),
(s('p6')+.8,s('n1')-.3,[Bb,F,C_],3.2,.6,.7,0,.6,.25),
(s('n1')-.3,s('c1')-.2,[Dm,Bb,F,C_],2.5,.95,.95,.6,1.0,.5),
(s('c1')-.2,s('c4')-.2,[F,C_,Dm,Bb],3.4,.55,.8,0,.5,.2),
(s('c4')-.2,s('c5')-.2,[Gm,A],2.7,.8,.5,.6,.8,.35),
(s('c5')-.2,end+3,[DM,G,Bm,G,DM,DM],2.6,.95,.95,0,.9,.45)]
beat=.395
for a,b,ch,cl,pv,av,plv,bv,br in SEC:
    t=a;i=0
    while t<b-.5:
        d=min(cl,b-t);bn,ns=ch[i%len(ch)]
        if b-t-d<1.0:d=b-t
        for m in ns:put(wet,t,pad(m,d,br),pv*.62)
        for m in ns[:2]:put(wet,t,pad(m-12,d,br*.6),pv*.4)
        put(dry,t,bass(bn,d),bv)
        if av:
            pat=[0,2,1,3,2,4,3,1];k=0;tt=t
            while tt<t+d-.15:
                j=pat[(k+i*3)%8];m=(ns+[ns[0]+12])[j]+12
                if k%2==0 or rng.random()<av*.75:put(wet,tt+rng.normal(0,.008),piano(m,(.5+.35*(k%4==0)+rng.random()*.15)),av*.72,.5*np.sin(k*1.7))
                tt+=beat;k+=1
        if plv:
            tt=t;k=0
            while tt<t+d-.1:
                put(dry,tt,pulse(bn+12,[1,.55,.75,.55][k%4]),plv);tt+=beat/2*1;k+=1
        t+=d;i+=1
def noise(d):return rng.standard_normal(int(d*SR))
def boom(v=1,d=3.2,f0=62):
    t=np.arange(int(d*SR))/SR;x=np.sin(2*np.pi*(30*t+(f0-30)/7*(1-np.exp(-7*t))))*np.exp(-t*1.7);x=x+lp(noise(d),240)*np.exp(-t*6)*1.6;return np.tanh(x*1.3)*.5*v
def whoosh(d,pk=.6,lo=250,hi=3200):
    n=int(d*SR);u=np.arange(n)/n;env=np.where(u<pk,(u/pk)**2.4,((1-u)/(1-pk))**1.6);x=noise(d);a=lp(x,lo*2);b=hp(lp(x,hi),500);return(a*1.3*env+b*env**2*.55)*.42
def riser(d):
    n=int(d*SR);t=np.arange(n)/SR;u=t/d;fr=110*2**(u*2.0);ph=2*np.pi*np.cumsum(fr)/SR;x=sum(np.sin(ph*h+h)/h for h in(1,1.005,2,3.01));return(x*.13+hp(noise(d),1500)*.06)*u**2.2*np.minimum(1,(d-t)/.02)
def twang(m,v=1):
    n=int(1.8*SR);t=np.arange(n)/SR;fr=f(m)*(1+.03*np.exp(-t*9));ph=2*np.pi*np.cumsum(fr)/SR;x=sum(np.sin(ph*h)*np.exp(-t*(2+h*1.1))/h**.8 for h in range(1,12));return x*np.minimum(t/.002,1)*.16*v
def ping(m,v=1):
    t=np.arange(int(2*SR))/SR;return(np.sin(2*np.pi*f(m)*t)+.4*np.sin(2*np.pi*f(m)*2.76*t)*np.exp(-t*4))*np.exp(-t*3.2)*np.minimum(t/.003,1)*.09*v
P=lambda t,x,g=1,w=.5,pan=0:(put(sfx,t,x,g,pan),put(sfw,t,x,g*w,pan))
P(.0,boom(.7),.8);P(s('h2')+.75,whoosh(1.3),.55)
P(s('h3')+3.6,whoosh(2.4,.75),.8)
run=s('h4')+.95;P(run-.25,whoosh(.6,.5),.6);P(run+.2,twang(38,1.3),1.1);P(run+.22,boom(1),1.0)
P(e('h5')+.1,boom(.9,4),.9,.9)
t0=s('z1')
for k in(1.0,2.5,3.95,5.3):P(t0+k,whoosh(1.7,.6),.62)
t3,t4=s('z3'),s('z4')
for q,p_ in zip((t3+2.9,t3+3.9,t3+4.9,t3+5.7),(-.4,.4,-.2,.3)):P(q+.35,whoosh(.75,.45,500,6000),.4,.4,p_);
P(t4+.75,whoosh(.55,.8,500,6000),.6);P(t4+1.24,boom(1.1,2.4,90),1);P(t4+1.24,ping(86),1.2,1)
P(s('z5')+.9,twang(41,.8),.7)
for i in range(26):P(s('e2')+1.8+i*.2+rng.random()*.15,ping(rng.choice([81,84,86,88,93]),.3),.6,1.2,rng.uniform(-.8,.8))
P(s('e4')+.2,whoosh(1.8,.5,300,1800),.4);P(s('e5')+2.5,whoosh(2.6,.8),.45)
P(s('g1')+.2,whoosh(1.2),.45)
for i,m in enumerate((74,77,81)):P(s('g1')+4.7+i*.35,ping(m),1,1,(-.5,0,.5)[i])
P(s('g2')+.3,whoosh(2.2,.5,400,5000),.35);P(s('g3')+2.3,twang(50,.6),.6,.8)
P(s('g4')-.2,riser(2.6),.7,.7);P(s('g5')+1.0,whoosh(4.5,.6,150,1200),.6);P(s('g5')-.25,boom(.7),.7)
P(s('g7')+.4,whoosh(5,.7,200,1500),.45);P(s('g8')+2.0,ping(69),1.2,1)
P(s('p2')+.5,ping(81),1,1.2);P(s('p2')+.5,ping(77),1,1.2);P(s('p3')+.2,whoosh(2.6,.5,150,1600),.7);P(at('p4','gather'),twang(33,.6),.6)
P(s('p5'),riser(s('p6')-s('p5')-.03),1.5,.4)
P(s('p6')-.01,boom(1.5,4,110),1.3,.9);P(s('p6')-.01,twang(45,1.6),1.2,.9);P(s('p6'),hp(noise(.09)*np.linspace(1,0,int(.09*SR))**3,900),.4,1)
P(s('p7')+.7,ping(74),1,1,-.6);P(s('p7')+.7,ping(81),1,1,.6)
for q in(at('n1','David Gross'),at('n1','Frank'),at('n1','David Politzer')):P(q,ping(74),.8,1)
lg=lambda q:(np.log(q/5)/np.log(440))
for q in[7.4,10.1,13.3,17.2,20.1,24.5,29.3,36,49,77.5,103,267,464,754,1600]:P(s('n2')+1.4+(e('n2')-s('n2')-2.6)*(.15+.7*lg(q)),ping(93-round(lg(q)*19),.5),.7,1,lg(q)*1.4-.7)
P(s('n3')+.2,boom(.6,4),.6,1);P(at('c4','Pull')+.15,twang(38,1.2),1);P(at('c4','Pull')+.17,boom(.7),.7);P(s('c5')+1.5,whoosh(5.5,.6,200,2200),.7);P(s('END')-3.4,boom(.6,4),.6,1)
# reverb
L=int(3.4*SR);tt=np.arange(L)/SR
ir=np.stack([lp(rng.standard_normal(L)*np.exp(-tt*2.0),5200) for _ in(0,1)],1);ir[:int(.012*SR)]=0;ir/=np.sqrt((ir**2).sum(0))
rv=lambda x:np.stack([fftconvolve(x[:,i],ir[:,i])[:N] for i in(0,1)],1)
mus=dry+wet*.75+rv(hp(wet,150))*.6
fx=sfx+rv(sfw)*.55
# hush just before/after snap
T=np.arange(N)/SR;p6=s('p6');h=1-np.clip((T-(p6-.05))/.05,0,1)*np.clip((p6+1.1-T)/.5,0,1);mus*=h[:,None]
vo,_=sf.read('audio/vo.wav');vo=resample_poly(vo,2,1);vo=hp(vo,75);vo=np.pad(vo,(0,max(0,N-len(vo))))[:N]
# voice: gentle compression + presence
env=np.sqrt(lp(vo**2,12,1).clip(1e-9));g=np.minimum(1,(.09/env.clip(.001))**.35);vo=vo*g;vo+=.22*hp(vo,3200)
vo/=np.sqrt((vo[abs(vo)>.02]**2).mean());vo*=.13
act=lp((np.convolve((env>.012).astype(float),np.ones(1),'same')),2.2,1).clip(0,1)
mus/=np.sqrt((mus**2).mean());mus*=.062
duck=1-.5*np.minimum(1,act*1.3)
vr=np.stack([vo,vo],1);vr=vr+rv(vr)*.045
mix=vr+mus*duck[:,None]+fx*.42*(1-.3*np.minimum(1,act*1.3))[:,None]
fade=np.clip((D-.05-T)/1.6,0,1);mix*=fade[:,None]**.7;mix=np.tanh(mix*.72)
mix=mix[:int(D*SR)];sf.write('audio/mix.wav',mix,SR,subtype='PCM_24')
for n,x in(('vo',vo),('mus',mus*duck[:,None]),('fx',fx*.42)):print(n,20*np.log10(np.sqrt((x**2).mean())),abs(x).max())
