import numpy as np,soundfile as sf,json
from scipy.signal import butter,sosfilt,sosfiltfilt,fftconvolve,resample_poly
SR=48000;T=json.load(open('cues.json'))['dur']+.03;N=int(T*SR);r=np.random.default_rng(8)
TONES=[];mus=np.zeros((N,2),np.float32);fx=np.zeros((N,2),np.float32);send=np.zeros((N,2),np.float32)
def flt(x,f,k='low',o=2): return sosfilt(butter(o,np.asarray(f)/(SR/2),k,output='sos'),x,axis=0)
def add(b,t,x,g=1.,pan=0.,rv=0.):
    i=int(t*SR); x=np.asarray(x,np.float32)
    if x.ndim==1: x=np.stack([x*np.cos((pan+1)*np.pi/4),x*np.sin((pan+1)*np.pi/4)],1)*1.2
    n=min(len(x),N-i)
    if n<=0:return
    b[i:i+n]+=x[:n]*g
    if rv: send[i:i+n]+=x[:n]*g*rv
def tt(d): return np.arange(int(d*SR))/SR
def env(d,a,rl):
    t=tt(d); return np.clip(t/a,0,1)**.7*np.clip((d-t)/rl,0,1)**1.3
def hz(m): return 440*2**((m-69)/12)
def pad(t,d,notes,g=.05,bright=900,a=2.2,rl=2.6):
    x=tt(d);L=np.zeros(len(x));R=np.zeros(len(x))
    for n in notes:
        for k in range(4):
            f=hz(n)*(1+r.uniform(-.0035,.0035));p=r.uniform(0,6.28);v=0
            for h in range(1,9): v=v+np.sin(2*np.pi*f*h*x+p*h)/h**1.35*(1 if h*f<9000 else 0)
            w=r.uniform(.15,.85); L+=v*w;R+=v*(1-w)
    s=np.stack([L,R],1)/len(notes)**.6; lo=flt(s,bright*.45);hi=flt(s,bright*1.6)
    m=(.5+.5*np.sin(2*np.pi*x/d*1.-1.4))[:,None]; add(mus,t,(lo*(1-m)+hi*m)*env(d,a,rl)[:,None],g,rv=.5)
def bell(t,n,g=.06,pan=0,dec=1.6,b=mus,ratio=3.,idx=1.4):
    x=tt(dec*3);f=hz(n);v=np.sin(2*np.pi*f*x+idx*np.exp(-x*6)*np.sin(2*np.pi*f*ratio*x))*np.exp(-x/dec*1.6)*np.clip(x/.004,0,1); add(b,t,v,g,pan,.7)
def pluck(t,f,g=.2,dec=2.2,pan=0,b=fx):
    x=tt(dec);v=sum(np.sin(2*np.pi*f*h*x)*np.exp(-x*(1.6+h*.9))/h for h in range(1,8)); add(b,t,v*np.clip(x/.003,0,1)*np.clip((dec-x)/.2,0,1),g,pan,.5)
def sub(t,d,n,g=.12,a=1.5,rl=2): x=tt(d);f=hz(n);add(mus,t,(np.sin(2*np.pi*f*x)+.25*np.sin(4*np.pi*f*x))*env(d,a,rl),g)
def boom(t,g=.6,f0=95,f1=32,d=3.):
    x=tt(d);f=f1+(f0-f1)*np.exp(-x*9);v=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-x*1.9)*np.clip(x/.002,0,1);add(fx,t,np.tanh(v*1.6),g,rv=.25)
    n=r.standard_normal((int(.5*SR),2))*np.exp(-tt(.5)*18)[:,None];add(fx,t,flt(n,2600),g*.28,rv=.6)
def whoosh(t,d,f0,f1,g=.2,peak=.7,pan0=0,pan1=0):
    n=r.standard_normal(int(d*SR));x=np.linspace(0,1,len(n));out=np.zeros(len(n));B=48;L=len(n)//B;w=np.hanning(2*L)
    for k in range(B-1):
        c=f0*(f1/f0)**((k+1)/B);s=n[k*L:(k+2)*L]*w[:len(n[k*L:(k+2)*L])];out[k*L:k*L+len(s)]+=flt(s,[c*.7,min(c*1.4,22000)],'band')
    e=np.where(x<peak,(x/peak)**2,((1-x)/(1-peak))**1.5);p=(pan0+(pan1-pan0)*x+1)*np.pi/4;v=out*e*2
    add(fx,t,np.stack([v*np.cos(p),v*np.sin(p)],1),g,rv=.3)
def riser(t,d,n0,n1,g=.08):
    x=tt(d);u=x/d;f=hz(n0+(n1-n0)*u**2);v=sum(np.sin(2*np.pi*np.cumsum(f*(1+.004*k))/SR*h)/h for k in(-1,0,1) for h in(1,2,3));add(fx,t,v*u**2*np.clip((d-x)/.05,0,1),g,rv=.4)

from cueq import q
Q=q
def boomt(t,g): boom(t,g,95,34,3)
def tick(t,g=.03,p=0,f=2400): add(fx,t,np.sin(2*np.pi*f*tt(.05))*np.exp(-tt(.05)*130),g,p,.4)
def hiss(t,d,f0,f1,g,a=1.,rl=1.):
    n=r.standard_normal((int(d*SR),2));add(fx,t,flt(n,[f0,f1],'band')*env(d,a,rl)[:,None],g,rv=.2)
def arp(a,b,st,notes,g,dec=1.): [bell(z,notes[i%len(notes)],g,np.sin(i*1.7)*.65,dec) for i,z in enumerate(np.arange(a,b,st))]
chord=lambda t,ns,g,dec=1.6,sp=.06: [bell(t+sp*i,n,g,np.sin(i*2.)*.5,dec,fx) for i,n in enumerate(ns)]

import film as FM
def knock(t,g=.5,f=190,p=0): # solid hit on a wooden floor
    x=tt(.5);v=sum(k*np.sin(2*np.pi*f*m*x)*np.exp(-x*dd) for k,m,dd in((1,1,26),(.6,1.52,34),(.45,2.31,46),(.3,3.9,70)));n=r.standard_normal(len(x))*np.exp(-x*220);add(fx,t,np.tanh(v*1.2)+flt(n,5200)*.7,g,p,.35);boom(t,g*.35,85,45,.9)
def clink(t,g=.06,p=0):
    for m in(1,2.76,5.4): x=tt(1.6);add(fx,t,np.sin(2*np.pi*1180*m*x)*np.exp(-x*(4+3*m))*np.clip(x/.001,0,1),g/m,p,.5)
def rustle(t,d,g=.1,p=0):
    n=r.standard_normal(int(d*SR));e=np.repeat(r.random(int(d*38)+2)**3,SR//38)[:len(n)];e=flt(np.pad(e,(0,len(n)-len(e))),60);add(fx,t,flt(n,[1500,9000],'band')*e*np.clip(np.linspace(0,1,len(n))*8,0,1)*np.clip((1-np.linspace(0,1,len(n)))*6,0,1),g,p,.2)
def wind(t0,t1,g=.05,f0=180,f1=900): hiss(t0,t1-t0,f0,f1,g,.6,.6)
# Moon opening
pad(.1,9.5,[45,52,57,64],.045,700,2.,3);sub(.1,11,33,.09);arp(2.2,8.4,1.55,[76,81,83,88],.014,2.2)
rl=FM.RA;pad(rl-1.2,3.2,[45,52,59],.03,600,1,1.);z=FM.TT0;boom(z,.55,95,32,3);pad(z-.05,5.2,[45,52,57,60,64,69],.065,1900,.4,2.4);sub(z,5,33,.12);chord(z+.35,[69,72,76,81],.035,2.4,.10);bell(z+1.15,88,.03,.3,2.4,fx)
# room
z=Q('b1',0);pad(z-.3,9,[48,55,60,64],.032,900);R0=FM.RB;tick(R0,.05,0,1800);knock(R0+.4954*3,.55,175,-.3);knock(R0+.4954*3+.30*3,.16,260,-.35);rustle(R0+1.2003*3-.03,.22,.05,.3)
z=Q('b2',0);pad(z-.2,8,[41,48,55,60],.042,900);z=Q('b2',1);chord(z+.1,[53,60,65],.035,2.2);boom(z,.18,80,40,1.6)
# paper
pad(Q('c1',0)-.2,10,[50,57,62,65],.034,1100);pluck(Q('c1',0),hz(62),.07,1.8,-.3);pluck(Q('c1',0)+.22,hz(69),.05,1.8,.3);rustle(FM.CR0,1.42,.42,-.3);P0=FM.RC;tick(P0,.05,0,1800);PT=float(np.load('cache/paper.npy')[-1,0]);TBL=float(FM.phys.drag_fall(**FM.phys.BALL,h=1.2)[-1,0])
rustle(P0+TBL*3,.12,.30,-.3);add(fx,P0+TBL*3,np.sin(2*np.pi*210*tt(.2))*np.exp(-tt(.2)*40),.16,-.3,.3);rustle(P0+TBL*3+.84,.10,.14,-.3);rustle(P0+.6,PT*3-.6,.05,.3);rustle(P0+PT*3,.25,.12,.3)
pad(Q('c2',0)-.2,9,[43,50,58,62],.036,1100);bell(Q('c2',3),74,.04,.1,2,fx)
# Galileo
z=Q('d1',0);pad(z-.3,9,[38,45,50,53,57],.045,800);pluck(z-.1,hz(50),.12,2.6);pluck(z+.35,hz(57),.09,2.4,.2);pluck(z+.7,hz(62),.08,2.4,-.2);hiss(z,7.5,900,3000,.006,1,1)
w0=Q('d1',2)-.2;wind(w0,FM.E1,.05);whoosh(w0-.5,1.1,250,1400,.10,.6);pad(w0,10.5,[41,48,53,56],.036,900);add(fx,FM.D2+.12,flt(r.standard_normal(int(.12*SR)),900)*np.exp(-tt(.12)*30),.25,0,.3);pad(Q('d2',2),9.5,[43,50,55,58],.036,1000)
bell(Q('d2',2)+.9,58,.06,-.5,1.8,fx);bell(Q('d3',1)+.2,65,.06,.5,1.8,fx);z=Q('d4',1);chord(z,[57,58,64],.04,1.2,.0);z=FM.D4;pad(z-.2,6.4,[41,48,57,60,64],.052,1600);chord(z+2.6,[69,72,76],.032)
# bricks
wind(FM.E1,Q('f1',0)-.3,.045);pad(FM.E1,7,[50,57,60,65],.034,900);k=Q('e1',1)+.5;riser(k,.9,45,57,.02);pad(FM.B0-.2,10,[48,55,60,64],.036,1100);n1=Q('e2',1)
for i in range(9): pluck(n1+.02+.1*i,hz([60,62,64,67,69,72,74,76,79][i]),.045,1.2,-.6+.13*i)
g=Q('e2',3)+.25;knock(g+.72,.22,130);pad(Q('e3',0)-.2,8.2,[45,52,57,60],.038,1200);boom(Q('e3',0)+.3,.22,90,40,2);bell(Q('e3',1)+.7,69,.045,0,2,fx);chord(Q('e3',2)+.5,[72,76,79],.035)
# air
z=Q('f1',0);pad(z-.3,8.5,[43,50,55,58],.036,900);F0=FM.FR;L_=Q('f3',0)-.3-F0;n=r.standard_normal(int(L_*SR));u=np.linspace(0,1,len(n));lo=flt(n,500);hi=flt(n,[500,2600],'band');add(fx,F0,(lo*(1-u)+hi*u)*u**1.2*np.clip((1-u)*12,0,1),.11,.45,.2);n=r.standard_normal(int(L_*SR));add(fx,F0,flt(n,[300,900],'band')*np.clip(u*5,0,1)*np.clip((1-u)*12,0,1),.05,-.5,.2)
bell(Q('f2',1)+2.,64,.04,-.5,2,fx);pad(Q('f2',0),10.5,[46,53,58,62],.034,1000);pad(Q('f3',0)-.3,5,[48,55,60],.03,900)
z=Q('f3',1);pad(z-.3,8.5,[50,57,62,66],.042,1400);whoosh(z,2.4,2200,300,.06,.5)
for j in range(4): bell(Q('f4',j)+.1,[62,66,69,74][j],.045,-.6+.4*j,1.8,fx)
T0=FM.RT;pad(T0-.4,6.6,[43,50,57,62],.045,1300,1,2);tick(T0,.05,0,1800)
for j,tf in enumerate((1.1555,.5722,.4930,.4842)): clink(T0+4*.4845+.004*j,.022,-.6+.4*j);bell(T0+4*tf,[74,78,81,86][j],.045,-.6+.4*j,2,fx)
# Moon again; the drop itself is nearly silent, as there is no air to carry a sound
z=Q('g1',1);pad(z-.6,7,[45,52,57,64],.05,1000,1.4,2.5);sub(z-.4,8,33,.10);pad(Q('g2',0)-.4,8.0,[45,52,59,60],.036,800,1.5,1.2)
z=FM.RM+1.2029;boom(z,.0,95,32,3);pad(z-.02,7.2,[45,52,57,60,64,69],.062,1700,.25,2.6);sub(z,6.5,33,.12,.2,2);chord(z,[69,76,81,84],.04,2.6,.02)
z=FM.RL;pad(z,6.8,[41,48,53,57,60],.045,1300,1,2);hit=z+(1.2029*108-66)/24;chord(hit,[65,72],.05,2.4,.0);pad(Q('g4',1)-.2,6.5,[43,50,55,59],.038,1100)
z=Q('h1',0);pad(z-.3,5.6,[50,57,60,65],.034,900);pluck(z-.1,hz(74),.05,1.4,.2);pluck(z+.2,hz(77),.045,1.4,-.2);pad(Q('h1',1)-.2,6,[46,53,57,62],.034,1000)
for i in range(8): tick(Q('h1',1)+1.7+.06*i,.018,-.4+.1*i,1500+60*i)
# end
z=Q('i1',0);pad(z-.3,5.2,[41,48,53,57],.04,900);knock(Q('i1',1)+.2,.12,300);whoosh(Q('i1',1),1.1,900,3000,.05,.5);wind(Q('i1',2)-.3,Q('i2',0)+1.5,.045);pad(Q('i1',2)-.3,5.4,[48,55,60,64],.04,1100);z=Q('i1',3);pad(z-.3,6.4,[43,50,55,59,62],.052,1500);arp(z,z+4.8,.55,[74,79,83,86],.014,1.8)
z=Q('i2',0);pad(z-.4,9,[45,52,57,60,64],.05,1300,2,2.5);sub(z,8.5,33,.09);arp(z+1,z+7.5,.8,[76,81,83,88,91],.016,2.2)
z=Q('i3',0);pad(z-.4,T-.05-z+.3,[41,48,53,57,60,64],.062,1500,1,3.6);sub(z,T-z-.1,29,.11,1,3.4);chord(Q('i3',1,1)+.2,[69,72,76,81,84],.035,2.8,.16)
# ---- reverb, voice, mix ----
L=int(3.*SR);ir=r.standard_normal((L,2))*np.exp(-np.arange(L)/SR*2.2)[:,None];ir=flt(flt(ir,5200),180,'high');ir[:int(.012*SR)]=0;ir/=np.sqrt((ir**2).sum(0))
wet=np.stack([fftconvolve(send[:,c],ir[:,c])[:N] for c in(0,1)],1)
v,s0=sf.read('audio/vo.wav');v=resample_poly(v,2,1);v=np.pad(v,(0,max(0,N-len(v))))[:N];v=flt(v,75,'high')
e=np.sqrt(sosfiltfilt(butter(2,12/(SR/2),output='sos'),v**2).clip(1e-9));v=v*np.where(e>.07,(e/.07)**(-.4),1);v/=np.abs(v).max();v=v+.18*flt(v,[2500,6500],'band')
a=np.clip(sosfiltfilt(butter(1,2.0/(SR/2),output='sos'),(e>.012).astype(float)),0,1)
bed=((mus*1.15+wet*.62)*(1-.42*a)[:,None]+fx*(1-.45*a)[:,None])*.80
tm=np.arange(N)/SR
for p,q_ in [(FM.RM-.05,FM.RM+.42)]: bed*=(1-np.clip((tm-p+1.2)/1.2,0,1)*np.clip((q_+.8-tm)/.8,0,1))[:,None]
mix=bed+v[:,None]
for tc,x in TONES: i=int(round(tc*SR))-len(x)//2;mix[i:i+len(x)]+=x[:,None]
mix*=np.clip((T-.05-tm)/1.6,0,1)[:,None]*np.clip(tm/.3,0,1)[:,None];mix=np.tanh(mix*1.02)/1.02
rms=lambda q:20*np.log10(np.sqrt((q[q!=0]**2).mean()));print('voice',rms(v[a>.9]),'bed under',rms(bed[a>.9]),'bed alone',rms(bed[a<.1]))
sf.write('audio/mix.wav',mix.astype(np.float32),SR,subtype='FLOAT')
