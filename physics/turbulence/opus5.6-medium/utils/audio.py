import numpy as np,soundfile as sf,json
from scipy.signal import butter,sosfilt,sosfiltfilt,fftconvolve,resample_poly
SR=48000;C_=json.load(open('cues.json'));T=C_['dur'];N=int(T*SR);r=np.random.default_rng(14)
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
def clink(t,g=.05,pan=0.,k=1.):
    d=.5;x=tt(d);b=r.uniform(.94,1.07)*k;v=sum(a*np.sin(2*np.pi*f*b*x+r.uniform(0,6))*np.exp(-x*dd) for f,a,dd in((3150,.6,16),(5230,1,13),(7420,.7,19),(9980,.45,26),(12350,.25,34)));v+=np.sin(2*np.pi*210*x)*np.exp(-x*60)*1.2;add(fx,t,v*np.clip(x/.0006,0,1),g,pan,.35)
def land(t,g=.05,pan=0.):
    clink(t,g,pan)
    s=0.
    for k in range(1,7): s=k*np.pi/22;clink(t+s,g*np.exp(-s*7)*.7,pan,1.02)

def plip(t,g=.1,pan=0.,k=1.): # a drop landing in liquid
    x=tt(.35);f=(620+900*x/.12*(x<.12)+900*(x>=.12))*k;v=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-x*26)*np.clip(x/.004,0,1);add(fx,t,v,g,pan,.9)
def bubbles(a,b,rate,g):
    n=int((b-a)*rate)
    for z in np.sort(r.uniform(a,b,n)):
        d=r.uniform(.03,.09);x=tt(d);f=r.uniform(300,1100)*(1+x/d*.7);add(fx,z,np.sin(2*np.pi*np.cumsum(f)/SR)*np.sin(np.pi*x/d)**2,g*r.uniform(.3,1),r.uniform(-.6,.6),.25)

def pour(a,d,g=.09): # milk stream going into the glass: soft, bubbly, falling pitch of a filling glass
    n=r.standard_normal((int(d*SR),2));add(fx,a,flt(n,(350,2600),'band',1)*env(d,.12,.5)[:,None],g*.55,rv=.35)
    for z in np.sort(r.uniform(a,a+d-.15,int(d*34))): plip(z,g*r.uniform(.12,.5),r.uniform(-.3,.3),r.uniform(.45,.95))
def swirl(a,d,g=.05,f=(120,1500),n=6): # slow turning water
    for k in range(n): whoosh(a+k*d/n*.9,d/n*2.1,r.uniform(*f),r.uniform(*f),g*r.uniform(.6,1),.5,r.uniform(-.8,.8),r.uniform(-.8,.8))
def flow(a,d,g,f=(90,900)): wind(a,d,g,f,.8,.7)
# opening
pour(2.95,5.3,.13);swirl(4.6,7,.05);sub(0,11,38,.06,2.5);pad(0,6.6,[50,57,62,65],.038,800,2.4);pad(6.2,4.6,[46,53,58,62,65,69],.056,1900,1.2);boom(8.0,.42,88,33);bells(8.2,12.5,.4,[77,81,84,88,84,81],.017,1.4)
a=q('a2');pad(a-.3,8.2,[43,50,55,58,62],.040,1100);pad(a+7.3,q('b1')-a-7,[45,52,57,60],.038,1000,2,1.4);sub(a,q('b1')-a,31,.055);swirl(a,q('b1')-a-1,.026,(90,700),7)
# the pipe
a=q('b1');pad(a-.3,8.2,[50,57,62,64],.036,1000);pad(a+7.4,q('b2')-a-7.2,[48,55,60,64],.036,900);flow(a+1.4,q('b2')-a-1.,.020,(80,420));bells(a+1.8,q('b2')-.6,.86,[74,76,81,79],.012,1.3)
tq=q('b2',0,1)-.1;a=tq+.2;riser(q('b2')-.2,a-q('b2')+.2,50,62,.035);boom(a,.40,100,36);flow(a,q('b4')-a+.4,.050,(130,2600));swirl(a,q('b4')-a,.055,(200,2400),6);pad(a-.1,q('b4')-a+.5,[45,52,57,60,63],.048,1700,.5,1.5);sub(a,q('b4')-a,33,.08,.4)
a=q('b4');pad(a-.2,8.8,[43,50,55,59],.036,900);z=q('b4',4);flow(z,q('b4',6)-z,.016,(80,400));pad(z,q('b4',6)-z+1,[50,57,62,66],.034,1100,1.2);z=q('b4',6);flow(z,q('c1')-z,.040,(130,2400));pad(z-.1,q('c1')-z+.6,[45,52,57,63],.042,1600,.8,1.2);boom(z+.7,.22,90,36)
# rings
a=q('c1');b=q('c3');ck=q('c1',1)+.4+5.1;pad(a-.2,ck-a+.8,[41,48,53,57,60],.040,1000);riser(ck-3,3.,46,60,.045);whoosh(ck-3.4,3.8,240,1500,.10,.85);boom(ck,.55,105,31,3.6);pad(ck-.1,b-ck+.3,[46,53,58,62,65,69],.052,2000,.5,2);sub(ck,b-ck,34,.08,.5);bells(ck+.5,b-.3,.33,[82,77,86,81,89,84],.013,1.);swirl(ck+.6,b-ck-1,.05,(250,2400),6)
# the rhyme
a=q('c3');b=q('d1');pad(a-.2,7.6,[43,50,55,58,62],.044,1300);pad(a+6.9,b-a-6.8,[48,55,60,63,67],.040,1200,1.8);sub(a,b-a,31,.06);swirl(a,b-a-1,.034,(120,900),8)
for k,z in enumerate((q('c3',1),q('c3',1)+1.75,q('c3',2),q('c3',2)+2.1)): [bell(z+.11*i,(74,79,82,86)[k]-0+12*(i%2),.020/(1+i*.5),(-.5,.5)[i%2],1.) for i in range(3)]
z=q('c4',1)+3.6;pad(z,b-z+.2,[43,50,55],.034,600,1.4)
# the rule, all at once
a=q('d1');pad(a-.2,q('d2')-a+.6,[50,57,62,64,69],.038,1200)
for k in range(4): pluck(q('d1',3)+.1+k*.42,hz([62,69,74,69][k]),.045,1.6,(-.5,.5,-.2,.2)[k])
a=q('d2');pad(a-.2,q('d3')-a+.5,[45,52,57,60,63],.046,1600);swirl(a,q('d3')-a-.4,.050,(150,1900),8);sub(a,q('d3')-a,33,.07)
a=q('d3');pad(a-.2,q('d3',2)-a+.4,[48,55,60,64],.036,1100);z=q('d3',2);riser(z-.4,2.8,43,55,.04);whoosh(z-.2,2.9,1800,160,.13,.8);boom(z+2.35,.5,80,28,3.4);pad(z+1.6,q('e1')-z-1.3,[41,48,53,56,60],.044,1200,1.4);bell(q('d3',3)+.3,79,.035,-.4,1.6)
# two glasses, the average
a=q('e1');ta=q('e1',1)-.3;pad(a-.2,q('e2')-a+.4,[46,53,58,62],.040,1200);pour(ta+.12,4.9,.11);swirl(ta+1.5,q('e2')-ta-1.6,.036,(120,1200),5)
a=q('e2');z=q('e2',2);pad(a-.2,z-a+.5,[43,50,55,58],.038,1000);pad(z-.2,q('e3')-z+.4,[50,57,62,66,69],.046,1300,1.6);whoosh(z-.3,1.6,900,220,.06,.5)
# the trap: each new unknown a step higher, never resolving
a=q('e3');b=q('e4');sub(a,b-a,33,.07);pad(a-.2,q('e3',1)-a+.6,[45,52,57,60],.038,900)
for k,(z,e) in enumerate(((q('e3',1),q('e3',3)),(q('e3',3),q('e3',4)),(q('e3',4),b))): pad(z-.1,e-z+.6,[45+k,52+k,57+k,60+k,63+k],.040+.004*k,1100+250*k,.8,1.)
for z,nn in ((q('e3',1)+.05,69),(q('e3',2),75),(q('e3',3)+.2,70),(q('e3',3)+1.7,76),(q('e3',4)+.1,71),(q('e3',4)+1.2,77)): bell(z,nn,.055,0,1.5);boom(z,.10,80,40,1.2)
a=q('e4');pad(a-.2,q('f1')-a+.4,[43,50,55,59,62],.042,1300);bell(q('e4',1)+.6,79,.05,.2,2.)
# a pattern
a=q('f1');pad(a-.2,q('f1',2)-a+.4,[50,57,62,66],.042,1300);pad(q('f1',2)-.2,q('f2')-q('f1',2)+.6,[47,54,59,62,66],.044,1600)
for z,nn in ((q('f1',1)+2.9,57),(q('f1',2)+.6,69),(q('f1',2)+2.4,81)): bell(z,nn,.055,0,2.);pluck(z,hz(nn),.06,2.)
a=q('f2');pad(a-.2,q('f2',2)-a+.4,[45,52,57,61,64],.044,1500);swirl(a,q('g1')-a-.5,.036,(150,1500),8);z=q('f2',2);pad(z-.1,q('g1')-z+.3,[41,48,53,56,60],.046,1500,.8);sub(z,q('g1')-z,29,.07)
for w_ in (z+1.1,z+1.7,z+2.05,z+3.1): boom(w_,.16,140,45,1.);whoosh(w_-.1,.5,2600,600,.05,.3,r.uniform(-.6,.6),r.uniform(-.6,.6))
# the prize
a=q('g1');z=q('g1',2);pad(a-.2,z-a+.4,[48,55,60,63],.036,1000);riser(z-.1,3.9,45,69,.055);pad(z,4.2,[45,52,57,60],.034,900);z=q('g1',3);pad(z-.1,q('h1')-z+.3,[43,50,55,58,62],.040,1100,.8);sub(z,q('h1')-z,31,.05)
# close
a=q('h1');z=q('h1',1);pad(a-.2,z-a+.5,[50,57,62,66],.044,1200);pad(z-.2,q('h1',2)-z+.4,[47,54,59,62,66],.050,1800);swirl(z,q('h1',2)-z,.05,(150,1900),7);sub(z,q('h1',2)-z,35,.07);z=q('h1',2);pad(z-.2,q('h2')-z+.4,[43,50,55,59,62],.044,1400)
a=q('h2');ts=q('h2',2)-.35;pad(a-.2,ts-a+.5,[45,52,57,61,64],.042,1200);pad(ts-.2,5.2,[43,50,55,59,62,66],.054,2000,1.);pad(ts+4.4,T-ts-4.4,[38,50,57,62,66,69,74],.058,2200,1.2,3.);sub(ts,T-ts,38,.075,1,3);swirl(ts,7.4,.060,(160,1600),8);bells(ts+.5,T-3,.5,[74,78,81,86,90,86],.014,1.5)
clink(ts+.15,.030,.2,.62)
for z in np.arange(ts+.9,ts+7.2,.72): clink(z+r.uniform(-.05,.05),.012,r.uniform(-.4,.4),.62)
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
