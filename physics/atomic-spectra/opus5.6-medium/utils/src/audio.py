import numpy as np,soundfile as sf,json
_J=json.load(open('cues.json'));CD=_J['dur'];Q={(c['id'],c['i']):(c['t0'],c['t1']) for c in _J['cues']}
def q(a,i=0,e=0): return Q[(a,i)][e]
from scipy.signal import butter,sosfilt,sosfiltfilt,fftconvolve,resample_poly
SR=48000;T=CD;N=int(T*SR);r=np.random.default_rng(8)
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


def chords(t0,t1,seq,g=.045,br=1200):
    n=len(seq);d=(t1-t0)/n
    for k,c in enumerate(seq): pad(t0+k*d-.4,d+2.2,c,g,br,1.8,2.2)
def arp(t0,t1,step,seq,g=.016,dec=1.):
    for i,z in enumerate(np.arange(t0,t1,step)): bell(z,seq[i%len(seq)],g,np.sin(i*1.7)*.65,dec)
Am=[45,52,57,60,64];F=[41,53,57,60,64];G=[43,50,55,59,62];C=[48,52,55,60,64];Dm=[38,50,57,62,65];E=[40,52,56,59,64];Em=[40,52,55,59,64]
LF=lambda lam:330*656.28/lam
def note(t,lam,g=.10,dec=1.8,pan=0): # a spectral line as a note : pitch proportional to the light's frequency
    x=tt(dec*2.2);f=LF(lam);v=sum(np.sin(2*np.pi*f*h*x)*np.exp(-x*(1.4+h*.8)/dec*1.6)*a for h,a in((1,1),(2,.35),(3,.12),(4.02,.06)));add(fx,t,v*np.clip(x/.004,0,1),g,pan,.8)
HL={3:656.28,4:486.13,5:434.05,6:410.17}
# 1 sky
sub(0,q('b1'),33,.09);pad(.1,8,[45,52,57,64,69],.055,1300,1.2);boom(.9,.25,80,33);chords(7,q('a3'),[F,Am,Dm],.04,900);chords(q('a3'),q('b1'),[E,Am],.045,1500)
arp(1.2,5,.42,[69,72,76,81,84],.022,1.2);e=q('a3',2);whoosh(e-.6,3.2,300,4200,.13,.75);arp(e+.4,e+3.4,.13,[57,60,64,69,72,76,81,84,88],.014,.7)
# 2 prism, sun
b=q('b1',1);whoosh(b-.6,2.4,500,3000,.10,.9,-.8,-.1);bell(b+1.7,81,.05,0,1.8,fx);whoosh(b+2.4,2.4,900,6000,.09,.6,0,.5);arp(b+2.6,b+4.8,.11,[64,69,72,76,81,84,88],.017,.8)
chords(q('b1'),q('c1')-.4,[Am,F,C,G,Am,F],.045,1400);sub(q('b1'),q('c1')-q('b1'),33,.06)
whoosh(q('b2',1)+.4,4.2,250,2400,.10,.85);boom(q('b3',1)-.35,.45,90,34);
for z in range(30): bell(q('b3',1)-.35+z*.022*1.6,60+[0,3,5,7,10][z%5]+12*(z//10),.012,z/15-1,.5,fx)
arp(q('b4')+.5,q('c1')-.6,.12*2,[57,64,60,69],.012,.8)
# 3 flame
c=q('c1');n=r.standard_normal((int((q('c2')-c+.4)*SR),2));d_=len(n)/SR;cr=flt(n,[90,900],'band')*(.7+.3*np.sin(tt(d_)*9)*np.sin(tt(d_)*5.3))[:,None][:len(n)];add(fx,c-.5,cr[:len(n)]*env(d_,.6,.5)[:len(n),None],.09)
for z in np.sort(r.uniform(q('c1',1)+.2,q('c2')+.2,70)): add(fx,z,flt(r.standard_normal(int(.02*SR)),3500,'high')*np.exp(-tt(.02)*250)[:int(.02*SR)],.05*r.random(),r.uniform(-.3,.4),.3)
whoosh(q('c1',1)+1.2,1.6,200,1200,.12,.4);chords(c,q('c4')-.2,[Dm,Am,F,G],.04,1100);sub(c,q('c4')-c,38,.05)
z=q('c2',1);whoosh(z,1.4,4000,300,.08,.2);note(q('c2',2)+.1,589.0,.11);note(q('c2',2)+1.9,589.6,.09)
ch={0:[656.28,486.13,434.05],1:[667.8,587.6,501.6,447.1],2:[640.2,614.3,585.2],3:[527,492,438.4,404.6]}
for k in range(4):
    s=q('c4',k+1)-.12;add(fx,s,np.sin(2*np.pi*120*tt(.9))*np.exp(-tt(.9)*5)*(1+.6*np.sign(np.sin(2*np.pi*60*tt(.9)))),.035,(k-1.5)*.4,.2)
    for w,l in enumerate(ch[k]): note(s+.03*w,l,.055,1.4,(k-1.5)*.4)
chords(q('c4')-.2,q('d1')-.3,[Am,Dm],.04,1300)
# 4 match
chords(q('d1')-.3,q('e1')-.4,[F,G,Am,Am],.048,1500);riser(q('d1')+.6,q('d2')-q('d1')-.7,45,57,.045);boom(q('d2'),.5,100,36);note(q('d2'),589.0,.12,2.2,-.2);note(q('d2')+.06,589.6,.10,2.2,.2);sub(q('d1'),14,33,.07)
# 5 atom, staircase
chords(q('e1')-.4,q('e2'),[Dm,Am],.045,1000);sub(q('e1'),8,38,.06);chords(q('e2'),q('e7'),[Am,F,C,G,Am],.034,1000);chords(q('e7')-.2,q('f1')-.3,[F,E],.045,1600)
import types,re as _re
src=open('scenes.py').read();a_=src.index('def drops(t):');b_=src.index('JP=drops(0)');ns=dict(q=q);exec(src[a_:b_],ns)
for T_,d,a,b in ns['drops'](0):
    if b>a: whoosh(T_,d,300,900,.05,.8);add(fx,T_+d,np.sin(2*np.pi*150*tt(.12))*np.exp(-tt(.12)*40),.10,-.2,.3)
    else:
        add(fx,T_+d,np.sin(2*np.pi*110*tt(.15))*np.exp(-tt(.15)*30),.14,-.3,.3);note(T_+.8*d,HL[a],.13,2.,-.1)
        if T_>=q('e3'): note(T_+.75*d+1.2,HL[a],.05,1.2,.2)
# 6 string
chords(q('f1')-.3,q('g1')-.3,[Dm,F,Am,G,C],.032,900)
for k,dl in enumerate((.45,1.05,1.65)): pluck(q('f1',3)+dl,110*(k+1),.24,2.4,(k-1)*.6)
pluck(q('f1',2)+.6,110,.22,2.6,-.5);xx=tt(1.2);add(fx,q('f1',4)+.15,(np.sin(2*np.pi*275*xx+4*np.sin(2*np.pi*13*xx))+.6*np.sin(2*np.pi*291*xx))*np.exp(-xx*3.2),.10,0,.3)
for k in range(4): boom(q('f2')-.1+k*.25,.10,80,40,.8)
# 7 backwards
g=q('g2');chords(q('g1')-.3,q('g3')-.3,[Am,Dm,E],.036,1000);T1=g+2.55;whoosh(T1-1.7,1.7,600,1800,.07,.95,-.9,-.2);note(T1,656.28,.13,1.6);whoosh(T1,.6,400,1200,.07,.8)
for k in range(9): whoosh(q('g2',2)-1.1+k*.32,1.1,900,500+k*90,.035,.5,-.9,.9)
chords(q('g3')-.3,q('h1')-.3,[F,C,G,Am,F,G],.04,1300);sub(q('g3')-.3,20,29,.07);
for z in np.sort(r.uniform(q('g3',1)+1,q('h1')-1,110)): bell(z,r.choice([69,72,76,81,84,88]),.006,r.uniform(-.8,.8),.5,fx)
note(q('g4',4),589.0,.09,2.)
# 8 helium
chords(q('h1')-.3,q('i1')-.3,[Dm,Am,E,F,C,G],.046,1300);sub(q('h1')-.3,14,38,.08);boom(q('h1')-.5,.35,80,30,3);note(q('h1',2)+.75,587.56,.13,2.4);note(q('h1',3)+.1,589.0,.08);note(q('h1',3)+.2,589.6,.08)
for w,l in enumerate((706.5,667.8,587.6,501.6,447.1)): note(q('h2',2)+w*.05,l,.07,2.6,(w-2)*.3)
boom(q('h2',2),.35,90,34);add(fx,q('h3')+.3,np.sin(2*np.pi*120*tt(1.))*np.exp(-tt(1.)*4)*(1+.6*np.sign(np.sin(2*np.pi*60*tt(1.)))),.04,-.2,.2)
# 9 marbles
chords(q('i1')-.3,q('i2')-.3,[F,G,Am],.042,1100);sub(q('i1')-.3,q('j1')-q('i1'),29,.06);pad(q('i2')-.4,4.2,E,.035,800,1,.8);boom(q('i2',1),.5,100,34);pad(q('i2',1)-.1,4,[45,57,61,64,69],.055,2000,.3,2)
chords(q('i3')-.2,q('j1')-.4,[F,G,Am,F],.042,1300);arp(q('i3'),q('i3',4),.16,[60,64,67,72,64,69],.009,.5);whoosh(q('i3',4),3.4,300,1600,.08,.9);bell(q('i3',4)+3.0,88,.05,0,2,fx)
# 10 your turn
pad(q('j1')-.2,5.4,Am,.035,900);whoosh(q('j1',2)-.3,2.2,400,4000,.10,.8);pad(q('j2')-.2,9.6,[45,52,57],.026,700,2,.6)
tl=(q('j2',1)+.2,q('j2',2)+.3,q('j2',3)+.4,q('j2',3)+1.1)
for s,l in zip(tl,HL.values()): note(s,l,.13,2.)
s=q('j3')-.05;boom(s,.6,110,34,3)
for w,l in enumerate(HL.values()): note(s+w*.11,l,.12,3.,(w-1.5)*.3)
pad(s,5,[45,57,61,64,69],.055,2200,.2,2.4)
# 11 end
chords(q('k1')-.3,q('k2')-.3,[F,G,Am],.05,1500);chords(q('k2')-.3,q('k2',2),[F,C],.05,1700);pad(q('k2',2)-.4,CD-q('k2',2)+.4,[45,52,57,61,64,69],.06,2300,1.5,4.5);sub(q('k1')-.3,CD-q('k1'),33,.08,1.5,3.5);boom(q('k2',2,1)+1.0,.3,80,33,3)
arp(q('k2')+.3,q('k2',2,1)+1,.21,[57,64,69,73,76,81,85,88],.014,.9)
for w,l in enumerate(HL.values()): note(q('k2',2,1)+1.4+w*.42,l,.10,3.,(w-1.5)*.3)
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
