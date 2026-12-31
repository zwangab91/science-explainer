import numpy as np,json,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000;cu=json.load(open('../web/cues.json'));C=lambda k:cu[k][0];E=lambda k:cu[k][1]
D=cu['END'][0];N=int(D*SR);rng=np.random.default_rng(3);t=np.arange(N)/SR
dry=np.zeros((N,2));wet=np.zeros((N,2));fx=np.zeros((N,2));fxw=np.zeros((N,2))
def ss(a,b,x):u=np.clip((x-a)/(b-a),0,1);return u*u*(3-2*u)
def filt(x,f,k='low'):return sosfilt(butter(2,f,k,fs=SR,output='sos'),x,axis=0)
def add(buf,t0,x,g=1,pan=0):
    i=int(t0*SR);x=x[:max(0,N-i)];buf[i:i+len(x),0]+=x*g*np.sqrt((1-pan)/2)*1.4;buf[i:i+len(x),1]+=x*g*np.sqrt((1+pan)/2)*1.4
hz=lambda m:440*2**((m-69)/12)
TS=E('h6')+.75
# pads: (start,end,notes,gain)
P=[(0,TS,[38,50,57,60,65],.8),(TS+.1,C('b1'),[38,45,57,62,69],.55),(C('b1'),C('b3')+1.2,[41,53,60,64,69],.7),
(C('b6')-.5,C('b7')-.3,[43,55,62,65,69],.5),(C('b7')-.3,C('b8')-.3,[41,53,60,64,69],.55),(C('b8')-.4,C('b9')-.2,[46,53,62,65,69,74],.8),(C('b9')-.2,C('c1')-.2,[48,55,64,67,74],.95),
(C('c1')-.2,C('c2')-.4,[38,50,57,65,69,76],1),(C('c2')-.4,C('c3')-.2,[46,53,62,65,69],.7),(C('c3')-.2,C('c5'),[43,55,62,65,70],.6),(C('c5'),C('c7')-.2,[45,52,57,64,67],.6),(C('c7')-.2,C('d1')-.2,[41,53,60,67,69],.75),
(C('d1')-.2,C('d2')+3,[38,50,57,65,69],.75),(C('d2')+3,C('d4')-.3,[46,53,62,65,72],.8),(C('d4')-.3,C('d5')-.2,[41,53,60,64,69,76],1),(C('d5')-.2,C('d6'),[43,55,62,65,70],.85),(C('d6'),C('e1')-.3,[45,57,61,64,69],.95),
(C('e1')-.3,C('e3')-.2,[38,50,57,60,65],.6),(C('e3')-.2,C('e4')-.2,[46,53,62,65,69],.65),(C('e4')-.2,C('f1')-.4,[48,55,64,67,72],.9),
(C('f1')-.4,C('f2')-.2,[41,53,60,64,69],.65),(C('f2')-.2,C('f2')+7,[43,55,62,65,70],.65),(C('f2')+7,C('f3')-.1,[45,52,57,62,64],.7),(C('f3')-.1,C('f4')-.2,[38,50,57,62,66,69],1),(C('f4')-.2,C('g1')-.3,[46,53,62,65,69],.7),
(C('g1')-.3,C('g2')-.2,[43,50,58,62,69],.45),(C('g2')-.2,C('g3')-.2,[41,53,60,64,69],.55),(C('g3')-.2,C('g4')-.2,[46,53,62,65,69],.6),(C('g4')-.2,C('i1')-.3,[45,52,57,61,64],.55),
(C('i1')-.3,C('i3')-.2,[46,53,62,65,69,74],.85),(C('i3')-.2,C('i4')-.2,[48,55,64,67,72],.9),(C('i4')-.2,C('i5')-.2,[45,57,61,64,69],1),(C('i5')-.2,D,[38,50,57,62,66,69,74],1.1)]
for a,b,ns,g in P:
    L=b-a+2.2;n=int(L*SR);x=np.arange(n)/SR;e=ss(0,1.3,x)*(1-ss(L-2.4,L,x))
    for j,m in enumerate(ns):
        for ch in(0,1):
            y=0
            for d in(-.06,.05):
                f=hz(m+d*(1 if ch else -1));ph=rng.random()*6.28
                for h in range(1,7):y=y+np.sin(2*np.pi*f*h*x+ph*h)/h**1.9*(1+.25*np.sin(2*np.pi*(.09+.03*h)*x+ph))
            i=int(a*SR);k=max(0,min(n,N-i));y=(y*e*g*.028*(1.5 if j==0 else 1))[:k];wet[i:i+k,ch]+=y;dry[i:i+k,ch]+=y*.5
# plucked arpeggio, driving the explanation sections
def bell(f,L=2.2):x=np.arange(int(L*SR))/SR;return np.sin(2*np.pi*f*x+1.1*np.exp(-x*5)*np.sin(2*np.pi*2*f*x))*np.exp(-x*2.6)*np.minimum(1,x/.006)
for a,b,ns,g in P:
    if (a>=C('c3')-1 and a<C('g1')-1) or a>=C('i1')-1 or (C('b8')-1<a<C('c1')-1):
        st=.375;pat=[1,3,2,4,3,2,4,1];k=0;x=np.ceil(a/st)*st
        while x<min(b,D-5)-.05:
            m=ns[pat[k%8]%len(ns)]+12;gg=.032*(1 if k%4==0 else .65)*g
            y=bell(hz(m));add(wet,x,y,gg,.6*np.sin(k*1.7));add(dry,x,y,gg*.35,.4*np.sin(k*1.7));k+=1;x+=st
# sea shimmer
nz=rng.normal(size=(N,2));sh=filt(filt(nz,900,'high'),3800);lf=.6+.4*np.sin(2*np.pi*.13*t)*np.sin(2*np.pi*.071*t+1)
w=ss(C('b5')+.5,E('b5'),t)*(1-ss(C('b6')-1,C('b6'),t))*.6+ss(C('b8')-.4,C('b8')+2,t)*(1-ss(C('c3')-.5,C('c3')+1,t))+ss(C('i1'),C('i2')+1,t)*(1-ss(C('i5')-.5,C('i5')+2,t))
wet+=sh*(lf*w*.012)[:,None]
low=filt(rng.normal(size=N),70);wet+=(low*.05*(ss(0,3,t)*(1-ss(TS,TS+.1,t))+.6*w))[:,None]
# effects
def boom(t0,g,f0=95):x=np.arange(int(3*SR))/SR;y=np.sin(2*np.pi*(38*x+(f0-38)/9*(1-np.exp(-9*x))))*np.exp(-x*1.7)+filt(rng.normal(size=len(x)),1800)*np.exp(-x*22)*.8;add(fx,t0,y,g);add(fxw,t0,y,g*.5)
def metal(t0,g):
    x=np.arange(int(3*SR))/SR
    for f,d in((412,3),(1093,4),(1711,6),(2630,8),(3920,11)):add(fxw,t0,np.sin(2*np.pi*f*x)*np.exp(-x*d),g*.12,rng.uniform(-.4,.4))
def whoosh(t0,L,g,up=True):
    x=np.arange(int(L*SR))/SR;u=x/L;y=rng.normal(size=len(x));lo=filt(y,500);hi=filt(filt(y,700,'high'),3500);e=(u**2.6*(1-ss(.96,1,u))) if up else np.sin(np.pi*u)**2;add(fxw,t0,(lo*(1-u)+hi*u)*e,g)
def tone(t0,f,L,g,pan=0):x=np.arange(int(L*SR))/SR;y=(np.sin(2*np.pi*f*x)+.3*np.sin(4*np.pi*f*x))*np.exp(-x*3/L)*np.minimum(1,x/.01);add(fx,t0,y,g*.5,pan);add(fxw,t0,y,g,pan)
boom(.5,.14,62);whoosh(TS-2.3,2.35,.22);boom(TS,.62);metal(TS,.5)
whoosh(C('b2')+.1,2,.06);whoosh(C('b3')+.2,1.8,.04,False)
def ks(t0,f,g,dec):
    n=int(5*SR);p=int(SR/f);b=filt(rng.uniform(-1,1,p),2500);y=np.zeros(n);y[:p]=b
    for i in range(p,n,p):
        s=y[i-p:i];q=dec*.5*(s+np.roll(s,1));y[i:i+p]=q[:max(0,min(p,n-i))]
    add(fx,t0,y,g*.5);add(fxw,t0,y,g)
ks(C('b6')+1.35,146.8,.28,.988);ks(C('b7')+.35,146.8,.28,.988)
x=np.arange(int((C('b8')-C('b7')-1)*SR))/SR;add(fxw,C('b7')+1,np.sin(2*np.pi*146.8*x+2*np.sin(2*np.pi*.7*x))*(.5+.3*np.sin(2*np.pi*3.1*x))*ss(1,3,x)*(1-ss(x[-1]-.8,x[-1],x)),.018)
whoosh(C('b8')+1.7,4,.05,False);whoosh(C('c1')+.7,2.8,.09,False);boom(E('c1')+.7,.16,70)
for k,n in(('c4',1),('c4b',2),('c4c',3)):tone(C(k)+.05,146.83*n,2.4,.1,(-.3,0,.3)[n-1])
x=np.arange(int(1.6*SR))/SR;add(fxw,C('c5')+1.0,np.sign(np.sin(2*np.pi*146.83*1.5*x*(1+.012*np.sin(40*x))))*np.minimum(1,x/.05)*(1-ss(1.1,1.6,x)),.012)
whoosh(C('c7')-.5,2,.06,False)
for k in range(3):boom(C('d2')+k*1.8,.06,60)
boom(C('d4'),.2,70);whoosh(C('d5')+.2,E('d5')-C('d5')-.2,.09)
for i in range(16):tone(C('d6')+1.55+(E('d6')-.1-C('d6')-1.5)*i/16,293.66*2**(i/16),.3,.028,.4)
whoosh(E('e2')+.1,2.2,.09,False)
for i in range(8):
    x=np.arange(int(.12*SR))/SR;add(fx,C('e3')+4.55+i*.3,filt(rng.normal(size=len(x)),1600)*np.exp(-x*45),.1)
whoosh(E('e3')+.3,1.8,.08,False);boom(C('e4')+1.5,.26,80)
tone(C('f3')+.2,587.3,2.5,.06);tone(C('f3')+.35,880,2.5,.04)
for d in(3.5,4.4,4.7,5.1):metal(C('f4')+d+.2,.1);tone(C('f4')+d+.2,90,.25,.1)
boom(C('g3')+4,.16,60);metal(C('g4')+1.5,.3);boom(C('g4')+1.5,.3)
whoosh(C('i3')-.3,2.4,.07,False);whoosh(C('i4')+1.9,E('i4')-C('i4')-.9,.09);boom(E('i4')+1.0,.3,70);boom(C('i5')+.1,.12,60)
# reverb
n=int(3.6*SR);ir=rng.normal(size=(n,2))*np.exp(-np.arange(n)/SR*1.9)[:,None];ir=filt(filt(ir,4200),160,'high');ir/=np.sqrt((ir**2).sum(0))
rv=lambda b:np.stack([fftconvolve(b[:,c],ir[:,c])[:N] for c in(0,1)],1)
mus=dry+.35*wet+.75*rv(wet);F=fx+.4*fxw+.6*rv(fxw)
# near-silence once the box is emptied
mus*=(1-.93*ss(C('b3')+1.2,E('b3')+.9,t)*(1-ss(C('b5')+1.5,E('b5')+.5,t)))[:,None]
v,r=sf.read('../../work/narr.wav');from scipy.signal import resample_poly
v=resample_poly(v,2,1);v=np.pad(v,(0,max(0,N-len(v))))[:N];v=filt(v,75,'high');v*=.11/np.sqrt((v[abs(v)>.01]**2).mean())
ev=np.sqrt(filt(v**2,2.2).clip(0));duck=1-.58*np.clip(ev/.05,0,1)
mus*=.043/np.sqrt((mus**2).mean())
mix=mus*duck[:,None]+F*.75*(1-.25*np.clip(ev/.05,0,1))[:,None]+(v+0)[:,None]
mix+=.05*rv(np.stack([v,v],1))
mix*=(1-ss(D-2.2,D-.05,t))[:,None]
print('peak',abs(mix).max(),'music rms',np.sqrt((mus**2).mean()))
mix=np.tanh(mix*1.05)
sf.write('../../work/mix.wav',mix,SR,subtype='PCM_24')
