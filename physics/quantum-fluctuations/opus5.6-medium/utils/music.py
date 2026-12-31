import numpy as np,soundfile as sf,json
from scipy.signal import fftconvolve,butter,sosfilt,sosfiltfilt,resample_poly
SR=48000;P=json.load(open('p_old.json'));T=json.load(open('timing.json'));D=T['total']+.1;N=int(D*SR);t=np.arange(N)/SR
from warp import M as MP
RAW=False
rg=np.random.default_rng(2);dry=np.zeros((N,2));wet=np.zeros((N,2))
f=lambda m:440*2**((m-69)/12)
def add(x,at,pan=0,g=1,w=.5):
    i=int((at if RAW else MP(at))*SR)
    if i>=N:return
    x=x[:N-i];l,r=np.cos((pan+1)*np.pi/4),np.sin((pan+1)*np.pi/4);s=np.c_[x*l,x*r]*g;dry[i:i+len(x)]+=s*(1-w);wet[i:i+len(x)]+=s*w
def bp(x,a,b,o=2):return sosfilt(butter(o,[a,b],'band',fs=SR,output='sos'),x)
def lp(x,a,o=2):return sosfilt(butter(o,a,'low',fs=SR,output='sos'),x)
def pad(ms,a,b,g,br=900,fi=2.5,fo=3.):
    global RAW;a,b=float(MP(a)),float(MP(b));RAW=True
    n=int((b-a+fo)*SR);u=np.arange(n)/SR;e=np.clip(u/fi,0,1)**1.5*np.clip((b-a+fo-u)/fo,0,1)**1.5
    for k,m in enumerate(ms):
        for d,pn in((-.06,-.7),(.05,.7),(0,0)):
            fr=f(m+d);x=np.zeros(n);ph=rg.uniform(0,6.28)
            for h in range(1,9):
                if fr*h<br*3:x+=np.sin(2*np.pi*fr*h*u+ph*h+.3*np.sin(u*.7+h))/h**1.3/(1+(fr*h/br)**2)
            add(x*e*(1+.15*np.sin(u*.9+k)),a,pn,g*.05,.6)
    RAW=False
def bell(m,at,g=.1,pan=0,dec=2.2,soft=1.):
    u=np.arange(int(dec*2.2*SR))/SR;fr=f(m);x=sum(a*np.sin(2*np.pi*fr*h*u)*np.exp(-u*(3.2/dec)*(1+.7*i)) for i,(h,a) in enumerate(((1,1),(2.0,.35*soft),(3.01,.16*soft),(5.4,.07*soft))));x*=np.clip(u/.004,0,1);add(x,at,pan,g,.55)
def whoosh(at,d,a,b,g,up=True):
    n=int(d*SR);u=np.linspace(0,1,n);x=rg.normal(size=n);lo=bp(x,a,a*2.5);hi=bp(x,b,min(b*2.5,20000));m=u if up else 1-u;add((lo*(1-m)+hi*m)*np.sin(np.pi*u**(1.6 if up else .6))**2,at,0,g,.5)
def boom(at,g=.6,fr=46,d=3.5):
    u=np.arange(int(d*SR))/SR;add(np.sin(2*np.pi*(fr*u+18*(1-np.exp(-u*9))/9*1.6))*np.exp(-u*1.5)*np.clip(u/.006,0,1),at,0,g,.3)
# --- pads (D minor world, opening to D major at the cosmos)
C=[(0,12,[38,45,53],.8,500),(12,24.5,[38,45,52,57],.9,700),(25,39,[41,48,57,60],.7,800),(39,49,[46,53,57,62],.75,700),(49,59.2,[41,48,57,64],.7,800),(59.2,71,[38,45,53,60],.7,700),(71,84,[46,53,58,65],.75,900),
(84,91.3,[43,50,58,62],.7,700),(91.3,103.4,[45,52,57,60],.75,800),(103.4,109.3,[38,45,52],.7,450),(109.3,117.5,[41,48,57,64],.85,1100),(117.5,124,[43,50,59,62],.85,1100),(124,131.5,[45,52,60,64],.75,700),(131.5,140,[46,53,57,65],.85,1000),(140,144.5,[45,52,57,61],1.,1400),
(144.5,150.8,[41,48],.35,500),(150.8,159.3,[38,45,53],.6,600),(159.3,167,[34,41,53,60],.85,800),(167,176,[36,43,51,58],.85,800),(176,182,[41,48,57,65],.85,1000),
(182,187.6,[33,45],.8,400),(187.6,195,[38,45,54,61,66],1.3,1500),(195,202.4,[43,50,59,66],1.1,1300),(202.4,207.5,[35,47,54,62],1.0,1200),(207.5,212.3,[43,50,59,62,67],1.25,1500),(212.3,219.3,[38,45,54,62,66,69],1.5,1800),(219.3,227,[43,50,57,66],.95,1100),(227,233,[45,52,57,62],.8,800),(233,238,[38,45,54,62],.9,900)]
for a,b,m,g,br in C:pad(m,a,b,g,br)
# soft pulses
for a,b,ch,st,g in((25.6,39,[65,69,72,76],1.0,.05),(59.5,70.5,[62,65,69,74],1.2,.035),(110,124,[65,69,72,76,72,69],.6,.045),(131.8,143,[65,70,74,77,74],.5,.05),(191,202,[66,69,73,78,73],.62,.05),(203,212,[62,66,71,74,78,74],.42,.055),(212.6,226,[62,66,69,74,78,81],.6,.06)):
    a,b=float(MP(a)),float(MP(b));RAW=True;x=a;i=0
    while x<b:bell(ch[i%len(ch)],x,g*(.7+.3*rg.random())*np.clip((x-a)/2+.3,0,1)*np.clip((b-x)/2+.2,0,1),rg.uniform(-.5,.5),1.8,.6);x+=st;i+=1
    RAW=False
# --- sfx
n=int(2.2*SR);u=np.linspace(0,1,n);add(bp(rg.normal(size=n),500,3500)*np.sin(np.pi*u**.6)**2,P['box2'][0]+.1,-.2,.10,.4)
boom(P['box2'][1]+.35,.35,60,1.2)
n=int(2.5*SR);u=np.arange(n)/SR;add(np.sin(2*np.pi*(150*u-22*u*u))*np.clip(1-u/2.5,0,1)**2*np.clip(u/.1,0,1),P['box2'][2]+.1,0,.10,.5)
def click(at,g=.3,fc=2500):
    u=np.arange(int(.05*SR))/SR;add(bp(rg.normal(size=len(u)),fc*.6,fc*1.6)*np.exp(-u*160),at,.3,g,.25)
for q in(11.3,11.42,11.75):click(q,.5)
n=int(11.0*SR);u=np.arange(n)/SR;add((np.sin(2*np.pi*100*u)+.4*np.sin(2*np.pi*200*u))*np.clip(u/.4,0,1)*np.clip((11-u)/1.5,0,1),11.8,.3,.012,.2)
for z0,z1 in((12.3,22),(228,235.3)):
    for q in np.arange(z0,z1,1/6):
        if rg.random()<.45:click(q,.09*rg.random()+.03,1800)
boom(12.2,.45,42);whoosh(21.4,1.5,200,1500,.10);boom(22.9,.5,40,4)
# marble
n=int(4.6*SR);u=np.arange(n)/SR;sp=np.exp(-1.25*u)*np.sqrt(np.sin(5.6*u)**2+.2*np.cos(5.6*u)**2)*np.clip(u/.15,0,1)*np.clip((4.4-u)/1,0,1);add(bp(rg.normal(size=n),180,900)*sp,27.0,-.1,.22,.35);bell(81,26.95,.03,-.3,.4)
whoosh(36.0,1.8,300,2400,.10)
for q in(42.2,47.0):whoosh(q,1.6,250,900,.08)
boom(52.65,.4,50,1.5);whoosh(52.8,1.6,400,2200,.06,False)
import re
SX=.36
src=open('scenes1.py').read();a=src.index('NL=600');b=src.index('BW=.1');ns=dict(np=np);exec(src[a:b],ns);lx,lt=ns['lx'],ns['lt']
sc=np.array([50,53,57,60,62,65,69,72,74,77,81,84,86])
for i,(q,x) in enumerate(zip(lt,lx[:,0])):
    m=sc[int(np.clip(round(6+x*2.4),0,12))];bell(m,q,.16 if i<7 else .014,np.clip(x/2.6,-1,1)*.8,1.6 if i<7 else .7)
bell(74,81.2,.1,.2,3);bell(81,81.35,.07,.3,3)
for q in 88+np.sort(rg.random(26))**1.0*3.0:click(q,.10*rg.random()+.03,5200)
bell(86,91.0,.05,0,2);
n=int(11.5*SR);u=np.arange(n)/SR;add(lp(rg.normal(size=n),420)*(1+.6*np.sin(u*3.1)*np.sin(u*1.7))*np.clip(u/2,0,1)*np.clip((11.5-u)/2,0,1),93,.4,.07,.4)
whoosh(107.6,2.4,150,1800,.14)
n=int(19*SR);u=np.arange(n)/SR;add(lp(rg.normal(size=n),500)*(1+.8*np.sin(2.6*u))*np.clip(u/2,0,1)*np.clip((19-u)/4,0,1),110.5,0,.05,.5)
whoosh(129,2,300,1500,.05)
for k,q in enumerate((132.9,134.5,135.95,137.45,138.15,138.75,139.3)):whoosh(q-.08,.7,500,2600,.12,False);bell([65,70,62,74,69,77,72][k],q,.09,0,1.8);bell([53,58,57,62,60,65,64][k],q,.08,0,1.8)
whoosh(140.3,4.2,120,3000,.22);
MR=np.random.default_rng(5)
for i in range(29):
    a=144.4+i*.21;x=MR.uniform(-1.35,1.35);MR.uniform();MR.uniform()
    if a<150.2:
        for d,up in((0,1),(1.35,-1)):
            if a+d<150.4:
                u=np.arange(int(.09*SR))/SR;add(np.sin(2*np.pi*((420+rg.random()*300)*u+up*2600*u*u))*np.sin(np.pi*u/.09),a+d,x/1.4,.10,.2)
boom(150.6,.3,55,1.2);bell(62,152.5,.08,0,3);boom(156.9,.3,48,1.5)
whoosh(158.8,2,150,900,.10);boom(160,.4,38,4)
n=int(16*SR);u=np.arange(n)/SR;ls=1-.62*np.clip((u-7.2)/2.2,0,1);add(bp(rg.normal(size=n),300,5000)*np.clip(u/1.2,0,1)*np.clip((16-u)/3,0,1)*ls,166.3,0,.045,.2)
def chirp(at,g):
    d=1.6;u=np.arange(int(d*SR))/SR;fr=70*np.clip(1-u/1.52,.004,1)**-.375;fr=np.minimum(fr,560);x=np.sin(2*np.pi*np.cumsum(fr)/SR)*np.clip(u/.4,0,1)*np.clip(1-u/1.52,0.01,1)**-.2*(u<1.5);add(lp(x,2500)*np.clip((1.5-u)/.02,0,1),at,0,g,.35)
RAW=True
for k in range(12):whoosh(173.42+.5*k,.4,900,5000,.10);bell([62,65,69,60,72,57][k%6],173.72+.5*k,.07,.6,.8)
RAW=False
chirp(164.9,.07);chirp(174.4,.16);boom(175.9,.35,44,2)
for k in range(13):bell([69,72,74,77,81][k%5],178.5+k*.075,.025,-.5+k*.08,.8)
whoosh(184.2,3.6,80,3500,.22);boom(187.6,1.0,36,6);n=int(6*SR);u=np.arange(n)/SR;add(lp(rg.normal(size=n),900)*np.exp(-u*.9)*np.clip(u/.03,0,1),187.55,0,.22,.6)
whoosh(209.5,3.2,120,2200,.13);boom(212.4,.7,37,6)
for q in(223.55,224.6,225.6):boom(q,.35,52,1.2);
bell(74,233.9,.10,0,4);bell(66,234.0,.08,0,4);boom(234.6,.35,37,4)
# reverb
n=int(3.6*SR);u=np.arange(n)/SR;ir=np.stack([sosfilt(butter(1,5200,'low',fs=SR,output='sos'),rg.normal(size=n))*np.exp(-u*1.9)*np.clip(u/.02,0,1) for _ in(0,1)],1);ir/=np.sqrt((ir**2).sum(0))
rev=np.stack([fftconvolve(wet[:,i],ir[:,i])[:N] for i in(0,1)],1);mx=dry+wet*.5+rev*.9
mx=sosfiltfilt(butter(2,28,'high',fs=SR,output='sos'),mx,axis=0)
v=np.zeros(N)
from script import L
for i,g,x in L:
    a,sr=sf.read(f'au/{i}.wav');a=resample_poly(a,2,1);k=int(T[i][0]*SR);v[k:k+len(a)]+=a[:N-k]
v=sosfilt(butter(2,75,'high',fs=SR,output='sos'),v);v=v+.25*bp(v,2500,6000,1)
en=np.sqrt(np.maximum(lp(v**2,8,1),0));act=np.clip(en/.03,0,1);k=int(.25*SR);act=np.convolve(act[::48],np.hanning(500)/np.hanning(500).sum(),'same');act=np.interp(np.arange(N),np.arange(len(act))*48,act)
r=lambda x:np.sqrt((x**2).mean());sp=np.abs(v)>.02
mx*=.060/r(mx);mx*=(1-.52*np.clip(act,0,1))[:,None]
v=v/r(v[en>.02])*.13;v=np.tanh(v*1.3)/1.3
vr=np.stack([fftconvolve(v,ir[:,i]*np.exp(-u*5))[:N] for i in(0,1)],1)*.05
print('voice/music dB',20*np.log10(r(v[act>.5])/r(mx[act>.5])))
out=mx+v[:,None]+vr;out*=np.clip((D-t)/2.0,0,1)[:,None]
sf.write('mix.wav',out/max(1,np.abs(out).max()*1.02),SR,subtype='PCM_24');sf.write('music.wav',mx/np.abs(mx).max()*.9,SR)
