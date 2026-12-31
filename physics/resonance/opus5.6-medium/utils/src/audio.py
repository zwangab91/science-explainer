import numpy as np,soundfile as sf,json
from scipy.signal import butter,sosfilt,sosfiltfilt,fftconvolve,resample_poly
SR=48000;C_=json.load(open('cues.json'));T=C_['dur'];N=int(T*SR);r=np.random.default_rng(8)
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


C={(c['id'],c['i']):(c['t0'],c['t1']) for c in C_['cues']}
def q(id,i=0,e=0): return C[(id,i)][e]
def bells(a,b,st,ns,g=.016,dec=1.): 
    for i,z in enumerate(np.arange(a,b,st)): bell(z,ns[i%len(ns)],g,np.sin(i*1.7)*.6,dec)
def wind(t,d,g,f=(300,1800),a=1.,rl=1.):
    n=r.standard_normal((int(d*SR),2));add(fx,t,flt(n,f,'band',1)*env(d,a,rl)[:,None],g,rv=.3)
def shards(t,g=.5):
    n=r.standard_normal((int(.12*SR),2))*np.exp(-tt(.12)*60)[:,None];add(fx,t,flt(n,2500,'high'),g*.9,rv=.4)
    for i in range(150):
        d=r.uniform(.10,.55);x=tt(d);f=r.uniform(2300,11500);z=t+abs(r.normal(0,.045)) if i<60 else t+r.uniform(.05,2.6)**1.0;v=sum(a*np.sin(2*np.pi*f*m*x+r.uniform(0,6))*np.exp(-x*r.uniform(9,30)) for a,m in((1,1),(.5,1.53),(.3,2.17)) if f*m<20000);add(fx,z,v*np.clip(x/.0008,0,1),g*r.uniform(.03,.14)*np.exp(-(z-t)*.9),r.uniform(-.8,.8),.35)
def swish(t,g=.05,up=1):wind(t-.1,1.0,g,(250,1500),.4,.6)
def tone(t0,t1,a0,a1,f=622.25,pan=-.2):
    x=tt(t1-t0);u=x/x[-1];v=np.sin(2*np.pi*f*x)+.12*np.sin(4*np.pi*f*x);add(fx,t0,v*(a0+(a1-a0)*u**1.6)*np.clip(x/.25,0,1)*np.clip((t1-t0-x)/.02,0,1),1.,pan,.25)
A2=q('a2',0,1);SH=A2+.12;E3=q('e3',3)+2.2
# opening
sub(0,13,27,.07,3);pad(0,8,[51,58,63],.035,700,3.);pad(6,6.5,[48,55,63,67],.035,900)
tone(q('a1',2)+.1,SH,.012,.085);shards(SH);boom(SH,.3,80,32)
pad(SH+2.2,6.,[51,58,63,67,70],.06,1900,1.6);sub(SH+2.6,6,27,.12);bells(q('a3',0,1)+.3,q('b1')-.5,.45,[75,79,82,87],.02,1.6)
# meadow: birds, soft major pads, one pluck per push
import film as Fm
def birds(a,b):
    z=a
    while z<b:
        n=r.integers(2,6);f0=r.uniform(2600,4600);p=r.uniform(-.9,.9)
        for i in range(n):
            d=r.uniform(.05,.12);x=tt(d);f=f0*(1+r.uniform(-.1,.18)*np.sin(np.pi*x/d*r.uniform(.5,1.5)));add(fx,z+i*r.uniform(.09,.15),np.sin(2*np.pi*np.cumsum(f)/SR)*np.sin(np.pi*x/d)**2,.007,p,.8)
        z+=r.uniform(.8,2.8)
birds(20.2,q('d1')-1);birds(q('g1'),T-2);wind(20,q('d1')-20.5,.012,(200,1200),1.5,1);wind(q('g1')-.3,T-q('g1'),.012,(200,1200),1.,1)
def pushes(S,t0,a,b,speed=1.):
    c=0;sc_=[63,67,70,75,79,82]
    for i in range(1,len(S)):
        t=t0+i/24
        if S[i,1]>0 and S[i-1,1]==0 and a<=t<b:
            good=S[i:i+int(19/speed),3].mean()>0
            if good:bell(t,sc_[c%6],.05,-.3,1.5,fx);c+=1
            else:pluck(t,hz(44),.10,.9,-.3)
            wind(t,.8,.03,(300,1600),.3,.4)
pushes(Fm.S1,20.1,20,q('b3',1)-.2);pushes(Fm.S2,q('b3',1)-.2,0,q('b5')-.1);pushes(Fm.S3,q('b5')-.05,0,q('c1')-.4,2.);pushes(Fm.S4,q('c1')-.35,0,q('c2')-.2);pushes(Fm.S5,q('c2')-.15,0,q('d1')-.6);pushes(Fm.S6,q('g1')-.35,0,T-3)
a=q('b1');pad(a-.3,9,[51,58,63,67],.036,1200,1.5);pad(a+8.5,9.5,[56,60,63,68],.036,1200);pad(a+17.5,8,[58,62,65,70],.038,1300);sub(a,26,39,.045)
z=q('b3',1)-.2;pad(z,6,[51,58,63,67,70],.05,1800,.6);pad(z+5.5,8,[48,55,60,63],.036,1100)
z=q('b5');pad(z,8.6,[50,56,59,65],.032,800);z=q('c1');pad(z-.2,8,[56,60,63,67],.036,1100);pad(q('c2')-.2,9.5,[53,60,63,68],.036,1200);pad(q('c3')-.2,8,[58,62,65,68,72],.042,1500);sub(q('c1'),24,41,.05)
# pendulums: a soft clockwork; the answering ball rings its own note
a=q('d1');pad(a-.4,10,[48,55,60,63],.034,900);pad(a+9,8,[51,58,63,67],.045,1500);pad(q('d4')-.2,6,[53,60,65,68],.045,1600);pad(q('d5')-.2,8,[55,58,62,67],.042,1500);sub(a,29,36,.05)
from pend_f import FR
for t0,t1,f,n in((90,q('d4'),FR[0],70),(q('d4'),q('e1')-.8,FR[1],79)):
    z=t0;i=0
    while z<t1:
        u=np.clip((z-t0)/9,0,1);bell(z,n,.008+.035*u,0,.9,fx);bell(z,96,.004,.5,.2,fx);z+=1/(f*3);i+=1
# rim
a=q('e1');pad(a-.3,11,[51,55,58,63],.03,900);sub(a,30,39,.045);t0=q('e1',1)+.9;x=tt(6.);add(fx,t0,sum(A*np.sin(2*np.pi*622.25*m*x)*np.exp(-x*d) for A,m,d in((1,1,.62),(.35,2.32,1.4),(.2,4.25,3.)))*np.clip(x/.001,0,1),.07,0,.6)
pad(q('e2')-.2,8,[48,55,60,63],.032,1000);pad(q('e3')-.2,9.5,[44,51,56,60,63],.036,1200);tone(q('e2')+.1,E3,.006,.06,pan=0);riser(q('e3',2),E3-q('e3',2),39,51,.04);shards(E3,.45);boom(E3,.25,80,32)
a=q('e4');pad(a,7,[53,56,60,63],.03,900);x=tt(1.6);add(fx,a+2.2,np.sin(2*np.pi*616*x)*env(1.6,.2,.6),.02,0,.4)
# London
a=q('f1')
def murmur(a,d,g):
    n=np.zeros((int(d*SR),2))
    for k in range(9):
        w=r.standard_normal((int(d*SR),2));m_=.5+.5*np.sin(2*np.pi*r.uniform(.4,2.2)*tt(d)+r.uniform(0,6));n+=flt(w,(250*1.25**k,330*1.25**k),'band',1)*m_[:,None]
    add(fx,a,n*env(d,.8,.8)[:,None],g,rv=.2)
def steps(a,b,g,rate):
    z=a
    while z<b:
        x=tt(.06);add(fx,z,flt(r.standard_normal(len(x)),[180,1400],'band')*np.exp(-x*70),g*r.uniform(.4,1),r.uniform(-.8,.8),.15);z+=r.exponential(1/rate)
def creak(a,b,g=.05):
    z=a
    while z<b:
        x=tt(1.);f=95+35*np.sin(np.pi*x);v=np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*np.sin(np.pi*x)**3;add(fx,z,flt(v,[300,1500],'band'),g*.5,r.uniform(-.4,.4),.5);z+=1.
murmur(a-.4,18.5,.06);steps(a-.4,q('f3')-.2,.10,26);creak(a+4,q('f3')-.5,.05)
pad(a-.3,9,[48,55,60,63],.04,1000);pad(a+8.5,10.5,[50,56,59,65],.038,1000);sub(a,18,36,.07)
a=q('f3');pad(a-.2,9,[51,58,63],.03,900);pad(a+8.5,9.5,[53,60,63,68],.036,1200);sub(a,17,39,.05)
z=q('f3')-.1;tc=q('f3',4)-.1
while tc-z>0.01:
    z+=0
    break
for i in range(int((tc-q('f3',1))//1)+1):steps(tc-i-.0,tc-i+.01,.16,200)
for i in range(int(q('f4')-tc)):steps(tc+i,tc+i+.01,.16,200)
a=q('f4');pad(a-.1,8,[50,56,59,65],.034,900);riser(q('f4',1)+3,6.5,38,50,.05);pad(q('f4',2)-.3,5.5,[48,54,60,63],.05,1500);sub(a,12,36,.08)
a=q('f5');murmur(a-.3,5.2,.04);steps(a-.3,q('f5',1)-.4,.08,26);pad(a-.2,6,[51,58,63,66],.034,1000);b=q('f5',1)-.25;d=q('f6')-b;wind(b,d,.16,(120,900),.8,1.);wind(b,d,.05,(900,3000),.8,1.);pad(b,d,[44,50,56,59],.05,800,1.,1.2);sub(b,d,32,.11);creak(b+.5,q('f6')-1,.07)
a=q('f6');pad(a-.2,7.5,[56,60,63,68],.042,1400);pad(q('f6',2)-.3,5,[58,62,65,70],.045,1700);murmur(q('f6',2)-.2,4.4,.05);steps(q('f6',2)-.2,q('g1')-.6,.09,30);sub(a,11,44,.05)
# close
a=q('g1');pad(a-.3,6.5,[56,60,63,67],.042,1400);pad(a+5.6,T-a-5.4,[51,58,63,67,70,75],.055,2000,1.6,3.);sub(a,T-a,39,.06,2,3);sub(a+5.6,T-a-5.6,27,.09,1.5,2.5)
# ---- reverb, voice, mix ----
L=int(3.*SR);ir=r.standard_normal((L,2))*np.exp(-np.arange(L)/SR*2.2)[:,None];ir=flt(flt(ir,5200),180,'high');ir[:int(.012*SR)]=0;ir/=np.sqrt((ir**2).sum(0))
wet=np.stack([fftconvolve(send[:,c],ir[:,c])[:N] for c in(0,1)],1)
v,s0=sf.read('audio/vo.wav');v=resample_poly(v,2,1);v=np.pad(v,(0,max(0,N-len(v))))[:N];v=flt(v,75,'high')
e=np.sqrt(sosfiltfilt(butter(2,12/(SR/2),output='sos'),v**2).clip(1e-9));v=v*np.where(e>.07,(e/.07)**(-.4),1);v/=np.abs(v).max();v=v+.18*flt(v,[2500,6500],'band')
a=np.clip(sosfiltfilt(butter(1,2.0/(SR/2),output='sos'),(e>.012).astype(float)),0,1)
bed=((mus*1.15+wet*.62)*(1-.42*a)[:,None]+fx*(1-.45*a)[:,None])*.95
tm=np.arange(N)/SR
mix=bed+v[:,None]
mix*=np.clip((T-.05-tm)/1.6,0,1)[:,None]*np.clip(tm/.3,0,1)[:,None];mix=np.tanh(mix*1.02)/1.02
rms=lambda q:20*np.log10(np.sqrt((q[q!=0]**2).mean()));print('voice',rms(v[a>.9]),'bed under',rms(bed[a>.9]),'bed alone',rms(bed[a<.1]))
sf.write('audio/mix.wav',mix.astype(np.float32),SR,subtype='FLOAT')
