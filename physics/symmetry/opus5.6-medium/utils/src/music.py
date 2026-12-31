import numpy as np,json,sys
from scipy.signal import fftconvolve,butter,sosfilt
import soundfile as sf
sys.path.insert(0,'src')
C=json.load(open('src/cues.json')); sr=48000; END=C['END']['s']; N=int((END+.5)*sr); rs=np.random.RandomState(4)
at=lambda i,f=0:C[i]['s']+f*(C[i].get('e',C[i]['s'])-C[i]['s'])
dry=np.zeros((N,2)); wet=np.zeros((N,2)); fx=np.zeros((N,2)); fxw=np.zeros((N,2))
f=lambda m:440*2**((m-69)/12)
def put(b,t,s,g=1,pan=0):
    i=int(t*sr); 
    if i<0: s=s[-i:]; i=0
    s=s[:max(0,N-i)]; l,r=np.cos((pan+1)*np.pi/4),np.sin((pan+1)*np.pi/4)
    b[i:i+len(s),0]+=s*g*l*1.3; b[i:i+len(s),1]+=s*g*r*1.3
def env(n,a,r): e=np.ones(n);A=min(int(a*sr),n);R_=min(int(r*sr),n);e[:A]*=np.sin(np.linspace(0,np.pi/2,A))**2;e[-R_:]*=np.cos(np.linspace(0,np.pi/2,R_))**2;return e
lp=lambda s,c,o=2:sosfilt(butter(o,c,fs=sr,output='sos'),s,axis=0)
hp=lambda s,c,o=2:sosfilt(butter(o,c,'high',fs=sr,output='sos'),s,axis=0)
def pad(t0,t1,notes,g,bright=900):
    n=int((t1-t0+2.4)*sr);t=np.arange(n)/sr
    for k,m in enumerate(notes):
        for d,p in((-.07,-.7),(.0,0),(.07,.7)):
            fr=f(m+d);ph=rs.rand()*6.28;s=sum(np.sin(2*np.pi*fr*h*t+ph*h+.4*np.sin(t*.7+k+h))/h**1.7 for h in range(1,7) if fr*h<6000)
            s=lp(s*env(n,2.0,2.4)*(1+.15*np.sin(t*.9+k*2+p)),bright,1);put(wet,t0-.8,s,g*.030,p);put(dry,t0-.8,s,g*.016,p)
def sub(t0,t1,m,g): n=int((t1-t0+1.5)*sr);t=np.arange(n)/sr;put(dry,t0-.5,(np.sin(2*np.pi*f(m)*t)+.25*np.sin(4*np.pi*f(m)*t))*env(n,1.2,1.5),g*.10)
def piano(b,bw,t0,m,g,dec=2.4,pan=0):
    n=int(dec*2*sr);t=np.arange(n)/sr;fr=f(m);s=np.zeros(n)
    for h in range(1,9):
        fh=fr*h*np.sqrt(1+.0004*h*h)
        if fh<9000:s+=np.sin(2*np.pi*fh*t)*np.exp(-t*(1+.55*h)/dec*1.6)/h**1.75
    s*=np.minimum(1,t/.006);s+=lp(rs.randn(n)*np.exp(-t*60),700)*.12;put(b,t0,s,g*.10,pan);put(bw,t0,s,g*.10,pan)
def bell(t0,m,g,dec=1.8,pan=0):
    n=int(dec*2.5*sr);t=np.arange(n)/sr;fr=f(m);s=sum(a*np.sin(2*np.pi*fr*r*t)*np.exp(-t*d/dec) for r,a,d in((1,1,2),(2.76,.35,4),(5.4,.12,8)));put(fx,t0,s*np.minimum(1,t/.002),g*.05,pan);put(fxw,t0,s,g*.09,pan)
def whoosh(tc,g,up=1.2,dn=1.2):
    n=int((up+dn)*sr);t=np.arange(n)/sr;e=np.where(t<up,(t/up)**2.2,np.exp(-(t-up)*3/dn))
    x=rs.randn(n);a=hp(lp(x,900),180);put(fx,tc-up,a*e,g*.12);put(fxw,tc-up,a*e,g*.14)
def thud(t0,g,fr=62):
    n=int(1.1*sr);t=np.arange(n)/sr;s=np.sin(2*np.pi*(fr*t+18*(1-np.exp(-t*24))/24*2))*np.exp(-t*5)+lp(rs.randn(n)*np.exp(-t*70),2500)*.35;put(fx,t0,s,g*.30);put(fxw,t0,s,g*.12)
# harmony (sub note, chord), sections
D=[38,[50,57,62,66,69]];Bm=[35,[47,54,62,66,69]];G_=[31,[43,55,59,62,69]];A_=[33,[45,57,61,64,69]];Em=[40,[52,55,59,66,71]];Fs=[30,[42,54,57,61,64]];Gm=[31,[43,55,58,62,67]]
P=[]  # (t0,t1,chord,gain,arp gain)
def sec(a,b,ch,g,ar,br=900):
    n=len(ch);w=(b-a)/n
    for i,c in enumerate(ch):P.append((a+i*w,a+(i+1)*w,c,g,ar,br))
bk=at('a2',.75)
sec(.2,bk,[D],.8,.0,700); sec(bk+1.3,at('a5')-.2,[Bm,G_],.7,.35); sec(at('a5')-.2,at('b1')-.4,[Em,A_,D],1.1,.5,1400)
sec(at('b1')-.4,at('b4')-.4,[D,Bm,G_,A_],.8,.8); sec(at('b4')-.4,at('c1')-.5,[Bm,D],.6,.3)
sec(at('c1')-.5,at('c4')-.4,[G_,D,Em,Bm,A_],.85,.8); sec(at('c4')-.4,at('d1')-.3,[Bm,Fs,G_,D,A_],.85,.6)
sec(at('d1')-.3,at('e1')-.4,[Em,Bm,G_,D],.95,.7,1200); sec(at('e1')-.4,at('f1')-.4,[Bm,G_,D,A_,Bm,G_],.85,.75)
sec(at('f1')-.4,at('g1')-.4,[D,G_,Bm,A_],1.15,1.,1500); sec(at('g1')-.4,at('h1')-.4,[Em,Fs,G_,Bm,A_],.85,.6)
sec(at('h1')-.4,at('h3')+.35,[Em,G_,A_,A_],1.1,.9,1700); sec(at('h3')+.55,at('h4')+.2,[D],2.2,1.4,3200)
sec(at('h4')+.2,at('i1')-.4,[Bm,G_,D],.8,.4); sec(at('i1')-.4,at('j1')-.4,[Fs,Bm,Gm,D],.8,.3,700)
sec(at('j1')-.4,at('j3')-.2,[G_,D,Bm,A_],1.,.9,1300); sec(at('j3')+1.7,END-.9,[D],1.0,.0,1000)
beat=.75
for k,(a,b,(sb,ch),g,ar,br) in enumerate(P):
    pad(a,b,ch,g,br);sub(a,b,sb if sb>32 else sb+12*(sb<31),g*.9)
    if ar:
        pat=[0,2,4,3,1,4,2,3];t=a+.1;i=0
        while t<b-.2:
            if ar>.5 or i%2==0:piano(dry,wet,t+rs.rand()*.02,ch[pat[i%8]]+12*(i%8 in(2,5))+(0 if ar<1 else 12*(i%4==3)),ar*(.32+.14*rs.rand())*(1.25 if i%4==0 else 1),pan=.5*np.sin(i*1.3))
            t+=beat/(1 if ar<.9 else 2);i+=1
# growth sparkles, sfx
for i in range(14):bell(.4+i*.21,74+[0,4,7,12,16,19][rs.randint(6)],.35*(i/14+.2),1.,rs.rand()*1.6-.8)
whoosh(bk+.1,.7,.5,.4);whoosh(at('j3',.75)+.1,.7,.5,.4)
for i,m in enumerate((74,78,81)):bell(at('a4')+.5+i*.55,m,.8,1.6,-.4+.4*i)
for i in range(6):bell(at('b1',.3)+i*.95+.3,69+[0,2,5,7,9,12][i],.35,1.)
for t in(at('b4',.55),at('b5',.55),at('b6',.6)):thud(t,.8);bell(t,81,.6,.8)
thud(at('b7',.62),1.2);bell(at('b7',.62),81,.9);bell(at('b7',.62),76,.6)
thud(at('c3',.62),.7);bell(at('c3',.62),78,.6)
bell(at('c7',.62),86,1.1,1.6,.4)
whoosh(at('c5',.7),.6);whoosh(at('c6',.15),.5,.7,.9);whoosh(at('c6',.5),.5,.7,.9)
whoosh(at('d3',.2),.9,1.4,1.8);thud(at('d4',.12),1.)
for i in range(7):bell(at('e2',.55)+i*.12,74+[0,2,4,7,9,12,14][i],.5,1.2,-.6+.2*i)
whoosh(at('e3',.2),.8,.8,1.2);bell(at('e4',.8),88,1.0,1.8,-.2)
for i,x in enumerate((0,.18,.38)):bell(at('f2',x)+.1,[74,78,81][i],.8,1.8,(i-1)*.6)
bell(at('f1',.6),86,.8,2.4);whoosh(at('f1',.6),.7,1.2,1.5);whoosh(at('g2',.6),.6,1.2,1.4);whoosh(at('g3',.6),.9,1.5,2)
whoosh(at('h1',.75),.9,1.5,2.);whoosh(at('h3',.4),2.0,2.6,2.2)
for i,m in enumerate((62,69,74,78,81,86)):piano(dry,wet,at('h3',1)-.05+i*.05,m,1.1,3.2,(i-2.5)*.2)
thud(at('h3',1)-.05,1.1,45)
whoosh(at('i1',.33),.7,1.2,1.5)
for i in range(19):bell(at('i2',.35)+i*.095+.06,74+[0,2,4,7,9][i%5]+12*(i//10),.32,.7,np.sin(i)*.7)
for i,m in enumerate((74,81)):bell(at('j4',1)+1.1+i*.35,m,.7,1.8,-.3+.6*i)
n=int(3.4*sr);t=np.arange(n)/sr;ir=np.stack([lp(rs.randn(n),5200,1)*np.exp(-t*2.1) for _ in(0,1)],1);ir[:int(.018*sr)]=0;ir=hp(ir,170);ir/=np.sqrt((ir**2).sum(0))
rev=lambda b:np.stack([fftconvolve(b[:,c],ir[:,c])[:N] for c in(0,1)],1)
mus=dry+rev(wet)*.8;sfx=fx+rev(fxw)*.7
# silence around blinks
g=np.ones(N);tt=np.arange(N)/sr
for b in(bk,at('j3',.75)):g*=1-.93*np.clip((tt-b)/.25,0,1)*(1-np.clip((tt-b-1.25)/.8,0,1))
mus*=g[:,None]
v,r0=sf.read('audio/vo.wav');v=np.interp(np.arange(N)/sr,np.arange(len(v))/r0,v,right=0);v=hp(v,75);v+=.10*(v-lp(v,3500))
v=np.tanh(v/np.abs(v).max()*1.5)/np.tanh(1.5)*.82
vv=np.stack([v,v],1);vv+=rev(vv)*.022
e=np.convolve(np.abs(v)>.02,np.ones(int(.5*sr))/(.5*sr),'same')if 0 else lp((np.abs(v)>.03).astype(float),1.6);duck=1-.45*np.clip(e*1.7,0,1)
mus*=.066/np.sqrt((mus**2).mean())
sfx*=.30/np.percentile(np.abs(sfx),99.7)
m=mus*duck[:,None]+sfx*(1-.3*(1-duck[:,None])/.52)*.8+vv
m*=np.clip((END-tt)/1.6,0,1)[:,None];m=np.tanh(m*.95)
sf.write('audio/mix.wav',m,sr,subtype='PCM_24');R=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9)
print('peak',np.abs(m).max(),'vo',R(v),'mus ducked',R(mus*duck[:,None]),'sfx',R(sfx))

sp=np.abs(lp(np.abs(v),4))>.05
print('speech',R(v[sp]),'music under speech',R((mus*duck[:,None])[sp]),'sfx under',R(sfx[sp]*.8),'music alone',R(mus[~sp]))
h=(tt>at('h3',1))&(tt<at('h3',1)+1.5);print('climax',R(m[h]))
