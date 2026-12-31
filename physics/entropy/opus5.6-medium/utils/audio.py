import json,re,numpy as np,soundfile as sf
src=open('PROJECT_FILES/general-relativity/source/audio.py').read()
# reuse the synth voices (pad, pluck, whoosh, thud, boom, ping, filters) from the general relativity film
i=src.index("# sections");h=src[:i].replace("web/timeline.json","timeline.json");exec(h)
j=src.index("def nz(d)");k=src.index("# outdoor ambience");exec(src[j:k])
T={l['scene']:(l['t0'],l['t1']) for l in L}
Am=[[45,57,60,64,71],[41,57,60,65,69],[48,55,60,64,67],[43,55,59,62,67]]
Dk=[[38,53,57,62,65],[45,52,57,60,64],[41,53,57,60,64],[40,52,56,59,64]]
Li=[[48,55,60,64,71],[43,55,59,62,67],[45,57,60,64,67],[41,53,57,60,69]]
S=lambda n:T[n][0]
secs=[(0,T['hook'][1]+.1,Dk,.35,0,0),(T['hook'][1]+.1,S('laws')-.3,Am,.6,.55,1),(S('laws')-.3,S('four1')-.5,Dk,.55,.4,0),(S('four1')-.5,S('ent1')-.4,Am,.5,.62,0),(S('ent1')-.4,S('rev1')-.4,Li,.7,.7,0),(S('rev1')-.4,S('rev3')-.1,Dk,.6,.35,0),(S('rev3')-.1,S('nud1')-.3,Am,.7,.8,1),(S('nud1')-.3,S('past1')-.4,Dk,.65,.4,0),(S('past1')-.4,S('past3')-.3,Am,.6,.55,0),(S('past3')-.3,S('past4')-.5,Li,.8,.65,0),(S('past4')-.5,S('end1')-.4,Dk,.8,.3,0),(S('end1')-.4,S('end2')-.3,Li,1.0,.9,0),(S('end2')-.3,DUR,Am,.75,.6,0)]
for a,b,ch,pg,pl,rv in secs:
    n=max(1,round((b-a)/6.6));d=(b-a)/n
    for i in range(n):
        c=ch[i%4]
        for m in c[1:]:add(mus,pad(m,d+2.4),max(0,a+i*d-.3),.10*pg)
        s=np.arange(int((d+1.5)*SR))/SR;add(mus,(np.sin(2*np.pi*f(c[0])*s)+.35*np.sin(4*np.pi*f(c[0])*s))*env(len(s),1,1.4),a+i*d,.2*pg)
        if not pl:continue
        pat=[1,2,4,3,2,4,3,1];st=d/16
        for k in range(16):
            if rng.random()<.22 and k%4:continue
            m=c[pat[k%8]]+12*(1 if k%8 in(2,5) else 0);tt=a+i*d+k*st
            if tt>DUR-4:continue
            x=pluck(m+12,(.7+.3*(k%4==0))*rng.uniform(.8,1))
            if rv:x=x[:int(1.1*SR)]*np.linspace(1,.0,int(1.1*SR))**.6;x=x[::-1]*np.minimum(1,np.arange(len(x))[::-1]/300);tt=max(0,tt-1.05)  # backward piano for backward time
            add(mus,x,tt,.08*pl,rng.uniform(-.5,.5))
mus=filt(mus,5200)
def egg():  # crack, splat, settling drips (impact at 0.55 s into the sound)
    n=int(3.4*SR);o=np.zeros(n)
    def put(x,t):i=int(t*SR);o[i:i+len(x)]+=x[:n-i]
    put(filt(rng.standard_normal(int(.05*SR)),2500,'high')*np.exp(-np.arange(int(.05*SR))/SR*90)*1.2,.55)
    for q in range(26):
        d=int(.02*SR);put(filt(rng.standard_normal(d),[1500,7000],'band')*np.exp(-np.arange(d)/SR*300)*rng.uniform(.2,1.0),.55+rng.exponential(.12))
    d=int(.8*SR);t=np.arange(d)/SR;put((filt(rng.standard_normal(d),[180,1100],'band')*2.2*np.exp(-t*7)*(1+.6*np.sin(2*np.pi*23*t+3*np.sin(9*t)))+np.sin(2*np.pi*(75*t-20*t*t))*np.exp(-t*13)*.9),.555)
    for q in range(7):
        d=int(.09*SR);t=np.arange(d)/SR;fr=rng.uniform(260,520);put(np.sin(2*np.pi*(fr*t+900*t*t))*np.exp(-t*45)*rng.uniform(.08,.25),.9+rng.random()*1.4)
    return o
EGG=egg();IMP=55/24
CP=T['hook'][1]+.15;tb=CP+(152-55)/24          # moment the backward egg closes up
r=EGG[::-1];add(fx,r,tb-(len(EGG)/SR-.55),.62);add(fx,whoosh(1.7,150,900,.2),tb,.16);add(fx,thud(.5,120),CP+(152-17)/24,.25)
a=T['laws'][0]-.3;add(fx,r,a+(150-55)/24-(len(EGG)/SR-.55),.28)
EC=T['end2'][0]-.25;add(fx,thud(.4,130),EC+15/24,.2);add(fx,whoosh(1.6,150,900,.95),EC+IMP-1.6,.2);add(fx,EGG,EC+IMP-.55,.8);add(fx,boom(5),EC+IMP+.02,.3)
p=T['pair4'][1]-.4;add(fx,EGG,p+10/24-.55,.3)
tt=T['how'][1]+.5;add(fx,whoosh(2.1,300,3000,.93),tt-.1,.22);add(fx,boom(4.5),tt+1.9,.4);add(fx,ping(81,3),tt+1.9,.05)
# collisions of the simulated balls, taken from the simulation itself
def click(fr,d=.07):t=np.arange(int(d*SR))/SR;return (np.sin(2*np.pi*fr*t)+.5*np.sin(2*np.pi*fr*2.71*t))*np.exp(-t*75)
def hits(P,dmin,fps):
    v=np.diff(P,axis=0);j=np.linalg.norm(np.diff(v,axis=0),axis=2)*fps;o=[]
    s=np.linalg.norm(v,axis=2).mean()*fps
    for k in range(P.shape[1]):
        w=np.where((j[1:-1,k]>.25*s)&(j[1:-1,k]>=j[:-2,k])&(j[1:-1,k]>j[2:,k]))[0]
        o+=[((q+1)/fps,min(2,j[q+1,k]/s),P[q,k,0]-1) for q in w]
    return o
g=np.load('../gas/gas100.npz');g4=np.load('../gas/gas4.npz')
F0=T['four2'][0]+.05
for t,am,pn in hits(g4['r'],.12,60):
    if t<T['ways1'][0]-F0:add(fx,click(1150+rng.uniform(-60,60)),F0+t,.10*am,pn*.6)
REL=T['hund1'][1]+.7;add(fx,whoosh(.7,500,2500,.5),REL-.7,.12)
def patter(P,t0,sp,t1,gn):
    for t,am,pn in hits(P,.05,60):
        if t0+t/sp<t1 and rng.random()<.55:add(fx,click(1500+rng.uniform(-300,300),.04),t0+t/sp,gn*am,pn*.6)
patter(g['fwd'],REL,1,T['hund3'][0],.022)
GO=T['rev3'][0]-.1;patter(g['back'],GO,1.95,T['nud1'][0],.022);NG=T['nud2'][0]-.45;patter(g['nud'],NG,1.12,T['nud3'][0]-.3,.022)
FZ=T['rev2'][0]+.15;add(fx,thud(.8,90),FZ,.4);add(fx,whoosh(.8,300,2400,.8),T['rev2'][0]+1.7,.22);add(fx,whoosh(3.6,150,1600,.97),GO+5.6-3.5,.25);add(fx,ping(84,2.5),GO+5.7,.07);add(fx,ping(91,2.5),GO+5.7,.05)
add(fx,ping(96,.8),T['nud1'][0]+2.7,.09);add(fx,whoosh(1.2,200,1800,.6),T['nud1'][0]+1.3,.12);add(fx,boom(3),NG+3,.25)
wy=T['ways1'][0]
for k in range(16):add(fx,click(700+45*k,.08),wy+.2+k*.11,.045)
add(fx,whoosh(1.1,300,2200,.6),T['ways2'][0]-.75,.14);add(fx,ping(81),T['ways2'][0]+.8,.06);add(fx,ping(76),T['ways2'][1]-1.3,.06)
add(fx,boom(3.5),T['hund3'][0]+4.5,.3);add(fx,whoosh(3.4,150,1500,.95),T['hund4'][0]+.8,.15);add(fx,ping(79),T['hund4'][0]+4.4,.06)
add(fx,ping(74,2.5),T['ent1'][0]+.9,.07);add(fx,whoosh(2.6,100,1100,.7),T['nud3'][0]+1,.16)
x=filt(nz(T['past3'][0]+2-T['past2'][0]),[200,1400],'band');add(fx,x*env(len(x),1,1.2)[:,None],T['past2'][0]-.5,.045)
x=filt(nz(6.5),130)*5;add(fx,x*env(len(x),1.5,1.5)[:,None],T['past3'][0]+1.2,.14);add(fx,whoosh(5,80,900,.9),T['past3'][0]+6,.28);add(fx,boom(6),T['past3'][1]+1.2,.45)
add(fx,whoosh(4.5,80,700,.6),T['past5'][0]+.6,.2);add(fx,whoosh(4.5,90,900,.8),T['end1'][0]-.2,.25)
n=int(3.0*SR);t=np.arange(n)/SR;ir=filt(rng.standard_normal((n,2)),4200)*np.exp(-t*2.2)[:,None];ir/=np.sqrt((ir**2).sum(0))
wet=np.stack([fftconvolve(mus[:,c]+.4*fx[:,c],ir[:,c])[:N] for c in(0,1)],1)
v,sr=sf.read('out/vo.wav');from scipy.signal import resample_poly;v=resample_poly(v,2,1);V=np.zeros(N);V[:min(N,len(v))]=v[:N]
V=filt(V,75,'high');lvl=np.sqrt(filt(V*V,8).clip(0));V=V/np.maximum(1,(lvl/.09)**.45);V*=.78/np.abs(V).max()
en=fftconvolve((np.abs(V)>.02).astype(float),np.hanning(int(.7*SR))/np.hanning(int(.7*SR)).sum(),'same');dk=np.clip(en*3,0,1)
B=mus+.5*wet;B/=np.abs(B).max();F=fx/np.abs(fx).max()*.62
mix=np.stack([V,V],1)*.9+B*.5*(1-.70*dk)[:,None]+F*(1-.35*dk)[:,None]
e=int(DUR*SR);fo=np.ones(N);k=int(2.2*SR);fo[e-k:e]=np.linspace(1,0,k)**1.5;fo[e:]=0
mix=np.tanh(mix*1.1*fo[:,None])/1.02;sf.write('out/mix.wav',mix[:e],SR)
rm=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9);print('voice',rm(V[np.abs(V)>.02]),'music under voice',rm((B*.5*(1-.7*dk)[:,None])[dk>.9]),'music alone',rm((B*.5)[dk<.05]),'fx',rm(F))
