import numpy as np,soundfile as sf,json
from scipy.signal import butter,sosfilt,fftconvolve,resample_poly
sr=48000;J=json.load(open('timing.json'));D=J['dur'];Q={c['id']:c for c in J['cues']};S=lambda i:Q[i]['s'];E=lambda i:Q[i]['e'];w=lambda i,k:S(i)+(E(i)-S(i))*k
N=int(D*sr);t=np.arange(N)/sr;R=np.random.default_rng(4)
f=lambda m:440*2**((m-69)/12)
def lp(x,c,o=2,k='low'):return sosfilt(butter(o,np.array(c)/(sr/2),k,output='sos'),x,axis=0)
def env(p):return np.interp(t,[a[0] for a in p],[a[1] for a in p])
mus,wet,sfx,sw=[np.zeros((N,2)) for _ in range(4)]
def put(B,x,at,g=1,pan=0):
    i=int(at*sr)
    if i>=N or i<0:return
    x=x[:N-i];B[i:i+len(x),0]+=x*g*np.cos((pan+1)*np.pi/4)*1.41;B[i:i+len(x),1]+=x*g*np.sin((pan+1)*np.pi/4)*1.41
beat=60/92;bar=4*beat
# two voices that answer each other left and right: E minor, lifting to G major for the quantum part
A=[[52,59,62,66,67],[48,55,59,64,67],[43,55,59,62,69],[50,57,62,66,69]]
Tn=[[52,59,60,64,67],[53,57,60,64,69],[52,59,60,64,67],[47,54,59,62,66]]
Q_=[[43,55,59,62,66],[50,57,61,66,69],[52,59,62,66,71],[48,55,59,64,66]]
def ch(at):
    if S('c4')<=at<S('d1'):P=Tn
    elif S('d1')<=at<S('g1') or at>=S('h2'):P=Q_
    else:P=A
    return P[int(at/bar+1e-6)//2%4]
for b in range(0,int(D/bar)+1,2):
    at=b*bar;L=int((2*bar+1.8)*sr);tt=np.arange(L)/sr;e=np.minimum(1,tt/1.6)*np.clip((2*bar+1.8-tt)/1.8,0,1);c=ch(at)
    for ci,n in enumerate(c):
        for d,p in((-.05,-.75),(.05,.75),(0,0)):
            ph=2*np.pi*f(n+d)*tt+R.random()*6;put(wet,sum(np.sin(k*ph)/k**1.8 for k in range(1,6))*e*(1+.15*np.sin(2*np.pi*.21*tt+ci)),at,.016,p)
    put(mus,(np.sin(2*np.pi*f(c[0]-12)*tt)+.3*np.sin(2*np.pi*f(c[0])*tt))*e,at,.07)
arp=env([(0,.15),(S('a3'),.5),(S('a5'),.7),(S('a6'),.2),(S('b1'),.7),(S('b5'),1),(S('b6'),.3),(S('c1'),.8),(S('c4'),.5),(S('c8'),.9),(S('c9'),1.1),(S('c11')-.1,1),(S('c11'),0),(S('d1'),.25),(S('d5'),.7),(S('e1'),.8),(S('e4'),1),(S('f1'),1.1),(S('f4')+2,1.2),(S('g1'),.35),(S('g3')-.1,.4),(S('g3'),.15),(S('g4'),.6),(S('h1'),.8),(S('h2'),1.1),(S('h3'),.7),(E('h3'),1.1),(S('i1'),.5),(S('i5')-.5,.6),(S('i5'),.05),(D,0)])
pat=[0,2,4,1,3,2,4,3]
for i in range(int(D/(beat/2))):
    at=i*beat/2;g=arp[min(N-1,int(at*sr))]
    if g<.03:continue
    c=ch(at);n=c[pat[i%8]]+12;tt=np.arange(int(1.2*sr))/sr
    x=(np.sin(2*np.pi*f(n)*tt+1.3*np.exp(-tt*8)*np.sin(2*np.pi*3*f(n)*tt)))*np.exp(-tt*3.9)*np.minimum(1,tt/.003);sd=-.7 if i%2 else .7
    put(mus,x,at,.028*g*(1.25 if i%8==0 else 1),sd);put(wet,x,at,.026*g,-sd)
pul=env([(0,0),(S('b1'),0),(S('b1')+1,.55),(S('b5'),.9),(S('b6'),0),(S('c1'),0),(S('c1')+.2,.6),(S('c4'),0),(S('c9'),0),(S('c9')+.3,.8),(S('c11')-.05,1),(S('c11'),0),(S('d5'),0),(S('d5')+1,.5),(S('e4'),.7),(S('f1'),1),(S('g1')-.2,1.1),(S('g1'),0),(S('g4'),0),(S('g4')+.5,.6),(S('h1'),.6),(S('h2'),1),(S('h3'),0),(w('h3',.27),0),(w('h3',.3),.9),(E('h3'),1.1),(E('h3')+.4,0),(D,0)])
for i in range(int(D/beat)):
    at=i*beat;g=pul[int(at*sr)]
    if g<.03:continue
    tt=np.arange(int(.32*sr))/sr;put(mus,np.sin(2*np.pi*(45*tt+2.1*(1-np.exp(-tt*28))))*np.exp(-tt*12),at,.15*g)
    n=int(.05*sr);put(mus,lp(R.standard_normal(n),7500,2,'high')*np.exp(-np.arange(n)/sr*80),at+beat/2,.018*g,.3)
mus=lp(mus,9500)
def whoosh(at,L=1.0,g=.1,up=True,pan=0):
    n=int(L*sr);u=np.arange(n)/n;x=R.standard_normal(n);a=lp(x,[220,850],2,'band');b=lp(x,[1100,4000],2,'band');m=u if up else 1-u
    y=(a*(1-m)*1.5+b*m)*np.sin(np.pi*u**(1.6 if up else .6))**2;put(sfx,y,at-L*.6,g,pan);put(sw,y,at-L*.6,g*.6,-pan)
def boom(at,g=.35,f0=42):
    tt=np.arange(int(2.6*sr))/sr;put(sfx,np.sin(2*np.pi*(f0*tt+3*(1-np.exp(-tt*12))))*np.exp(-tt*1.9),at,g);put(sw,lp(R.standard_normal(len(tt)),500)*np.exp(-tt*7),at,g*.7)
def bell(at,n,g=.05,p=0,dk=2.4):
    tt=np.arange(int(2.2*sr))/sr;x=(np.sin(2*np.pi*f(n)*tt)+.4*np.sin(2*np.pi*f(n)*2.756*tt)*np.exp(-tt*5))*np.exp(-tt*dk)*np.minimum(1,tt/.002);put(sfx,x,at,g,p);put(sw,x,at,g,-p)
def tick(at,g=.05,fr=2100,p=0):
    tt=np.arange(int(.05*sr))/sr;put(sfx,np.sin(2*np.pi*fr*tt)*np.exp(-tt*110),at,g,p)
def lamp(at,r,p):tick(at,.09,900 if r else 1500,p);bell(at,71 if r else 76,.028,p,5)
def ans(at,p=0):whoosh(at,.35,.05,True,p);tick(at+.05,.05,1200,p)
def good(at):bell(at,83,.04,-.2);bell(at+.09,88,.04,.2)
def bad(at):bell(at,64,.05,-.2,4);bell(at+.1,58,.055,.2,4)
def zing(at,d,p0,p1,g=.05):
    n=int(d*sr);u=np.arange(n)/n;x=(np.sin(2*np.pi*np.cumsum(500+900*u)/sr)+.5*lp(R.standard_normal(n),[1500,5000],2,'band')*2)*np.sin(np.pi*u)**.7;i=int(at*sr);p=p0+(p1-p0)*u
    m=min(n,N-i);sfx[i:i+m,0]+=(x*g*np.cos((p+1)*np.pi/4))[:m];sfx[i:i+m,1]+=(x*g*np.sin((p+1)*np.pi/4))[:m];put(sw,x,at,g*.5)
boom(.3,.3);bell(.5,76,.035,-.4);bell(.7,83,.03,.4);bell(S('a2')+.7,79,.03,-.4);whoosh(w('a2',.47),.7,.09);bell(w('a2',.5)+.3,83,.03,.4)
whoosh(S('a3')-.05,1,.09);z=w('a3',.42);zing(z,1.255,.8,-.8);tick(z+1.255,.09,1300,-.8);zing(z+2.1,1.255,-.8,.8);tick(z+3.355,.09,1300,.8)
for i in range(24):tick(w('a4',.14)+i*(w('a4',.66)-w('a4',.14))/24,.025,900+i*40)
boom(w('a4',.72),.35,40);whoosh(S('a5')+.5,1.1,.12);boom(S('a5')+.5,.4,50)
for i,n in enumerate((67,71,74,78,83)):bell(S('a5')+.5+i*.05,n,.03,-.6+i*.3)
whoosh(S('a6')+.5,1.8,.12);boom(S('a6')+.6,.5,38);bell(S('a6')+.7,76,.05,-.6);bell(S('a6')+.7,83,.05,.6);bell(S('a6')+2.1,88,.03)
whoosh(S('b1')-.1,1,.09)
for i in range(4):
    a=w('b1',.5)+i*.9;lamp(a,[0,1,0,1][i],-.6);lamp(a,[1,1,0,0][i],.6)
for a,x,y,d,ok in((S('b2')-.15,1,0,1.15,None),(S('b3')+.1,0,1,.9,1),(S('b4')+.15,1,1,1.6,1)):
    lamp(a,x,-.6);lamp(a,y,.6);ans(a+d+.1,-.6);ans(a+d+.22,.6)
    if ok:good(a+d+.95)
whoosh(w('b5',.33),.8,.09)
for z in(w('b5',.4),w('b5',.7)):
    lamp(z,1,-.7);lamp(z,0,.7);zing(z,1.255,-.8,.8,.03);zing(z,1.255,.8,-.8,.03);good(z+1.0);tick(z+1.255,.09,1100)
z=S('b6')+.1;lamp(z,1,-.6);lamp(z,0,.6);ans(z+1.4,-.6);ans(z+1.5,.6)
for i in range(5):
    a=S('c1')+.3+i*.62;lamp(a,[0,1,0,1,0][i],-.6);lamp(a,[0,0,1,1,0][i],.6)
ans(w('c1',.55)+.1,-.6);ans(w('c1',.55)+.15,.6)
for i in range(4):whoosh(S('c2')+.35+i*.22,.4,.05,True,-.6+i*.4)
for i in range(3):good(w('c2',.55)+i*.28+.1)
bad(w('c2',.8)+.1);boom(S('c3')+.1,.25,44)
for i in range(4):bell(w('c5',.42+i*.15),[71,67,72,68][i],.03,-.5 if i<2 else .5)
for z in(w('c6',.35),w('c6',.72),w('c6',.86),w('c7',.72)):ans(z);bell(z+.3,83,.03)
bad(w('c8',.45));boom(w('c8',.45),.22,46)
for k in(.12,.36,.6,.84):z=w('c9',k);whoosh(z+.1,.4,.07);bad(z+.25)
for i in range(16):tick(S('c10')+.25+i*.07,.045,900+i*45,-.7+i*.09)
for i in range(16):tick(w('c10',.28)+.1+i*.05,.03,1700,.5)
z=w('c10',.62)
while z<E('c10')+.2:tick(z,.05,700,R.random()-.5);z+=1/7
boom(S('c11')+.4,.55,36);whoosh(S('c11')+.3,1.1,.12)
bell(S('d1')+.2,79,.05,-.5);bell(S('d1')+.2,79,.05,.5);z=w('d1',.45);zing(z,1.6,0,-.9,.03);zing(z,1.6,0,.9,.03);whoosh(S('d2')-.1,.8,.08)
for i in range(3):whoosh(w('d2',.12)+i*.75+.3,.5,.035)
def meas(t0,rate,t1,g=.022):
    z=t0
    while z+.18/rate<t1:
        a=z+.18/rate;bell(a,86,g,-.6,7);bell(a,86,g,.6,7);z+=1/rate
meas(w('d2',.6),.95,S('d3')-.1,.03);meas(S('d3')-.1,3.2,S('d4')-.05,.014);meas(w('d4',.14),2.3,S('d5')-.1);meas(S('d5')+.1,3,S('e1')-.1,.012);meas(S('e2'),2,S('e4')-.1,.012)
whoosh(w('d5',.25),1.2,.06);whoosh(w('d6',.3),1.6,.07);good(w('d5',.5));bad(w('d6',.6))
for z,p in((w('e1',.18),-.5),(w('e1',.42),-.5),(w('e1',.8),.5),(w('e1',.93),.5)):whoosh(z+.1,.5,.06,True,p);tick(z+.2,.07,1500,p)
for i in range(3):bell(w('e2',.12)+i+.3,79+i*2,.045)
whoosh(w('e3',.3),1.1,.08);bell(w('e3',.45),74,.05);bell(w('e3',.5),86,.04)
for i in range(4):good(S('e4')+.7+i*.12)
whoosh(S('f1')-.05,.8,.09)
for i in range(110):
    u=i/110;a=S('f1')+.9+u*(S('f2')+.6-S('f1'));tick(a,.012,1200,R.random()*1.6-.8)
boom(S('f2')+1.5,.25,42)
n=int(2.9*sr);u=np.arange(n)/n;put(sw,np.sin(2*np.pi*np.cumsum(200*2**(2*u))/sr)*np.sin(np.pi*u)*.5,S('f3')+.1,.05);boom(S('f3')+1.6,.35,48)
for i,n_ in enumerate((67,71,74,78,83,86)):bell(S('f3')+1.6+i*.07,n_,.03,-.6+i*.24)
bell(S('f4')+1,83,.035)
whoosh(S('g1')-.1,.9,.08);tick(w('g1',.45),.06,1100,-.3);tick(w('g1',.45),.06,1100,.3);bad(w('g2',.25));boom(w('g2',.65),.3,42)
whoosh(S('g3')+.2,1.5,.1);boom(S('g3')+.4,.42,40);bell(S('g3')+.4,79,.04,-.4);bell(S('g3')+.5,83,.04,.4)
z=S('g4')-.1
while z<S('g5')-.3:tick(z+.1,.05,1300,.5);z+=1/3.1
whoosh(w('g5',.4),1.4,.08)
for i in range(15):bell(w('g5',.5)+.1+i*.05,83+[0,3,5,8][i%4],.014,-.8+i*.11,5)
whoosh(S('h1')-.05,1.4,.1,);boom(w('h1',.2),.25,44);bell(w('h1',.42),76,.03,-.6);bell(w('h1',.42),79,.03,.6)
z=w('h1',.74);zing(z,2.82,-.8,.8,.028);zing(z,2.82,.8,-.8,.028);good(z+2.76)
for i in range(80):
    q=i/80;tick(S('h2')+.25+q*(w('h2',.62)-S('h2')),.022,1500+400*(i%3),-.7+q*1.4)
boom(w('h2',.9),.45,40);bell(w('h2',.9),79,.05,-.3);bell(w('h2',.9),86,.05,.3)
bad(w('h3',.12));whoosh(w('h3',.27),1,.1);boom(w('h3',.55),.35,42);good(w('h3',.58))
a,b=w('h3',.72),E('h3')+.4
for i in range(55):tick(a+(b-a)*i/55,.03,1000+i*14,-.7+(i%18)/12)
whoosh(S('i1')-.05,.9,.08)
import math
for i in range(7):
    z=S('i1')+i*1.55
    if z<S('i3')-.6:tick(z,.05,1000,-.6);tick(z,.05,1000,.6);ans(z+.45,-.6);ans(z+.55,.6)
zing(S('i3')+.3,2.6,0,-.9,.03);zing(S('i3')+.3,2.6,0,.9,.03)
boom(S('i5')+.4,.35,40);whoosh(S('i6')+.4,1.6,.13);boom(S('i6')+.5,.55,37)
for n in(43,55,62,66,71,74,78,83):
    tt=np.arange(int(4.8*sr))/sr;put(sw,sum(np.sin(2*np.pi*f(n)*k*tt)/k**2 for k in(1,2,3))*np.minimum(1,tt/.05)*np.exp(-tt*.7),S('i6')+.5,.032,R.random()*1.4-.7)
tail=env([(0,0),(1.2,1),(S('i6')+.2,1),(S('i6')+1,0),(D,0)])[:,None];wet*=tail;mus*=tail
ir=R.standard_normal((int(3*sr),2))*np.exp(-np.arange(int(3*sr))/sr*2.3)[:,None];ir=lp(ir,4500);ir/=np.sqrt((ir**2).sum(0))
rv=lambda x:np.stack([fftconvolve(x[:,i],ir[:,i])[:N] for i in(0,1)],1)
M=mus+wet*.8+rv(wet)*.75;X=sfx+rv(sw)*.9
v,_=sf.read('voice.wav');v=resample_poly(v,2,1);v=np.pad(v,(0,max(0,N-len(v))))[:N];v=lp(v,75,2,'high')
e=np.sqrt(lp(v**2,6,1).clip(0));v=v*np.minimum(1,(.12/np.maximum(e,1e-4))**.35);v/=np.sqrt(np.mean(v[abs(v)>.01]**2));v*=.13
act=np.clip(np.sqrt(lp(v**2,3,1).clip(0))/.05,0,1);duck=1-.5*act;vv=np.stack([v,v],1)
M*=.05/np.sqrt(np.mean(M**2))
Y=vv+rv(vv)*.035+M*duck[:,None]+X*(1-.35*act)[:,None]*.75
Y=np.tanh(Y*1.1)/1.05;Y[-int(.8*sr):]*=np.linspace(1,0,int(.8*sr))[:,None]
sf.write('mix.wav',Y*.95,sr);r=lambda x:20*np.log10(np.sqrt(np.mean(x**2))+1e-9);print('v',r(vv),'m',r(M*duck[:,None]),'x',r(X),'pk',abs(Y).max())
for k in('a1','a4','b5','c8','c10','d5','e2','f3','g4','h1','h3','i3','i6'):
    a,b=int(S(k)*sr),int(E(k)*sr);print(k,round(r(vv[a:b])-r((M*duck[:,None]+X*(1-.35*act)[:,None]*.75)[a:b]),1),end='  ')
