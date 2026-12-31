import numpy as np,soundfile as sf,json
from scipy.signal import butter,sosfilt,fftconvolve,resample_poly
sr=48000;J=json.load(open('timing.json'));D=J['dur'];Q={c['id']:c for c in J['cues']};S=lambda i:Q[i]['s'];E=lambda i:Q[i]['e']
N=int(D*sr);t=np.arange(N)/sr;R=np.random.default_rng(1)
f=lambda m:440*2**((m-69)/12)
def lp(x,c,o=2,k='low'):return sosfilt(butter(o,np.array(c)/(sr/2),k,output='sos'),x,axis=0)
def env(pts):return np.interp(t,[p[0] for p in pts],[p[1] for p in pts])
mus=np.zeros((N,2));wet=np.zeros((N,2));sfx=np.zeros((N,2));sw=np.zeros((N,2))
def put(B,x,at,g=1,pan=0):
    i=int(at*sr)
    if i>=N or i<0:return
    x=x[:N-i];B[i:i+len(x),0]+=x*g*np.cos((pan+1)*np.pi/4)*1.41;B[i:i+len(x),1]+=x*g*np.sin((pan+1)*np.pi/4)*1.41
beat=60/88;bar=4*beat
# chords per bar pairs: Dm9 Bbmaj7 Fadd9 C6 ; final section major lift
A=[[50,57,60,64,65],[46,53,57,62,65],[41,53,57,60,67],[48,55,60,64,69]]
T_=[[50,57,60,64,65],[50,58,62,65,69],[46,53,58,62,65],[45,52,57,61,64]] # tense
def sect(x):
    if S('d3')<=x<S('e1'):return T_
    return A
nb=int(D/bar)+1
for b in range(nb):
    at=b*bar;ch=sect(at)[(b//2)%4]
    if b%2==0:
        L=int((2*bar+1.6)*sr);tt=np.arange(L)/sr;e=np.minimum(1,tt/1.4)*np.clip((2*bar+1.6-tt)/1.6,0,1)
        for ci,n in enumerate(ch):
            for d,p in((-.05,-.7),(.05,.7),(0,0)):
                ph=2*np.pi*f(n+d)*tt+R.random()*6
                x=sum(np.sin(k*ph)/k**1.7 for k in range(1,6))*e*(1+.15*np.sin(2*np.pi*.23*tt+ci));put(wet,x,at,.017,p)
        x=np.sin(2*np.pi*f(ch[0]-12)*tt)+.3*np.sin(2*np.pi*f(ch[0])*tt);put(mus,x*e,at,.075)
arp=env([(0,0),(5,.25),(S('a4'),.5),(S('a6')-.3,.6),(S('b1'),1),(S('c4'),1),(S('c4')+.6,.0),(S('c7'),.05),(S('c8'),.45),(S('d1'),1),(S('d5'),1.2),(S('d6'),.3),(S('e1'),.3),(S('e2'),1),(S('f1'),.8),(S('g1'),.8),(S('g4'),1),(S('h1'),.6),(S('h5')-.6,.9),(S('h5'),.0),(D,0)])
pat=[0,2,4,3,1,3,4,2,0,2,4,3,1,4,3,2]
for i in range(int(D/(beat/2))):
    at=i*beat/2;g=arp[min(N-1,int(at*sr))]
    if g<.02:continue
    ch=sect(at)[int(at/bar+1e-6)//2%4];n=ch[pat[i%16]]+12;tt=np.arange(int(1.1*sr))/sr
    x=np.sin(2*np.pi*f(n)*tt+1.6*np.exp(-tt*9)*np.sin(2*np.pi*2*f(n)*tt))*np.exp(-tt*4.2)*np.minimum(1,tt/.003)
    pn=.55*np.sin(i*1.3);put(mus,x,at,.03*g*(1+.3*(i%4==0)),pn);put(wet,x,at,.03*g,-pn)
pul=env([(0,0),(S('b1')-.1,0),(S('b1')+1,.6),(S('c4')-.1,.8),(S('c4'),0),(S('d2'),0),(S('d2')+.3,.7),(S('d4'),1),(S('d5')+2,1.1),(S('d6'),0),(S('e2'),0),(S('e2')+.4,.8),(S('f4')+2.7,.7),(S('f4')+3,.15),(S('f4')+6.3,.2),(S('f4')+6.6,.8),(S('g4')+7,.9),(S('h1'),.3),(S('h4'),.5),(S('h5')-.2,0),(D,0)])
for i in range(int(D/beat)):
    at=i*beat;g=pul[int(at*sr)]
    if g<.03:continue
    tt=np.arange(int(.3*sr))/sr;put(mus,np.sin(2*np.pi*(46*tt+2.2*(1-np.exp(-tt*28))))*np.exp(-tt*13),at,.16*g)
    h=lp(R.standard_normal(int(.06*sr)),7000,2,'high')*np.exp(-np.arange(int(.06*sr))/sr*70);put(mus,h,at+beat/2,.022*g,.3)
mus=lp(mus,9000)
# ---- sfx
def whoosh(at,L=1.1,g=.1,up=True,pan=0):
    n=int(L*sr);u=np.arange(n)/n;x=R.standard_normal(n);a=lp(x,[250,900],2,'band');b=lp(x,[1200,4200],2,'band');m=u if up else 1-u
    e=np.sin(np.pi*u**(1.6 if up else .6))**2;y=(a*(1-m)*1.5+b*m)*e;put(sfx,y,at-L*.6,g,pan);put(sw,y,at-L*.6,g*.6,-pan)
def boom(at,g=.35,f0=42):
    tt=np.arange(int(2.6*sr))/sr;x=np.sin(2*np.pi*(f0*tt+3*(1-np.exp(-tt*12))))*np.exp(-tt*1.9);put(sfx,x,at,g);put(sw,lp(R.standard_normal(len(tt)),500)*np.exp(-tt*7),at,g*.7)
def bell(at,n,g=.06,p=0,dk=2.2):
    tt=np.arange(int(2.4*sr))/sr;x=(np.sin(2*np.pi*f(n)*tt)+.4*np.sin(2*np.pi*f(n)*2.756*tt)*np.exp(-tt*5))*np.exp(-tt*dk)*np.minimum(1,tt/.002);put(sfx,x,at,g,p);put(sw,x,at,g,-p)
def tick(at,g=.05,fr=2100,p=0):
    tt=np.arange(int(.05*sr))/sr;put(sfx,np.sin(2*np.pi*fr*tt)*np.exp(-tt*110),at,g,p)
def horn(at,n1,g=.02,p=0,L=.35):
    tt=np.arange(int(L*sr))/sr;e=np.minimum(1,tt/.02)*np.clip((L-tt)/.05,0,1);x=sum(np.tanh(2*np.sin(2*np.pi*q*tt)) for q in(n1,n1*1.26))*e;x=lp(x,1800);put(sfx,x,at,g*.5,p);put(sw,x,at,g*1.6,p)
boom(.35,.4);bell(.4,74,.045,-.3);bell(.55,81,.035,.3)
# city street bed
bed=lp(R.standard_normal((N,2)),[90,520],2,'band');be=env([(0,.0),(.8,1),(S('a2'),1),(S('a3'),.35),(S('a4'),.25),(22.4,.1),(22.55,.9),(24,.9),(24.05,0),(S('b1'),.12),(S('c4'),.35),(S('c4')+.6,.0),(S('c9'),0),(S('d1'),.2),(S('d5')+1,.45),(S('d9'),.3),(S('e1')+2,.2),(S('f1')-.1,.2),(S('f1')+.1,.6),(S('f4')+2.5,.6),(S('f4')+3.4,.1),(S('f4')+6.2,.1),(S('f4')+7.2,.6),(S('g1')-.3,.5),(S('g1')-.1,0),(D,0)])
sfx+=bed*be[:,None]*.085
for a,n,p in[(.7,350,-.6),(2.4,415,.5),(5.2,310,-.2),(8.9,392,.6),(9.5,330,-.6),(22.8,370,.4),(23.4,311,-.5),(S('d5')+2.6,349,.3),(S('d5')+3.6,300,-.4)]:horn(a,n,.022,p)
boom(S('a1')+4.5,.22);whoosh(S('a3')+.3,2,.08);
for x in(22.49,24.03,24.86):whoosh(x,.5,.12);tick(x,.05,900)
for i in range(5):tick(24.05+i*.14,.09,1500+i%2*400,-.5+i%2)
whoosh(S('a6')+.1,1.6,.14);boom(S('a6')+.35,.5);bell(S('a6')+.4,74,.05,-.3);bell(S('a6')+.55,81,.04,.3)
for i in('b2','b3'):whoosh(S(i)+1.6,2.4,.06,True,-.3)
for x in(S('b1')+1.7,S('b2')+1.9,S('b2')+4.1,S('b3')+1.6,S('b3')+2.8,S('b4')+.9,S('b5')+1.1,S('c1')+.9,S('c2')+1.3,S('c6')+.45,S('c6')+.6,S('d1')+2.3,S('d3')+1,S('d6')+1,S('d7')+1.8,S('d7')+2.7):tick(x,.05,1300);bell(x,86,.012)
for i in range(18):tick(S('c2')+1.6+i*.27,.025,1700,(-1)**i*.5)
bell(S('c3')+3.7,77,.05);bell(S('c3')+3.8,81,.04)
# freeze
tt=np.arange(int(1.4*sr))/sr;put(sw,np.sin(2*np.pi*np.cumsum(420*np.exp(-tt*2.4)+40)/sr)*np.exp(-tt*2),S('c4')+.2,.16);boom(S('c4')+.8,.25,50)
bell(S('c5')-.4,79,.05)
for i in range(14):bell(S('c7')+i*.12,[74,76,79,81,84,86,88][i%7]+(12 if i>6 else 0),.014,-.8+i*.12,3)
bell(87.95,74,.05,-.3);bell(88.0,78,.05,.3);bell(88.05,81,.05)
whoosh(S('c9')+.4,1.8,.09)
whoosh(S('d1')+4,3.4,.12);bell(S('d1')+4.8,86,.05);boom(S('d1')+4.8,.18,55)
whoosh(S('d2')+3.2,3.2,.1,True,.4)
n0=S('d3');x=n0
while x<S('d5'):tick(x,.022,1500,.5*np.sin(x*9));x+=max(.09,.5-.045*(x-n0))
boom(S('d5')+1.2,.4,38);boom(S('d8')+3.6,.25,36)
boom(S('e1')+.9,.5,45);whoosh(S('e1')+.9,.8,.14,False);whoosh(S('e2')+1.6,2,.09);bell(S('e2')+3,81,.05);bell(S('e2')+3.12,86,.04)
for i in('f1','g1','h1'):whoosh(S(i)-.1,1.2,.13)
for z,p in((S('f1')+1.5,-.5),(S('f1')+3.6,.5),(S('f3')+.9,-.5)):whoosh(z,1.6,.07,False,p)
bell(S('f3')+.1,79,.03);bell(S('f3')+1.2,81,.03)
for i in range(5):tick(S('f4')+3.0+i*.6,.05,2000 if i%2 else 1600)
whoosh(S('f4')+4.7,2.4,.09);bell(S('f4')+6.3,81,.05);horn(S('f4')+6.9,392,.02,.4)
cr=lp(R.standard_normal((N,2)),[350,1600],2,'band')*(1+.3*lp(R.standard_normal((N,2)),4)*40);ce=np.interp(t,[24.8,24.9,26.2,26.4,S('g1')-.2,S('g1')+.4,S('g4'),S('g4')+3,S('h1')-.2,S('h1')],[0,.8,.8,0,0,.35,.45,.2,.2,0])
SH=[(24.95,0),(S('g2')+.35,0),(S('g2')+1.75,0),(S('g2')+3.1,0),(S('g3')+.1,1),(S('g3')+1.35,0),(S('g3')+2.6,1),(S('g3')+3.75,1)]
for a,go in SH:
    tt=np.arange(int(.22*sr))/sr;put(sfx,np.sin(2*np.pi*(85*tt+2.5*(1-np.exp(-tt*45))))*np.exp(-tt*22),a,.5);put(sfx,lp(R.standard_normal(len(tt)),1500)*np.exp(-tt*60),a,.25);whoosh(a+.35,.6,.05)
    if go:ce=ce+np.interp(t,[a+.5,a+.75,a+2.2],[0,1.1,0])
    else:put(sfx,lp(R.standard_normal(len(tt)),900)*np.exp(-tt*45),a+.6,.4)
sfx+=cr*ce[:,None]*.05
for i in range(20):bell(S('g4')+.4+i*.16,[74,77,81,84,86,89][i%6],.012,np.sin(i),3)
bell(S('h2')+5.1,81,.04);whoosh(S('h5')-.1,2.2,.12);boom(S('h5')+.2,.55,37)
for n in(50,57,62,66,69,74,78,81):
    tt=np.arange(int(5.2*sr))/sr;put(sw,sum(np.sin(2*np.pi*f(n)*k*tt)/k**2 for k in(1,2,3))*np.minimum(1,tt/.05)*np.exp(-tt*.75),S('h5')+.15,.03,R.random()*1.4-.7)
wet*=env([(0,0),(2,1),(S('h5')-.4,1),(S('h5')+.6,0),(D,0)])[:,None];mus*=env([(0,1),(S('h5')-.2,1),(S('h5')+.8,0),(D,0)])[:,None]
ir=R.standard_normal((int(3*sr),2))*np.exp(-np.arange(int(3*sr))/sr*2.3)[:,None];ir=lp(ir,4500);ir/=np.sqrt((ir**2).sum(0))
rv=lambda x:np.stack([fftconvolve(x[:,i],ir[:,i])[:N] for i in(0,1)],1)
M=mus+wet*.8+rv(wet)*.75;X=sfx+rv(sw)*.9
v,_=sf.read('voice.wav');v=resample_poly(v,2,1);v=np.pad(v,(0,max(0,N-len(v))))[:N];v=lp(v,75,2,'high')
e=np.sqrt(lp(v**2,6,1).clip(0));cp=np.minimum(1,(.12/np.maximum(e,1e-4))**.35);v=v*cp;v/=np.sqrt(np.mean(v[abs(v)>.01]**2));v*=.13
act=np.clip(np.sqrt(lp(v**2,3,1).clip(0))/.05,0,1);duck=1-.5*act
vv=np.stack([v,v],1);vr=rv(vv)*.035
mr=np.sqrt(np.mean(M**2));M*=.05/mr
Y=vv+vr+M*duck[:,None]+X*(1-.35*act)[:,None]*.8
Y=np.tanh(Y*1.1)/1.05;Y[-int(.6*sr):]*=np.linspace(1,0,int(.6*sr))[:,None]
sf.write('mix.wav',Y*.95,sr);r=lambda x:20*np.log10(np.sqrt(np.mean(x**2))+1e-9);print('v',r(vv),'m',r(M*duck[:,None]),'x',r(X),'pk',abs(Y).max())
for k in('a1','b4','c5','c8','d4','f2','g2','h2'):
    a,b=int(S(k)*sr),int(E(k)*sr);print(k,round(r(vv[a:b])-r((M*duck[:,None]+X*.6)[a:b]),1),end='  ')
