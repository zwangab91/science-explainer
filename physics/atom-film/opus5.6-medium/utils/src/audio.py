import json,numpy as np,soundfile as sf
from scipy.signal import fftconvolve,butter,sosfilt,resample_poly
T=json.load(open('out/t.json'));SR=48000;DUR=T['END']+1.2;N=int(DUR*SR);rng=np.random.default_rng(4)
S=lambda k:T[k][0];E_=lambda k:T[k][1]
dry=np.zeros((N,2));wet=np.zeros((N,2))
def add(x,t,pan=0,g=1,rv=.4):
    i=int(t*SR);
    if x.ndim==1:
        p=np.broadcast_to(np.asarray(pan,float),x.shape);a=(p+1)*np.pi/4;x=np.stack([x*np.cos(a),x*np.sin(a)],1)
    if i<0:x=x[-i:];i=0
    x=x[:max(0,N-i)];dry[i:i+len(x)]+=x*g*(1-rv);wet[i:i+len(x)]+=x*g*rv
def tt(d):return np.arange(int(d*SR))/SR
def env(d,a,r):
    t=tt(d);return np.clip(t/a,0,1)**1.5*np.clip((d-t)/r,0,1)**1.5
def mf(m):return 440*2**((m-69)/12)
def pad(notes,t0,t1,g=.05,bright=5,a=3,r=3.5):
    d=t1-t0+r;t=tt(d);e=env(d,a,r)
    for ch in(-.7,.7):
        o=np.zeros_like(t)
        for m in notes:
            f=mf(m)
            for det in(-.12,.09):
                ph=rng.uniform(0,6.28);ff=f*(1+det/100*(1 if ch>0 else -1.3))
                for h in range(1,9):
                    if ff*h>9000:break
                    lfo=1+.5*np.sin(2*np.pi*(.05+.02*h)*t+ph*h)
                    o+=np.sin(2*np.pi*ff*h*t+ph*h)*np.exp(-(h-1)/ (bright*.45))/h**.6*lfo
        add(o*e/len(notes)**.6,t0,ch,g,.55)
def pluck(m,t0,g=.12,pan=0,dec=1.8,rv=.6):
    t=tt(dec*2.6);f=mf(m);o=sum(np.sin(2*np.pi*f*h*(1+.0004*h*h)*t)*np.exp(-t*(1+.7*h)/dec*1.3)/h**1.4 for h in range(1,7));o*=np.clip(t/.004,0,1);add(o,t0,pan,g,rv)
def bell(m,t0,g=.2,dec=5,pan=0):
    t=tt(dec*1.6);f=mf(m);o=sum(a*np.sin(2*np.pi*f*k*t+i)*np.exp(-t*q/dec) for i,(k,a,q) in enumerate([(.5,.5,2),(1,1,2.5),(1.19,.5,3.5),(1.5,.35,4),(2,.7,4),(2.51,.3,6),(3.01,.3,8),(4.17,.18,11),(5.4,.1,15)]));o*=np.clip(t/.003,0,1)*(1+.25*np.sin(2*np.pi*1.21*t));add(o,t0,pan,g,.6)
def noise(d):return rng.standard_normal(int(d*SR))
def bp(x,lo,hi):return sosfilt(butter(2,[lo,hi],'band',fs=SR,output='sos'),x)
def whoosh(t0,d,lo,hi,g=.2,p0=-.8,p1=.8,peak=.5):
    t=tt(d);u=t/d;x=noise(d);n=6;o=np.zeros_like(x)
    fs=np.geomspace(lo,hi,n)
    for i,f in enumerate(fs):o+=bp(x,f*.75,min(f*1.35,20000))*np.exp(-((u*(n-1)-i)/1.1)**2)
    e=np.where(u<peak,(u/peak)**2.2,((1-u)/(1-peak))**1.6);add(o*e,t0,p0+(p1-p0)*u,g,.35)
def boom(t0,g=.5,f0=70,f1=32,d=3.5):
    t=tt(d);f=f1+(f0-f1)*np.exp(-t*7);add(np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*1.5)*np.clip(t/.006,0,1),t0,0,g,.25)
def drone(m,t0,t1,g=.1,a=2,r=3):
    d=t1-t0;t=tt(d);f=mf(m);add((np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*f*1.003*t)+.22*np.sin(4*np.pi*f*t))*env(d,a,r),t0,0,g,.2)
def arp(notes,t0,t1,st,g=.06,seq=None):
    k=0;t=t0
    while t<t1:
        u=(t-t0)/(t1-t0);pluck(notes[k%len(notes)],t+rng.normal(0,.008),g*min(1,4*u+.15)*min(1,5*(1-u)+.1)*rng.uniform(.7,1),.6*np.sin(k*1.9));k+=1;t+=st
# --- eye
pad([50,57,62,65,69],.2,10,.040,4);drone(38,.3,10.5,.11);
for m,t in((74,2.0),(81,2.9),(77,4.2),(76,6.6),(69,7.7),(72,8.9)):pluck(m,t,.09,.3)
# --- zoom
Z0,Z1=S('z1'),S('z5')
drone(33,Z0,Z1+.6,.13,2,.8);pad([57,62,64,69],Z0,Z1-1.6,.034,7,4,1.4)
arp([62,69,74,76,81,76,74,69],Z0+.4,Z1+.2,.25,.05)
for t,d in((Z0+.2,2.6),(S('z2')-.2,2.8),(S('z3')+.9,2.6),(S('z3')+2.9,2.4),(S('z4')+.1,2.0),(S('z4')+1.7,2.4)):whoosh(t,d,250,4200,.16,*rng.permutation([-.7,.7]))
whoosh(Z1-3,3.4,200,9000,.20,0,0,.93)
# --- black
t0=Z1+1.3;drone(29,t0+1.6,S('c1')+1,.10,4,3)
# --- ocean of light
o0,o1=S('b2')+.8,S('b4')+3.6
for k in range(4):
    whoosh(o0+k*5.2,6.4,120,900,.30,-.9 if k%2 else .9,.9 if k%2 else -.9)
pad([53,60,64,67,72],o0,o1-1.5,.030,3,4,3)
for k,m in enumerate((79,76,84,83,79,72,76)):pluck(m,o0+1.2+k*2.6,.055,np.sin(k*2)*.7,2.4)
# --- cloud reveal
c=S('c2');whoosh(c-1.8,2.2,500,8000,.09,0,0,.9);boom(c+.1,.34,60,36)
pad([50,57,61,64,69],c-.3,S('n1')-.4,.042,5,2.2,3);drone(38,c,S('n1')+1,.10)
arp([81,85,88,93,88,85],c+.6,S('n1')-1,.62,.040)
for k in range(9):pluck(93+[0,3,7,5,10,2,8,12,4][k],S('c5')+.3+(E_('c5')+.4-S('c5'))*k/9,.055,rng.uniform(-.8,.8),.7)
# --- dive
n1,n4=S('n1'),S('n4')
drone(26,n1,n4+.6,.20,3,.6);t=n1+1.0;gap=1.15
while t<n4-.35:boom(t,.20,55,38,.7);boom(t+.2,.11,50,36,.6);t+=gap;gap*=.93
d=n4-n1;tq=tt(d);fr=np.geomspace(110,440,len(tq));add(np.sin(2*np.pi*np.cumsum(fr)/SR)*np.linspace(0,1,len(tq))**2.5*(1+.4*np.sin(2*np.pi*5*tq)),n1,0,.05,.6)
whoosh(n4-3.2,3.3,200,7000,.17,0,0,.95);boom(n4+.05,.62,80,30,4.5)
pad([46,53,58,62,65],n4,S('n6')-.4,.040,4,1.2,2.5);pluck(82,n4+.5,.08);pluck(77,n4+1.1,.06)
whoosh(S('n5')+.2,6,150,2500,.13,-.3,.5,.75)
for k,m in enumerate((70,74,77,82)):pluck(m,S('n5')+1.6+k*1.05,.07,-.5+k*.33)
pad([43,55,58,62,69],S('n6')-.2,S('p1')-.6,.036,3,1.5,2.5);boom(S('n6')+.5,.4,50,31)
# --- photons
drone(38,S('p1')-.4,S('p4')+.2,.10)
for tc,m,lo in((S('p1')+2.0,62,300),(S('p2')+.35,69,500),(S('p2')+1.75,74,800)):
    whoosh(tc-1.0,2.0,lo,lo*5,.20,-.95,.95);t=tt(2);add(np.sin(2*np.pi*mf(m)*(1.02-.02*t)*t)*np.exp(-((t-1)/.35)**2),tc-1,np.linspace(-.9,.9,len(t)),.09,.6)
a=S('p4');whoosh(a-2.4,2.5,900,13000,.15,-.9,0,.95)
bell(69,a+.05,.17,7);bell(81,a+.1,.09,6,.3);boom(a+.05,.36,75,40)
pad([50,57,64,66,73],a+.2,S('p6')+.8,.036,6,2.5,2)
q=S('p6')+1.5;x=None;bell(76,q,.11,5,-.2);whoosh(q-.2,3.4,1200,9000,.12,0,0,.2)
g0=S('p7');pad([55,62,66,69,74,78],g0-.4,S('m1')-.4,.044,6,2,3);drone(43,g0-.4,S('m1')+.5,.10)
for k in range(16):pluck([86,90,93,98,81,88][k%6],g0+.5+k*.42,.032,rng.uniform(-.9,.9),1.5)
# --- bond: two tones converge to a consonance
b0,b1,b2=S('m1')-.2,S('m2')+6.4,S('w1')-.3
d=b2-b0;t=tt(d);e=env(d,2,2)
f1=np.full_like(t,mf(57));f2=np.interp(t+b0,[b0,S('m2'),b1,S('m4')+.3,S('m4')+1.4,S('m4')+2.6,b2],[mf(66.6),mf(66.0),mf(64),mf(64),mf(65.3),mf(64),mf(64)])
for f,p in((f1,-1),(f2,1)):
    ph=2*np.pi*np.cumsum(f)/SR;o=sum(np.sin(ph*h)/h**1.7 for h in range(1,6));pn=np.interp(t+b0,[b0,S('m2'),b1],[.9,.7,.1])*p;add(o*e,b0,pn,.055,.5)
drone(33,S('m2')+5,b2,.12);boom(b1-.2,.36,60,36);pad([57,61,64,69,73],b1-.4,b2-.6,.036,5,2,2.2)
whoosh(S('m4')-.2,1.6,150,1200,.14,0,0,.8);boom(S('m4')+1.35,.42,95,45,1.6)
arp([81,85,88,85],b1+1,b2-1,.75,.034)
# --- water
w=S('w1');pluck(69,w+.6,.09);pluck(74,w+2.6,.11,-.3);pluck(78,w+3.9,.11,.3);pad([50,57,62,66],w,S('w2')+.6,.032,4,2,2)
w2,w4,e1=S('w2'),S('w4'),S('e1');boom(w2+.2,.4,65,34)
drone(38,w2,e1+1,.12);pad([45,52,57,60,64],w2,w4+.6,.034,7,2,1.5)
t=w2+.4
while t<e1+.4:
    dens=np.interp(t,[w2,w2+4,w4,e1],[7,22,20,7]);pluck(rng.choice([57,60,64,69,72,76,81,84]),t,rng.uniform(.010,.032),rng.uniform(-1,1),rng.uniform(.12,.4),.35);t+=rng.exponential(1/dens)
pad([53,57,60,65,69,72],w4+.6,e1+.6,.050,4,2,2.5)
# --- pull back
arp([53,60,65,69,72,77,72,69],e1+.2,E_('e2')-2.2,.25,.045)
for k in range(7):whoosh(e1+.3+k*2.35,2.8,4000,260,.13,*rng.permutation([-.6,.6]))
pad([46,53,58,62,65],e1+.6,S('e2')+6.5,.040,6,2.5,2.5);pad([48,55,60,64,67,72],S('e2')+6.7,S('e3')-1.7,.050,6,2,1.6);drone(34,e1+.5,S('e3')-.7,.14,2,1)
# --- recap
drone(38,S('e3')+3,S('e6')-.4,.10,3,.8);pad([50,57,60,65,69],S('e4')-.4,S('e4')+5.0,.034,4,2.5,3)
pad([46,53,57,62,65],S('e4')+5,S('e5'),.036,5,2,2);pad([48,55,62,64,67],S('e5')-.2,S('e6')-1.4,.044,7,2.5,1.2)
arp([74,77,81,84,86,89],S('e5')+.2,S('e6')-.5,.17,.034);whoosh(S('e5')+1,S('e6')-S('e5')-1.3,250,9000,.18,0,0,.94)
f=S('e6')+.35;boom(f,.5,70,36,5);pad([50,57,62,66,69,74,78],f-.1,T['END']-2.2,.062,6,.9,3.2);drone(38,f,T['END']+1,.13,.6,3)
for m,k in((74,.2),(78,.9),(81,1.6),(86,2.5),(93,3.6)):pluck(m,f+k,.09,.4*np.sin(m),2.6)
# reverb
L=int(3.8*SR);ti=np.arange(L)/SR;R=[]
for c in range(2):
    h=rng.standard_normal(L)*np.exp(-ti*1.9)*np.clip(ti/.02,0,1);h=bp(h,180,7500);R.append(fftconvolve(wet[:,c],h/np.sqrt((h**2).sum()))[:N])
mus=dry+np.stack(R,1)*.9
v,sr=sf.read('out/narr.wav');v=resample_poly(v,2,1);V=np.zeros(N);V[:len(v)]=v[:N]
V=sosfilt(butter(2,75,'high',fs=SR,output='sos'),V);V+=.18*bp(V,2500,6500);V/=np.abs(V).max()
hr=rng.standard_normal(int(.5*SR))*np.exp(-np.arange(int(.5*SR))/SR*11);hr=bp(hr,300,5000);hr/=np.sqrt((hr**2).sum());V2=V+fftconvolve(V,hr)[:N]*.07
e=np.abs(V);k=int(.05*SR);e=np.sqrt(np.convolve(e**2,np.ones(k)/k,'same'));tg=(e>.02).astype(float)
k2=int(.35*SR);w=np.hanning(k2);tg=np.clip(np.convolve(tg,w/w.sum(),'same')*1.6,0,1)
rm=lambda x:np.sqrt((x**2).mean());act=V[e>.02]
print('voice rms',rm(act),'music rms',rm(mus))
mus*=rm(act)*.50/rm(mus);duck=1-.50*tg
out=V2[:,None]*.9+np.tanh(mus*1.0)*duck[:,None]
out[-int(.8*SR):]*=np.linspace(1,0,int(.8*SR))[:,None]**1.5
out*=.9/np.abs(out).max() if np.abs(out).max()>.9 else 1
sf.write('out/mix.wav',out,SR);sf.write('out/mus.wav',mus*duck[:,None],SR)
