import os,numpy as np,soundfile as sf,json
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
Q=q;TAU=2*np.pi
from dsp import sung
G=json.load(open('data/num.json'))['gain'];ode=sf.read('data/ode48.wav')[0];caf=sf.read('data/cafe48.wav')[0]*G
def seg(x,t0,d,fi=.3,fo=.5):
    y=x[int(t0*SR):int((t0+d)*SR)].copy();e=np.clip(np.arange(len(y))/SR/fi,0,1)*np.clip((len(y)/SR-np.arange(len(y))/SR)/fo,0,1);return y*(e if y.ndim==1 else e[:,None])
def bells(a,b,st,ns,g=.016,dec=1.):
    for i,z in enumerate(np.arange(a,b,st)): bell(z,ns[i%len(ns)],g,np.sin(i*1.7)*.6,dec)
def tone(t,d,fs,g=.16): # pure sine waves, the ones in the picture
    x=tt(d);v=sum(a*np.sin(TAU*f*x) for f,a in fs);add(fx,t,v*np.clip(x/.03,0,1)*np.clip((d-x)/.15,0,1),g)
def tick(t,g=.03,f=2400,pan=0): x=tt(.05);add(fx,t,np.sin(TAU*f*x)*np.exp(-x*170),g,pan,.3)
A,Cs,E=(440,1.),(440*2**(4/12),.6),(440*2**(7/12),.8)
# the cafe: exactly the mix the matcher hears (song time = film time + 6.3 s)
add(fx,0,seg(ode,6.3,23.6,1.2,1.2),.44);add(fx,0,seg(caf,0,23.6,1.2,1.2),.44)
z=Q('a1',2);bell(z,86,.05);bell(z+.12,93,.04);z=Q('a1',3)+1.3;bell(z,81,.06);bell(z+.1,86,.06);bell(z+.2,90,.05)
whoosh(Q('a2')-.3,1.2,400,2400,.06);whoosh(Q('a2',3)-.2,1.5,300,1800,.05);sub(Q('a2')-.2,12,26,.06)
a=Q('a3',0,1)+.45;riser(a-2.2,2.2,50,62,.03);boom(a,.5,90,34);pad(a-.1,4.6,[38,50,57,62,66,69],.07,2300,.7,1.6);bells(a+.2,a+3,.16,[62,69,74,78,81,86,90,93],.018)
# one, two, three notes
for k,(i,c) in enumerate(((('b1',0),(A,)),(('b2',1),(A,Cs)),(('b3',0),(A,Cs,E)))):
    z=Q(*i,1)+.12;tone(z,[1.75,1.75,2.3][k],c,.15)
a=Q('b4');pad(a-.2,7,[45,52,57,61],.04,1000);pad(Q('b4',3)-.2,6.5,[42,49,54,57,61],.04,1100)
for i in range(3):bell(Q('b4',4)+.25+.35*i,[69,73,76][i],.05,-.4+.4*i)
# Fourier
a=Q('c1');sub(a,9,33,.07);pad(a-.3,6.2,[45,52,57,60],.045,900);pad(Q('c1',1)-.3,4.2,[41,53,57,60,64],.05,1500);whoosh(Q('c1',1)+.2,1.8,300,2000,.06)
for i in range(4):bell(Q('c1',1)+.6+.3*i,[69,76,81,88][i],.03,-.3+.2*i)
a=Q('c2');pad(a-.2,7.6,[45,52,57,61,64],.045,1300);pad(Q('c2',3)-.2,5.6,[42,54,57,61,64],.045,1500);pad(Q('c2',5)-.3,4.4,[38,50,57,61,66],.05,1700)
for k,z in enumerate((Q('c2',3)+1.4,Q('c2',4)+.7,*(Q('c2',5)+.3+.45*i for i in range(5)))):bell(z,[73,76,81,85,88,90,93][k],.045,np.sin(k)*.5)
bells(Q('c2',1),Q('c3'),.595,[69,76],.012,.6)
a=Q('c3');pad(a-.2,9,[45,52,57,61,64,69],.062,2100,1.2);sub(a,8.4,33,.09);bells(a+.3,a+7.4,.2,[81,85,88,93,90,88,85,83],.013,.6);boom(a+7.2,.3,90,40)
a=Q('c4');pad(a-.3,4,[42,49,54,57],.045,900);pad(Q('c4',1)-.3,4,[38,50,54,57,62,66],.052,1700)
# winding
a=Q('d1');pad(a-.2,7,[45,52,57,61],.042,1200);pad(Q('d1',2)-.2,6,[43,50,55,59,62],.042,1300);whoosh(Q('d1',2),3.4,250,1700,.06,.8)
a=Q('d2',1);pad(a-.3,6.4,[45,52,57,59],.036,900);tone(Q('d3')+2.9,2.6,(A,),.055);pad(Q('d3',1)-.3,2.8,[45,52,57,61,64],.06,2000,.5);bell(Q('d3',1),81,.05);boom(Q('d3')+3.,.25,100,45,1.5)
a=Q('d4');sub(a,12.6,33,.06);pad(a-.2,7.6,[45,52,57],.036,800,2)
for z,c,n in((Q('d4',5)+.05,A,69),(Q('d5')+.15,Cs,73),(Q('d5',1)+.25,E,76)):tone(z,1.5,((c[0],1.),),.075);bell(z,n+12,.07);boom(z,.22,110,50,1.2);pad(z,3,[n-24,n-12],.04,1500,.2,1.5)
a=Q('d6');pad(a-.3,5.4,[42,54,57,61,64],.045,1400);riser(a+2.4,2.4,57,69,.03);a=Q('d6',1);boom(a,.4,92,34);pad(a-.2,5,[45,52,57,61,64,69],.066,2300,.7)
for i in range(3):tone(a+1.2+.25*i,2.2-.25*i,((440*2**([0,4,7][i]/12),1.),),.04)
# landscape: the song itself, then song and cafe
a=Q('e1');pad(a-.2,3,[45,52,57],.035,900);S0=Q('e1',1)+.1;add(fx,S0,seg(ode,14.3,9.2,.05,1.),.42);pad(S0+8.8,3.,[38,50,57],.03,900,1)
a=Q('e2')+.2;add(fx,a,seg(ode,14.3,8.3,.6,1.2),.32);y=seg(caf,8.,8.3,2.4,1.4);add(fx,a,y,.32)
a=Q('e3');pad(a-.1,7,[38,50,57,62,66],.055,1900,1.);bells(a+.1,Q('f1'),.11,[86,90,93,98,95,102,88,93,100],.010,.5)
a=Q('f1');pad(a,5.4,[43,50,55,59,62],.042,1300);bell(a+.9,81,.05);bell(a+1.6,85,.05);bell(Q('f1',1)+.1,76,.04);bell(Q('f1',1)+1.,81,.04);bell(Q('f1',1)+1.7,69,.04);bell(Q('f1',2),88,.06)
a=Q('f1',3);pad(a-.3,9,[40,52,55,59,62],.044,1200);sub(a,12,28,.07)
for z in np.arange(a+1,Q('f2',0,1)-.2,.055):tick(z,.022*r.uniform(.4,1.2),r.choice([1700,2100,2500,3100]),r.uniform(-.8,.8))
a=Q('f2',1);L_=a+3.35;pad(a-.2,3.6,[45,52,57,59],.045,1100,1,.3);riser(a+.6,L_-a-.6,45,69,.05)
for z in L_-(L_-a)*np.linspace(1,0.03,34)**1.6:tick(z,.016,1500)
boom(L_,.6,100,33);pad(L_-.02,4.4,[38,50,57,62,66,69],.075,2500,.05,1.8);bells(L_,L_+1.4,.07,[74,78,81,86,90,93,98],.03);add(fx,L_+.05,seg(ode,24.0,2.3,.02,.8),.22)
a=Q('f3');pad(a-.1,6.,[43,50,55,59],.038,1000);z=sung();z=resample_poly(z,3,1);vb=60/104;add(fx,Q('f3',3)+.1,seg(z,.05,4.6,.05,.8),.13,0,.4);sub(a,9.5,31,.05)
# photo
a=Q('g1');pad(a-.2,6,[45,52,57,61],.042,1200);pad(Q('g1',2)-.2,6,[42,54,57,61,64],.045,1500);pad(Q('g1',4)-.3,4.6,[38,50,57,61,66],.046,1600)
for i,z in enumerate((Q('g1',1)+.9,Q('g1',2)+.15,Q('g1',2)+1.1,Q('g1',3)+.2,Q('g1',3)+1.3,Q('g1',3)+2.3)):bell(z,[69,73,76,78,81,85][i],.05,0,1.)
# ear
a=Q('h1');sub(a,16,33,.06);pad(a-.2,8.4,[45,52,57,61],.042,1100,1.5);whoosh(Q('h1',1)+1.5,4,3000,300,.03,.5);x=tt(1.7);f=12000*(.5)**(x/1.7);add(fx,Q('h1',2)-.2,np.sin(TAU*np.cumsum(f)/SR)*np.clip(x/.2,0,1)*np.clip((1.7-x)/.4,0,1),.012);x=tt(1.7);f=250*(90/250)**(x/1.7);add(fx,Q('h1',3)-.1,np.sin(TAU*np.cumsum(f)/SR)*np.clip(x/.2,0,1)*np.clip((1.7-x)/.4,0,1),.09)
pad(Q('h1',2)-.2,4,[45,52,57],.03,900);z=Q('h1',4)+.4;tone(z,4.,(A,Cs,E),.055);pad(z,4.4,[45,57,61,64],.04,1500,.5)
# back in the cafe
a=Q('i1')-.2;D_=T-a;add(fx,a,seg(ode,2.2,D_,1.2,2.2),.26);add(fx,a,seg(caf,1.,D_,1.,2.5),.085);z=Q('i1',3)+2.1
for i,n in enumerate((81,86,90)):bell(z+.1*i,n,.06)
z=Q('i1',3,1)+.6;pad(z-.4,T-z+.3,[38,50,57,62,66,69],.055,1700,1.,2.5);sub(z-.3,T-z,26,.09,.8,2.5);bells(z,z+2.2,.2,[74,78,81,86,90,93],.014)
# ---- reverb, voice, mix ----
L=int(3.*SR);ir=r.standard_normal((L,2))*np.exp(-np.arange(L)/SR*2.2)[:,None];ir=flt(flt(ir,5200),180,'high');ir[:int(.012*SR)]=0;ir/=np.sqrt((ir**2).sum(0))
wet=np.stack([fftconvolve(send[:,c],ir[:,c])[:N] for c in(0,1)],1)
v,s0=sf.read('audio/vo.wav');v=resample_poly(v,2,1);v=np.pad(v,(0,max(0,N-len(v))))[:N];v=flt(v,75,'high')
e=np.sqrt(sosfiltfilt(butter(2,12/(SR/2),output='sos'),v**2).clip(1e-9));v=v*np.where(e>.07,(e/.07)**(-.4),1);v/=np.abs(v).max();v=v+.18*flt(v,[2500,6500],'band')
a=np.clip(sosfiltfilt(butter(1,2.0/(SR/2),output='sos'),(e>.012).astype(float)),0,1)
bed=((mus*1.15+wet*.62)*(1-.42*a)[:,None]+fx*(1-.45*a)[:,None])*.62
tm=np.arange(N)/SR
mix=bed*float(os.environ.get('BED','1'))+v[:,None]
mix*=np.clip((T-.05-tm)/1.6,0,1)[:,None]*np.clip(tm/.3,0,1)[:,None];mix=np.tanh(mix*1.02)/1.02
rms=lambda q:20*np.log10(np.sqrt((q[q!=0]**2).mean()));print('voice',rms(v[a>.9]),'bed under',rms(bed[a>.9]),'bed alone',rms(bed[a<.1]))
sf.write('audio/mix.wav',mix.astype(np.float32),SR,subtype='FLOAT')
