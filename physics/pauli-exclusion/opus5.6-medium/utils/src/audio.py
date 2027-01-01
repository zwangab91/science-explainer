import numpy as np,soundfile as sf
from scipy.signal import resample_poly,butter,sosfilt,fftconvolve
from scipy.ndimage import uniform_filter1d
from vo import C,END
import scenes as S
SR=48000;N=int((END+.05)*SR);R=np.random.default_rng(5);A=lambda k:C[k][0];Z=lambda k:C[k][1]
f_=lambda m:440*2**((m-69)/12)
mus=np.zeros((N,2),np.float32);fx=np.zeros((N,2),np.float32)
def put(b,t,x,g=1.,pan=0.):
    i=int(t*SR)
    if i>=N or i<0:return
    x=x[:N-i];
    if x.ndim==1:x=np.stack([x*np.cos((pan+1)*np.pi/4),x*np.sin((pan+1)*np.pi/4)],1)*1.2
    b[i:i+len(x)]+=(x*g).astype(np.float32)
def pad(ns,d,br=1.6):
    x=np.arange(int((d+2.2)*SR))/SR;o=np.zeros((len(x),2))
    for m in ns:
        for c in(0,1):
            for dt in(-.0025,.0025):
                f=f_(m)*(1+dt+R.uniform(-.0008,.0008))
                for h in range(1,6):o[:,c]+=np.sin(2*np.pi*f*h*x+R.uniform(0,6))/h**br*(1+.15*np.sin(2*np.pi*.17*x+h+c))
    e=np.clip(x/1.6,0,1)**1.5*np.clip((d+2.2-x)/2.2,0,1)**1.5;return o*e[:,None]/len(ns)
def pluck(m,d=2.2,br=1.7,dec=2.4):
    x=np.arange(int(d*SR))/SR;f=f_(m);o=sum(np.sin(2*np.pi*f*h*np.sqrt(1+.0003*h*h)*x)/h**br*np.exp(-x*dec*(1+.55*h)) for h in range(1,7));return o*np.clip(x/.004,0,1)*np.clip((d-x)/.2,0,1)
def noise(d,lo,hi):
    return sosfilt(butter(2,[lo,hi],'bandpass',fs=SR,output='sos'),R.standard_normal(int(d*SR)))
def boom(d=5.,f0=70,f1=27):
    x=np.arange(int(d*SR))/SR;f=f1+(f0-f1)*np.exp(-x*5);return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-x*1.0)+noise(d,30,500)*np.exp(-x*2.4)*.8+noise(d,1500,7000)*np.exp(-x*6)*.22
# harmony: (start,[chords],level,arp)
Dm=[38,50,57,62,65];Bb=[34,46,53,58,65];F=[41,53,57,60,65];Cc=[36,48,55,60,64];Gm=[31,43,55,58,62];Am=[33,45,57,60,64];D=[38,50,57,62,66];G=[31,43,55,59,62];Em=[40,52,55,59,64];Bm=[35,47,54,59,62]
secs=[(0.2,S.FL-.2,[Dm,Bb,Gm,Am],.75,1),(S.FL+1.2,S.TT-.4,[Gm,Dm],.5,0),(S.TT,A('a1')-.2,[Dm,F],1.2,2),(A('a1')-.2,A('a4')-.3,[Dm,Bb,F,Cc,Gm],.65,1),(A('a4')-.3,A('b1')-.3,[F,Cc,Dm],.8,1),(A('b1')-.3,A('c1')-.3,[F,Cc,Dm,Bb,F,Cc,Bb,Cc],.8,2),(A('c1')-.3,A('d1')-.3,[Dm,Gm,Bb,Am],.7,0),(A('d1')-.3,A('d4')-.2,[Em,Cc,G,D],.6,1),(A('d4')-.2,A('d6')-.6,[Em,Am,Bm],.55,0),(A('d6')-.6,A('e1')-.2,[Cc,G,Em,D],.75,2),(A('e1')-.2,A('f1')-.4,[Dm,Bb,F,Cc,Gm],.75,1),(A('f1')-.4,A('g1')-.3,[Bb,Gm,Dm],1.0,0),(A('g1')-.3,END-.2,[G,D,Em,G,D],1.0,2)]
for a,b,ch,lv,ar in secs:
    n=max(len(ch) if ar!=2 else len(ch),1);k=max(1,round((b-a)/5.));d=(b-a)/k
    for i in range(k):
        c=ch[i%len(ch)] if i<k-1 or b<END-1 else D
        t=a+i*d;put(mus,max(t-.5,0),pad(c,d,1.75),.085*lv)
        if ar:
            st=d/8 if ar==1 else d/12;sq=[c[1]+12,c[2]+12,c[3]+12,c[4]+12,c[3]+12,c[2]+24-12,c[4]+12,c[3]+24]
            for j in range(int(d/st-1e-6)+0):
                if ar==1 and R.random()<.35:continue
                put(mus,t+j*st+R.uniform(0,.012),pluck(sq[(j*3+i)%8]),(.040 if ar==1 else .048)*lv*(1 if j%4==0 else .72),R.uniform(-.5,.5))
# --- effects tied to the picture
x=np.arange(int(3.2*SR))/SR
FL=S.FL;up=noise(3.2,300,6000)*(x/3.2)**3*.35+np.sin(2*np.pi*np.cumsum(90*2**(x/3.2*3.2))/SR)*(x/3.2)**3*.25;up*=np.clip((3.2-x)/.05,0,1);put(fx,FL-3.25,up,.42)
put(fx,FL,boom(7,90,24),.75)
put(fx,S.TT+.2,boom(4,60,33),.16)
ch=lambda t,m,g=.05,p=0:put(fx,t,pluck(m,1.4,1.2,4.),g,p)
drop=A('a3')+3.6
for k in range(40):ch(drop+1.2+1.0*S.h01(k*3+1),74+int(R.integers(0,8)),.010,R.uniform(-.5,.5))
pau=A('a4')+4.35;sc=[62,65,69,72,74,77,81,84]
for k in range(30):ch(pau+1.0+.035*k,sc[k%8],.020*(1-k/45),R.uniform(-.6,.6))
ch(A('a5')+2.6,50,.12);ch(A('a5')+2.62,51,.09)
ch(A('b1')+3.3,69,.07);ch(A('b2')+1.2,72,.07);ch(A('b3')+4.0,76,.08,.2)
for i in range(7):ch(S.TB4+.21*i+.3,[72,74,76,77,79,81,84][i],.05,.3)
ch(Z('b4')+.2,60,.09,.3)
for r in range(6):ch(A('b5')+r*.42,[60,65,69,72,77,81][r],.04)
dr=A('c1')+1.9
for k in range(40):ch(dr+1.+1.5*S.h01(k*3+1),67-int(R.integers(0,14)),.016,R.uniform(-.5,.5))
put(fx,dr+2.2,boom(2.5,60,35),.16)
for i,t in enumerate((A('c2')+4.6,A('c2')+5.7,A('c2')+6.8,A('c2')+7.9)):ch(t,74-5*i,.06,.5)
def whoosh(t,d,g):
    y=np.arange(int(d*SR))/SR;put(fx,t,noise(d,200,1800)*np.sin(np.pi*y/d)**2,g)
whoosh(A('a1')+.4,2.6,.10);whoosh(A('d3')+.2,2.6,.07);whoosh(A('d5')+.4,2.4,.05);whoosh(A('g2')-.4,3.5,.06);whoosh(A('f1')+3.5,3.,.09)
fi=Z('d7')-1.5
for k in range(60):
    if k%2==0:ch(A('d7')+1.8+k*(fi-A('d7')-1.)/60,84,.012+.0004*k)
y=np.arange(int(1.9*SR))/SR;put(fx,fi,(np.sin(2*np.pi*110*y)+.6*np.sin(2*np.pi*220.6*y)+.3*np.sin(2*np.pi*331*y))*np.clip(y/.02,0,1)*np.clip((1.9-y)/.8,0,1),.05)
dw=[A('e1')+4.6,A('e1')+5.9]+[A('e1')+7.0+.3*i for i in range(5)]
for i,t in enumerate(dw):ch(t+.35,57+[0,3,7,12,15,19,24][i],.055)
y=np.arange(int(4.*SR))/SR;put(fx,A('e2')+.2,np.sin(2*np.pi*np.cumsum(55*(1+.42*(.5-.5*np.cos(np.pi*np.clip(y/3.4,0,1)))))/SR)*np.sin(np.pi*y/4)*(1+.0*y),.12)
put(fx,A('f1')+3.8,boom(5,50,28),.22)
# reverb
L=int(2.6*SR);ir=R.standard_normal((L,2))*np.exp(-np.arange(L)/SR*2.6)[:,None];ir=sosfilt(butter(1,[180,5200],'bandpass',fs=SR,output='sos'),ir,axis=0);ir/=np.sqrt((ir**2).sum(0))
def rev(b,w): return b+w*np.stack([fftconvolve(b[:,c],ir[:,c])[:N] for c in(0,1)],1)
mus=rev(mus,.55);fx=rev(fx,.40)
vo=np.zeros(N)
for k in C:
    v,sr=sf.read(f'vo/{k}.wav');v=resample_poly(v,2,1);i=int(C[k][0]*SR);v=v[:N-i];vo[i:i+len(v)]+=v
vo=sosfilt(butter(2,75,'highpass',fs=SR,output='sos'),vo);vr=np.stack([fftconvolve(vo,ir[:,c])[:N] for c in(0,1)],1)*.035
env=uniform_filter1d(np.abs(vo),int(.25*SR));du=1/(1+env*9)
du=uniform_filter1d(du,int(.3*SR))[:,None]
mix=vo[:,None]*1.0+vr+mus*du*.95+fx*(.45+.55*du)
mix*=np.clip((END-np.arange(N)/SR)/1.6,0,1)[:,None]
def rms(a):return 20*np.log10(np.sqrt((a**2).mean())+1e-9)
act=env>.02
print('voice',rms(vo[act]),'music under',rms((mus*du)[act]),'fx under',rms((fx*(.45+.55*du))[act]),'peak',np.abs(mix).max())
mix=np.tanh(mix*.9)/.9 if np.abs(mix).max()>1 else mix
sf.write('cache/mix.wav',mix,SR,subtype='FLOAT')
