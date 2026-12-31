import numpy as np,soundfile as sf,json
from scipy.signal import fftconvolve,butter,sosfilt,resample_poly
J=json.load(open('web/timeline.json'));DUR=J['dur'];L=J['lines'];T0=lambda i:L[i]['t0'];T1=lambda i:L[i]['t1']
def w(i,s):x=L[i]['text'];return T0(i)+x.index(s)/len(x)*(T1(i)-T0(i))
SR=48000;N=int(DUR*SR);R=np.random.default_rng(6);mus=np.zeros((N,2));fx=np.zeros((N,2));wet=np.zeros((N,2));f=lambda m:440*2**((m-69)/12)
def filt(x,fc,k='low',o=2):return sosfilt(butter(o,np.array(fc)/(SR/2),k,output='sos'),x,axis=0)
def add(b,x,t,g=1,pan=0):
    i=int(t*SR)
    if i<0 or i>=len(b):return
    x=x[:len(b)-i]
    if x.ndim==1:x=np.stack([x*np.sqrt(.5*(1-pan)),x*np.sqrt(.5*(1+pan))],1)
    b[i:i+len(x)]+=x*g
def env(n,a,r):
    e=np.ones(n);A=max(1,min(n//2,int(a*SR)));Q=max(1,min(n//2,int(r*SR)));e[:A]=.5-.5*np.cos(np.pi*np.arange(A)/A);e[-Q:]*=.5+.5*np.cos(np.pi*np.arange(Q)/Q);return e
def strings(m,d,br=1.6):
    n=int(d*SR);t=np.arange(n)/SR;o=np.zeros((n,2))
    for c in(0,1):
        for dt in(-.07,.0,.06):
            q=f(m+dt*(1 if c else -1));ph=R.random()*6.28;v=.004*np.sin(2*np.pi*(5.1+dt)*t+ph)
            for h in range(1,9):
                if q*h<7000:o[:,c]+=np.sin(2*np.pi*q*h*(t+v/ (2*np.pi*5))+ph*h)/h**br/3
    return o*env(n,1.3,1.8)[:,None]
def piano(m,v=1,d=3.2):
    n=int(d*SR);t=np.arange(n)/SR;q=f(m);x=sum(np.sin(2*np.pi*q*h*np.sqrt(1+.0004*h*h)*t+h)*np.exp(-t*(1.1+.55*h*(q/300)**.5))*v**(h*.12)/h**1.25 for h in range(1,10) if q*h<9000)
    x+=.06*filt(R.standard_normal(n),1800)*np.exp(-t*60);return v*x*np.minimum(1,t/.003)*env(n,.001,.6)
def mar(m,v=1):n=int(1.0*SR);t=np.arange(n)/SR;q=f(m);return v*(np.sin(2*np.pi*q*t)*np.exp(-t*5.5)+.35*np.sin(2*np.pi*3.93*q*t)*np.exp(-t*16)+.12*np.sin(2*np.pi*9.4*q*t)*np.exp(-t*40))*np.minimum(1,t/.002)
def bell(m,v=1):n=int(2.4*SR);t=np.arange(n)/SR;q=f(m);return v*(np.sin(2*np.pi*q*t)*np.exp(-t*2.2)+.28*np.sin(2*np.pi*2.76*q*t)*np.exp(-t*6)+.2*np.sin(2*np.pi*2*q*t)*np.exp(-t*3))*np.minimum(1,t/.002)
# chords (D minor world, major at the end): bass, then upper notes
A=[[38,57,62,65],[34,58,62,65],[41,57,60,65],[36,55,60,64]];B=[[38,57,62,65],[43,58,62,67],[34,58,62,65],[33,57,61,64]];C=[[41,57,60,65],[36,55,60,64],[38,57,62,65],[34,58,62,65]];E=[[34,58,62,65],[36,60,64,67],[41,57,60,65],[41,60,65,69]]
fst=T0(34)-.4
sec=[# start, end, chords, strings, marimba pulse, piano
(0.3,T0(4)-.3,A,.9,0,.55),(T0(4)-.3,T0(5)-.4,A,1,0,.7),(T0(5)-.4,T0(9)-.3,A,.35,.6,.25),(T0(9)-.3,T0(11)-.3,B,.45,.85,.2),(T0(11)-.3,T0(12)-.3,[B[0]],.8,0,.4),(T0(12)-.3,T0(15)-.3,A,.45,.7,.35),(T0(15)-.3,T0(16)-.2,B,.8,.3,.15),(T0(16)-.2,T0(17)-.3,[C[0]],.9,.2,.6),
(T0(17)-.3,T0(19)-.2,B,.5,1.0,.2),(T0(19)-.2,T0(21)-.3,C,.6,.45,.6),(T0(21)-.3,T0(22)-.3,C,.7,.95,.35),(T0(22)-.3,T0(24)-.3,A,.45,.6,.25),(T0(24)-.3,T0(25)-.3,C,.8,.3,.5),
(T0(25)-.3,T0(27)-.3,A,.65,.45,.25),(T0(27)-.3,T0(28)-.35,[B[3]],.9,0,.2),(T0(28)-.35,T0(29)+2,A,.5,.6,.3),(T0(29)+2,T0(31)-.3,C,1.1,1.0,.6),(T0(31)-.3,T0(33)-.2,B,.55,.7,.2),(T0(33)-.2,fst,C,.7,.4,.5),
(fst,T0(36)-.3,A,.8,0,.45),(T0(36)-.3,T0(38)-.3,B,.95,0,.35),(T0(38)-.3,T0(39)-.35,C,.6,.5,.5),(T0(39)-.35,DUR-.2,E,1.25,.35,.8)]
for a,b,ch,sg,mg,pg in sec:
    n=max(1,round((b-a)/3.0));d=(b-a)/n;be=d/8
    for i in range(n):
        c=ch[i%len(ch)] if b<DUR-1 else E[min(i,3) if n>=4 else [0,1,3][min(i,2)]];tt=a+i*d
        for m in c[1:]:add(wet,strings(m,d+1.6),tt-.3,.050*sg)
        add(wet,strings(c[0]+12,d+1.5,2),tt-.2,.06*sg);z=np.arange(int((d+.8)*SR))/SR;add(mus,np.sin(2*np.pi*f(c[0])*z)*env(len(z),.5,1),tt-.1,.10*sg)
        if tt>DUR-3.2:continue
        for k,j in enumerate((0,3,2,3,1,3,2,3)):
            m=c[j]+12;
            if mg>0:add(mus,mar(m,R.uniform(.65,1)),tt+k*be,.10*mg,.3*np.sin(k*1.7));add(wet,mar(m,.5),tt+k*be,.05*mg)
        for k,(j,o) in enumerate(((1,12),(3,12),(2,24))):
            if pg>0 and (k==0 or R.random()<.75):p=piano(c[j]+o,R.uniform(.6,1));add(mus,p,tt+(0,3,5)[k]*be,.085*pg,-.2);add(wet,p,tt+(0,3,5)[k]*be,.05*pg)
mus=filt(mus,7000)
# ---- effects
nz=lambda d:R.standard_normal((int(d*SR),2))
def whoosh(d,lo=200,hi=1800,pk=.6):x=nz(d);t=np.linspace(0,1,len(x));e=np.where(t<pk,(t/pk)**2.2,((1-t)/(1-pk))**1.5)[:,None];return filt(x,[lo,hi],'band')*e
def boom(d=3,q=40):t=np.arange(int(d*SR))/SR;return np.sin(2*np.pi*(q*t+26*(1-np.exp(-t*6))/6))*np.exp(-t*1.7)*np.minimum(1,t/.006)
def shell(g=1):
    n=int(4*SR);t=np.arange(n)/SR;x=filt(R.standard_normal((n,2)),900)*np.exp(-t*3.0)[:,None]*1.6+filt(R.standard_normal((n,2)),220)*np.exp(-t*1.1)[:,None]*2.2;x+=(boom(4,34)*1.1)[:,None];x+=filt(R.standard_normal((n,2)),[1500,6000],'band')*np.exp(-t*30)[:,None]*.7;return np.tanh(x*1.2)*g
def clack(g=1):t=np.arange(int(.16*SR))/SR;return g*(R.standard_normal(len(t))*np.exp(-t*120)*.5+np.sin(2*np.pi*190*t)*np.exp(-t*32)+.3*np.sin(2*np.pi*1240*t)*np.exp(-t*70))*np.minimum(1,t/.001)
def clink(g=1):t=np.arange(int(.5*SR))/SR;k=R.uniform(.94,1.08);return g*sum(np.sin(2*np.pi*q*k*t)*np.exp(-t*d)*v for q,d,v in((1850,26,1),(3120,34,.6),(5200,50,.3)))*np.minimum(1,t/.0008)
GO=lambda at,g=1,p=0,k=0:(add(wet,bell([74,77,81,86,89][k%5],1),at,.055*g,p),add(fx,bell([74,77,81,86,89][k%5],1),at,.045*g,p))
def CH(at,g=1,p=0):
    t=np.arange(int(1.3*SR))/SR;x=(np.sin(2*np.pi*f(50)*t)+.6*np.sin(2*np.pi*f(56)*t)+.3*np.sin(2*np.pi*f(63)*t))*np.exp(-t*3.2)*np.minimum(1,t/.004);add(wet,x,at,.085*g,p);add(fx,x,at,.06*g,p)
def wind(d):x=filt(nz(d),[180,900],'band');t=np.arange(len(x))/SR;return x*(env(len(x),1.2,1.0)*(.65+.35*np.sin(2*np.pi*.21*t+.7*np.sin(.5*t))))[:,None]
add(fx,wind(T0(4)+.4),0,.085);add(fx,wind(T0(38)-fst),fst,.085)
for t in(2.6,8.3,16.2,22.0,T0(36)+1.2):# distant guns
    x=filt(shell(1),140);add(wet,x,t,.16,R.uniform(-.6,.6))
def bird(d=.5):
    t=np.arange(int(d*SR))/SR;return sum(np.sin(2*np.pi*((3100+500*np.sin(2*np.pi*9*t))*t+k))*np.exp(-((t-.08-.13*k)/.03)**2) for k in range(3))
for t in(1.4,6.7,11.2,13.6,18.9,T0(36)+.4,T0(36)+2.6):add(wet,bird(),t,.018,R.uniform(-.8,.8))
add(wet,boom(4),T0(4)-.1,.3);GO(T0(4)+.1,1.2,-.4,0);CH(T0(4)+.25,.8,.4);add(wet,whoosh(1.8,300,2400),w(4,"It's called")-.7,.10)
c1,c2=w(5,'cooperate'),w(5,'cheat');add(fx,whoosh(1.0,120,700),T0(5)-.1,.12);GO(c1,1,-.4,1);CH(c2,1,.4)
def coins(at,n,p):
    for i in range(n):add(fx,clink(),at+.34+i*.1,.045,p)
for i,s,mv,ca,cb in((6,'cooperate','GG',3,3),(7,'cheat','CC',1,1),(8,'cheat someone','CG',5,0)):
    r=w(i,s);add(fx,whoosh(.6,120,800),r-.35,.12);(GO if mv[0]=='G' else CH)(r,.9,-.4);(GO if mv[1]=='G' else CH)(r+.03,.9,.4);coins(r+.35,ca,-.5);coins(r+.35,cb,.5)
for i in range(4):
    s=[3,5,0,1][i];coins(T0(9)-.05+i*.1,s,-.3+.2*i)
for t in(w(9,'three'),w(9,'zero')):add(fx,clack(),t,.10)
for t in(w(9,'five'),w(9,'one instead')):add(fx,clack(1.2),t,.14);add(wet,mar(62,1),t,.12)
add(wet,boom(3),w(10,'both cheat'),.22);CH(w(10,'both cheat'),1);GO(w(10,'They could have'),1,0,2)
add(wet,whoosh(2.4,200,2600),T0(12)+.5,.12)
D1=w(13,'Cheat today');D3=w(14,'both');D4=w(14,'one point');D5=w(14,'instead');dayT=[D1+.3,w(13,'tomorrow')+.5,D3+.2,D3+1.0,D3+1.7,D4+.6,D4+1.2]
for i,t in enumerate(dayT):
    CH(t,.8,-.3);(GO if i==0 else CH)(t+.03,.8,.3);coins(t+.1,5 if i==0 else 1,-.5)
    if i:add(fx,clack(.7),t-.05,.09)
for i in range(12):add(wet,bell([74,77,81,86,89,93][i%6],1),D5-1.2+i*.12,.028,.5)
l0=w(15,"you'll cheat");l1=w(15,'the day before');l2=w(15,'and trust can')
add(fx,whoosh(1.1,60,300),w(15,'both know')-.6,.35);add(fx,clack(1.4),w(15,'both know')+.25,.18);CH(l0+.2,1);CH(l1+.5,1)
for i in range(8):CH(l2+.1+i*.17,.55,.1*i-.4)
op=T0(16)+.25;add(fx,whoosh(1.4,60,400),op-.2,.3)
for i in range(16):add(wet,bell([74,77,81,86,89,93][i%6],1),op+.5+i*.05,.02,np.sin(i))
st,en=w(17,'computers')-.2,T0(19)-.2
for r in range(15):
    for k in range(3):t=st+(en-st)*.96*(r+k*.13)/15;add(fx,mar([62,65,69,72,74,77][R.integers(6)]+12,1),t,.035,R.uniform(-.7,.7));add(fx,clack(.5),t,.03,R.uniform(-.7,.7))
nm=w(19,'Tit for Tat');add(wet,whoosh(2.2,200,2000),w(19,'the simplest')-.8,.10);GO(nm,1.5,0,0);GO(nm+.12,1.2,0,2)
def moves(ts,A1,B1,g=.8):
    for t,a,b in zip(ts,A1,B1):
        if t>DUR:break
        (CH if a else GO)(t,g*.8,-.25);(CH if b else GO)(t+.05,g*.7,.25);add(fx,clack(.5),t-.02,.06)
s0=w(20,'cooperating')-.1;s1=w(20,'Then do')+.2;moves([s0]+[s1+x for x in(.35,.85,1.35,1.85,2.35,2.85,3.3)],[0,0,0,1,0,1,1,0],[0,0,1,0,1,1,0,0])
x=nz(3.0);add(wet,filt(x,[90,900],'band')*env(len(x),1.4,1.4)[:,None],T0(21)-.2,.10)
for i in range(40):add(fx,clack(.4),T0(21)+.1+i*.055,.035,-.9+i*.045)
wn=w(21,'And Tit for Tat');GO(wn,1.3,0,0);GO(wn+.1,1,0,3)
be=w(22,'never beats');add(wet,whoosh(2.2,100,900),be-1.8,.16)
for i in range(31):add(fx,mar(62+(i%5)*3,.6),be-.45+i*.026,.03,-.8+i*.05)
q3=T0(23)-.3
for i in range(31):add(fx,mar(50+(i%4)*3,.7),q3+.5+i*.024,.035,-.8+i*.05)
CH(w(23,'It came in')+.1,1.2);add(wet,boom(3),w(23,'It came in')+.1,.22);add(wet,whoosh(1.3,150,1200),T0(24)-.1,.12);GO(T0(24)+1.0,1.2,-.3,0)
gt=w(26,'The gold ones')-.2
for i in range(14):add(wet,bell([74,77,81,86,89][i%5],1),gt+i*.05,.022,np.sin(i*2))
xx=w(27,'the gold lights go')+.25;add(wet,whoosh(1.5,100,700,.25),xx-.2,.16)
for i in range(8):add(wet,bell([86,81,77,74,69,65,62,57][i],1),xx+i*.08,.03,np.sin(i*2))
add(wet,bell(74,1),T0(28)+.05,.05);sd=w(29,'still dies')-.1;CH(sd,1,-.5);sb=w(29,'their neighbors start')+.05;GO(sb+.05,1,.2,2)
s2=sb+1.15;t=s2
for i in range(2,18):
    for k in range(4):add(wet,bell([62,65,69,74,77,81,86,89][(i+k*2)%8],1),t+k*.05,.028+.0012*i,np.sin(i+k*2))
    t+=.52 if i+1<5 else .36
mi=w(31,'mistakes');go=w(32,'each side')+.1;pe=w(33,'and the feud');ts=[T0(31)+.1,T0(31)+.65,T0(31)+1.2,mi+.15];y=go
while y<pe-.4:ts.append(y);y+=.72
nf=len(ts)
for _ in range(8):ts.append(y);y+=.62
A1=[];B1=[]
for i in range(len(ts)):
    if i<3 or i>=nf:a,b=0,0
    elif i==3:a,b=1,0
    else:a,b=B1[-1],A1[-1]
    A1.append(a);B1.append(b)
add(wet,boom(2.5),mi+.15,.22);moves(ts,A1,B1)
h=w(34,'German shells')+.15
for q,g,p in((0,1,.3),(.55,.8,-.4),(1.0,.75,.5),(1.7,1,0)):x=shell();add(fx,x,h+q,.16*g,p*0);add(wet,x,h+q,.08*g)
for q in(0,.55,1.0,1.7):# incoming whistle
    tt=np.arange(int(.55*SR))/SR;add(fx,np.sin(2*np.pi*np.cumsum(1700-1500*tt)/SR)*(tt/.55)**2*np.minimum(1,(.55-tt)/.02),h+q-.55,.02)
ra=w(37,'raid after')
for q in(-.2,.5,1.15,1.9):x=filt(shell(),1200);add(fx,x,ra+q,.10);add(wet,x,ra+q,.07)
F,H1,H2,H3=[w(38,s) for s in('If you','start nice','hit back','then forgive')]
moves([F+.9,H1+.1,H2-.15,H2+.75,H3+.45,H3+1.0],[1,0,0,1,0,0],[1,0,1,0,0,0],1)
for i in range(26):add(wet,bell([74,77,81,86,89,93][i%6],1),T0(39)-.9+i*.09,.016,np.sin(i))
nt=w(39,'They just');add(wet,whoosh(3.6,150,1800,.75),nt-1.2,.10);add(wet,boom(4),nt+1.7,.22)
ir=nz(3.2)*np.exp(-np.arange(int(3.2*SR))/SR*2.1)[:,None];ir=filt(ir,5000);ir/=np.sqrt((ir**2).sum(0))
rv=np.stack([fftconvolve(wet[:,i],ir[:,i])[:N] for i in(0,1)],1)
v,vs=sf.read('out/vo.wav');v=resample_poly(v,2,1);v=np.pad(v,(0,max(0,N-len(v))))[:N];v=filt(v,75,'high');e=np.sqrt(filt(v**2,6,'low',1).clip(0));v=v*np.minimum(1,(.12/np.maximum(e,1e-4))**.35);v*=.13/np.sqrt(np.mean(v[abs(v)>.01]**2))
act=np.clip(np.sqrt(filt(v**2,3,'low',1).clip(0))/.05,0,1)
bed=(mus+wet*.55+rv*.75)*(1-.5*act)[:,None]*.95+fx*(1-.4*act)[:,None]
bed*=np.interp(np.arange(N)/SR,[0,.6,DUR-1.6,DUR-.05],[0,1,1,0])[:,None]
rm=lambda x:20*np.log10(np.sqrt(np.mean(x**2))+1e-9)
g=1.0;ra_=rm(bed);bed*=10**((-27.5-ra_)/20)
vv=np.stack([v,v],1);vv=vv+np.stack([fftconvolve(v,ir[:,i])[:N] for i in(0,1)],1)*.03
Y=vv+bed;Y=np.tanh(Y*1.05)/1.02;sf.write('out/mix.wav',Y*.95,SR)
print('bed before gain',ra_,'voice minus bed, dB, worst lines:',sorted((round(rm(vv[int(T0(i)*SR):int(T1(i)*SR)])-rm(bed[int(T0(i)*SR):int(T1(i)*SR)]),1),i) for i in range(len(L)))[:8],'peak',abs(Y).max())
