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
def tt(d): return np.arange(int(round(d*SR)))/SR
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
    n=r.standard_normal(int(round(d*SR)));x=np.linspace(0,1,len(n));out=np.zeros(len(n));B=48;L=len(n)//B;w=np.hanning(2*L)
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
    n=r.standard_normal((int(round(d*SR)),2));add(fx,t,flt(n,f,'band',1)*env(d,a,rl)[:,None],g,rv=.3)
def clink(t,g=.05,pan=0.,k=1.):
    d=.5;x=tt(d);b=r.uniform(.94,1.07)*k;v=sum(a*np.sin(2*np.pi*f*b*x+r.uniform(0,6))*np.exp(-x*dd) for f,a,dd in((3150,.6,16),(5230,1,13),(7420,.7,19),(9980,.45,26),(12350,.25,34)));v+=np.sin(2*np.pi*210*x)*np.exp(-x*60)*1.2;add(fx,t,v*np.clip(x/.0006,0,1),g,pan,.35)
def land(t,g=.05,pan=0.):
    clink(t,g,pan)
    s=0.
    for k in range(1,7): s=k*np.pi/22;clink(t+s,g*np.exp(-s*7)*.7,pan,1.02)

import film as F
def noise(t,d,f,g,e): n=r.standard_normal((int(round(d*SR)),2));n=flt(n,f,'band',1);add(fx,t,n*e[:len(n),None],g,rv=.25)
def tick(t,f=900,g=.05,pan=0.,dec=60): x=tt(.12);add(fx,t,(np.sin(2*np.pi*f*x)+.4*np.sin(2*np.pi*f*2.01*x))*np.exp(-x*dec)*np.clip(x/.001,0,1),g,pan,.3)
# burning glass: warm air, then a sizzle
pad(0,7.6,[50,57,62,66],.045,1300,1.5);sub(0,8,38,.06,2);wind(0,7.4,.03,(200,1400),1.5,.8);x=tt(3.2);z=q('a1',2)-.1;noise(z,3.2,(2500,9000),.05,np.clip(x/.8,0,1)*np.clip((3.2-x)/.6,0,1)*(.5+.5*(flt(r.random(len(x)),30)*1.)))
for i in range(60): tick(z+.4+r.random()*2.2,r.uniform(1800,5000),.012,r.uniform(-.4,.4),200)
# chamber, title
a=q('a2');boom(a-.05,.25,70,30);pad(a-.2,11,[45,52,57,60,64],.045,900,1.5);sub(a,q('b1')-a,33,.09,2);x=tt(q('b1')-a);add(fx,a,(np.sin(2*np.pi*110*x)+.4*np.sin(2*np.pi*220.6*x))*env(len(x)/SR,1.5,1.),.014,rv=.3);z=q('a3',0,1);boom(z+.1,.42,90,33);pad(z-.4,6,[41,53,57,60,64,69,72],.06,2200,1.2,2);bells(z+.2,q('b1')-.4,.38,[76,81,84,88,84,81],.02,1.3)
# gas: rattle that quietens
a=q('b1');pad(a-.3,12,[50,57,60,65],.042,1200);pad(q('b2')-.2,6,[46,53,58,62],.042,1000);sub(a,17,38,.06)
for z in np.sort(r.uniform(a+.3,q('c1')-.4,420)):
    k=F.gfac(z)
    if r.random()<.12+.88*k**.5: tick(z,r.choice([523,587,698,784,880,1047])*(.5+.5*k**.15),.010*(.3+.7*k**.4),r.uniform(-.8,.8),50)
# bowling: rumble plus the real hits
a=q('c1');B=F.S.bowl_sim();x=tt(q('c2')-a);tm=x+a-q('c1',2)+1.05;v=np.interp(tm,np.arange(len(B['v']))/96,B['v'],left=200)/200;n=flt(flt(r.standard_normal(len(x)),160),40,'high');add(fx,a,n*np.clip(v,0,1)*env(len(x)/SR,.4,.3)*(1+.3*np.sin(2*np.pi*np.cumsum(v)*3/SR)),.75,rv=.2)
hn=np.where(np.diff(B['n'])>0)[0]/96-1.05+q('c1',2)
for z in hn:
    if z<q('c2')-.15: tick(z,r.uniform(1050,1350),.075,.1,75);tick(z,r.uniform(2300,2700),.03,.1,110)
pad(a+4,6.5,[43,50,55,58],.032,900)
# photons one by one, then a torrent
a=q('c2');pad(a-.2,12,[50,57,62,65],.036,1100);pad(q('c3',1),9,[48,55,60,64],.038,1200);sub(a,21,38,.05)
for i,z in enumerate(F.H1): tick(z,740,.11,.05,18);bell(z+.42,[86,81,88,84,89,86,91,88][i],.028,0,.8,fx)
A,Bz=F.C4a,F.C4b;pad(A-.3,Bz-A+.6,[41,53,57,60],.045,1700,1.,.3);tq=np.arange(A,Bz,.004);nq=np.array([F.nhit(z) for z in tq]);rt=np.gradient(nq,tq);x=tt(Bz-A);R_=np.interp(x+A,tq,rt/rt.max());vv=np.interp(x+A,tq,1-nq/33944);ph=np.cumsum(R_*70+18)/SR;pl=np.exp(-(ph%1)*5);add(fx,A,flt(r.standard_normal(len(x)),[900,4200],'band')*pl*R_,.10,rv=.2);f=60+380*vv;add(fx,A,(np.sin(2*np.pi*np.cumsum(f)/SR)+.3*np.sin(4*np.pi*np.cumsum(f)/SR))*env(Bz-A,.4,.04),.07,rv=.3);boom(Bz,.4,80,32)
# the problem, the headwind
a=q('d1');pad(a-.3,9,[43,55,58,62],.04,1000);pad(q('d2')-.2,6.5,[45,52,57,60,64],.042,1300);sub(a,14,31,.055)
x=tt(q('d2')-q('d1',1)+.1);f=110*(1+.5*np.array([float(ss_) for ss_ in np.clip(x/2.4,0,1)]));add(fx,q('d1',1),np.sin(2*np.pi*np.cumsum(f)/SR)*env(len(x)/SR,.6,.4),.05,rv=.3);wind(q('d2'),q('d3')-q('d2'),.11,(500,2600),.8,.6)
# boats: sea, and a slosh for every crest met
a,b=q('d3')-.1,q('d4')-.1;pad(a,12,[50,57,62,66,69],.042,1500,1.);sub(a,11.5,38,.05);x=tt(b-a);n=r.standard_normal((len(x),2));add(fx,a,flt(n,[150,1100],'band',1)*(.6+.4*np.sin(2*np.pi*.17*x))[:,None]*env(b-a,.5,.5)[:,None],.13)
mid=F.bt(q('d3',2)+1.9);tz=np.arange(a,b,.01)
for d,off,note in((1,-2.,69),(-1,2.6,62)):
    p=np.floor(F.SE.crest_phase(d*F.SE.VB*(F.bt(tz)-mid)+off,F.bt(tz)));
    for z in tz[1:][np.diff(p)>0]: pn=np.clip(d*(F.bt(z)-mid)*.15,-.7,.7);whoosh(z-.25,.9,900,300,.16,.35,pn,pn);bell(z,note,.035,pn,.7,fx)
# light: the pitch the atom hears follows its motion
a,b=q('d4')-.1,q('e1')-.1;pad(a,12,[46,53,57,62],.034,900);turn=q('d4',3)-.35;x=tt(b-a);y=x+a;sm=lambda p,q_,z:(lambda u:u*u*(3-2*u))(np.clip((z-p)/(q_-p),0,1));vs=sm(q('d4',1)-.2,q('d4',1)+.6,y)*(1-sm(turn-.5,turn,y))-sm(turn,turn+.6,y);f=220*(1+.335*vs*np.where(vs>0,1,.75));p=2*np.pi*np.cumsum(f)/SR;am=.6+.4*np.cos(2*np.pi*np.cumsum(2.5*(1+.43*vs))/SR);add(fx,a,(np.sin(p)+.35*np.sin(2*p)+.12*np.sin(3*p))*am*env(b-a,.8,.5),.05,rv=.5);sub(a,b-a,34,.05)
# tuning
a=q('e1');pad(a-.3,9,[43,50,55,58,62],.036,1000);pad(q('e2')-.2,9,[45,52,57,60],.038,1200);pad(q('e2',4)-.3,9,[41,53,57,60,64],.042,1400);pad(q('e3')-.2,8.5,[46,53,58,62,65],.044,1600);sub(a,q('f1')-a,29,.055)
for E,Q,n_ in((F.EA,F.QA,F.NA_),(F.EB,F.QB,F.NB_)):
    for i in range(1,n_+1): d=E[i,3];z=Q[0]+i/n_*(Q[1]-Q[0]);tick(z,620 if d*(1 if E[0,1]>0 else -1)<0 else 330,.06,-.6*d,38)
# molasses
a=q('f1');T0=a;boom(a,.35,80,32);pad(a-.3,9,[50,57,60,65,69],.05,2000,1.2);pad(q('f2')-.4,10,[46,53,58,62,65],.05,1300,1.5,2.5);sub(a,q('g1')-a,38,.08,1.5)
sp=np.linalg.norm(F.MV,axis=2).mean(1)
for z in np.sort(r.uniform(a,q('g1')-.5,520)):
    j=min(int(F.ftime(z)*1e-6/F.DT),len(sp)-1);k=min(sp[j]/6,1);tick(z,r.choice([587,698,784,880,1047,1175])*(.45+.6*k),.012*(.4+k),r.uniform(-.9,.9),25+50*k)
x=tt(9.);f=400*np.exp(-x*.45)+55;add(fx,a+.3,np.sin(2*np.pi*np.cumsum(f)/SR)*env(9,.6,2),.045,rv=.4);bell(q('f2',2)+.7,81,.05,0,2)
# heat leaves with the light
a=q('g1');pad(a-.3,8,[48,55,60,64],.04,1200);pad(a+7,7.5,[43,55,59,62,67],.044,1500);sub(a,13.5,36,.055)
for i in range(6):
    z=q('g1',1)-.75+2.55*i
    if z<q('g2')-.4: tick(z,440,.09,.3,14);bell(z+.38,81,.045,-.2 if i%2 else .3,1.,fx)
a=q('g2');pad(a-.2,9,[45,52,57,61],.036,900);sub(a,8.5,33,.05);x=tt(q('h1')-a);noise(a,len(x)/SR,(1500,5000),.02,env(len(x)/SR,1,.5))
# limit
a=q('h1');pad(a-.3,9,[50,57,60,65],.04,1000);pad(q('h1',3)-.3,8.5,[46,53,57,62,65],.044,1300);sub(a,16,38,.06);x=tt(4.2);f=600*np.exp(-x*.75)+48;add(fx,q('h1')+.4,np.sin(2*np.pi*np.cumsum(f)/SR)*env(4.2,.3,1.),.05,rv=.4);bell(q('h1',3),74,.05,0,2);bell(q('h1',4)+.3,77,.04,0,2)
# drop
a=q('h2');pad(a-.3,7,[43,50,55,58],.036,800);pad(q('h2',2)-.6,6.5,[41,48,53,56],.036,700,1.5);sub(a,12,31,.06);boom(F.RL,.35,70,28);whoosh(F.MU-.1,1.2,300,1200,.10,.6);z=F.RL2;pad(q('h3',2)-.4,5.5,[45,52,57,61,64],.048,1900,.8)
xx=F.D0[:,1]*1e-3;vy=F.DU[:,1]*.1203;tc=(vy+np.sqrt(np.maximum(vy**2+2*9.81*(xx+.012),0)))/9.81/.026+z
for zz in np.sort(tc)[::14]:
    if zz<q('h4')-.2: bell(zz,r.choice([81,84,86,88,93]),.010,r.uniform(-.6,.6),.5,fx)
a=q('h4');boom(a+.8,.4,85,30);pad(a-.2,7,[43,55,59,62,66],.05,1800,.8);sub(a,5,31,.08)
# hills
a=q('h5');pad(a-.3,8,[45,57,60,64],.042,1200);pad(a+7,8.5,[41,53,57,60,64],.044,1400);sub(a,14,33,.055);T_=F.SIS[:,0];ks=np.where(F.SIS[:,5]>0)[0];te=T_[ks[4]]+.14
x=tt(F.HB-F.HA);tsim=.42+x/(F.HB-F.HA)*(te-.42);u=np.interp(tsim,T_,F.SIS[:,4])/60;f=220*2**(.5*u);f=flt(f-f[0],40)+f[0];add(fx,F.HA,np.sin(2*np.pi*np.cumsum(f)/SR)*env(len(x)/SR,.3,.4),.04,rv=.4)
for k in ks:
    if .42<T_[k]<te: bell(F.HA+(T_[k]-.42)/(te-.42)*(F.HB-F.HA),86,.05,0,1.,fx)
a=q('h6');pad(a-.3,7.5,[46,53,58,62,65,70],.052,1900,1.);sub(a,7,34,.07);bells(a+.4,a+5.5,.5,[74,77,82,86,82,77],.016,1.2)
# fountain
a=q('i1');pad(a-.3,8,[50,57,62,66],.044,1400);pad(a+7,8,[47,54,59,62,66],.044,1500);pad(a+14,6,[43,55,59,62,66],.05,1800);sub(a,18,38,.06);whoosh(F.FA-.1,2.4,300,1500,.12,.3);v0=np.sqrt(2*9.81)
for s_ in(1,-1): bell(F.FA+F.SL*(v0-s_*np.sqrt(v0**2-2*9.81*.30))/9.81,93,.07,0,1.6)
z=q('i1',2)
for i in range(4): tick(z+i*1.0,1600,.05,0,90)
# close
a=q('j1');pad(a-.3,7,[45,52,57,61,64],.044,1500);pad(q('j1',3)-.3,5,[47,54,59,62,66],.048,1800);pad(q('j2',1)-.4,T-q('j2',1)+.2,[38,50,57,62,66,69,74],.06,2200,1.8,3.5);sub(a,T-a,38,.07,2,3);sub(q('j2',1),T-q('j2',1),26,.10,2,3);boom(q('j2',2,1)+.6,.3,80,32);bells(q('j2')+.2,T-3.4,.5,[74,78,81,86,90,86],.018,1.5)
for z in np.arange(q('j1',1)-.2,q('j1',3)-.2,.09): tick(z+r.uniform(0,.03),620,.03,.5,38)
# ---- reverb, voice, mix ----
L=int(3.*SR);ir=r.standard_normal((L,2))*np.exp(-np.arange(L)/SR*2.2)[:,None];ir=flt(flt(ir,5200),180,'high');ir[:int(.012*SR)]=0;ir/=np.sqrt((ir**2).sum(0))
wet=np.stack([fftconvolve(send[:,c],ir[:,c])[:N] for c in(0,1)],1)
v,s0=sf.read('audio/vo.wav');v=resample_poly(v,2,1);v=np.pad(v,(0,max(0,N-len(v))))[:N];v=flt(v,75,'high')
e=np.sqrt(sosfiltfilt(butter(2,12/(SR/2),output='sos'),v**2).clip(1e-9));v=v*np.where(e>.07,(e/.07)**(-.4),1);v/=np.abs(v).max();v=v+.18*flt(v,[2500,6500],'band')
a=np.clip(sosfiltfilt(butter(1,2.0/(SR/2),output='sos'),(e>.012).astype(float)),0,1)
bed=((mus*1.15+wet*.62)*(1-.42*a)[:,None]+fx*(1-.45*a)[:,None])*.62
tm=np.arange(N)/SR
mix=bed+v[:,None]
mix*=np.clip((T-.05-tm)/1.6,0,1)[:,None]*np.clip(tm/.3,0,1)[:,None];mix=np.tanh(mix*1.02)/1.02
rms=lambda q:20*np.log10(np.sqrt((q[q!=0]**2).mean()));print('voice',rms(v[a>.9]),'bed under',rms(bed[a>.9]),'bed alone',rms(bed[a<.1]))
sf.write('audio/mix.wav',mix.astype(np.float32),SR,subtype='FLOAT')
