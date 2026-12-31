import numpy as np, soundfile as sf, json
from scipy.signal import resample_poly, butter, sosfilt, fftconvolve
SR=48000; T=json.load(open("timeline.json")); L={l["id"]:l for l in T["lines"]}; TOT=T["total"]; N=int(TOT*SR)
S=lambda k:L[k]["s"]; E=lambda k:L[k]["e"]
rg=np.random.default_rng(7); t=np.arange(N)/SR
def env(pts): xs,ys=zip(*pts); return np.interp(t,xs,ys)
def f(m): return 440*2**((m-69)/12)
pad=np.zeros((N,2)); plk=np.zeros((N,2)); low=np.zeros((N,2)); fx=np.zeros((N,2))
def add(buf,s,x,pan=0.,g=1.):
    i=int(s*SR); 
    if i<0 or i>=N: return
    x=x[:N-i]; buf[i:i+len(x),0]+=x*g*np.cos((pan+1)*np.pi/4); buf[i:i+len(x),1]+=x*g*np.sin((pan+1)*np.pi/4)
# chords (midi): 4 s each unless a section says otherwise
Dm=[50,57,62,65,69];Bb=[46,53,62,65,70];F=[53,57,60,67,72];C=[48,55,60,64,67];Gm=[43,55,58,62,69];Am=[45,52,60,64,67];A=[45,52,61,64,69];Dadd=[50,57,62,66,69,76];G=[43,55,59,62,69];Bm=[47,54,62,66,69];Fsm=[54,57,61,66,69]
secs=[(0,S("h4")-.4,[Dm,Bb,Dm]),(S("h4")-.4,S("h5"),[Gm,Dm]),(S("h5"),E("h6")+.2,[Dm]),(E("h6")+.2,S("a1")-.35,[Bb]),(S("a1")-.35,S("a5"),[F,C,Dm,Bb]),(S("a5"),S("b1")-.35,[Gm,Bb,Dm]),
 (S("b1")-.35,S("c1")-.4,[F,C,Dm,Bb]),(S("c1")-.4,S("d1"),[Dm,Bb,F,C]),(S("d1"),S("e1"),[Bb,F,Gm,Dm]),(S("e1"),S("e4")-.4,[Dm,Am,Bb,A]),(S("e4")-.4,E("e4")+.35,[A]),
 (S("f2")-.6,S("g0")-.4,[Dm,Bb,Gm]),(S("g0")-.4,S("g1")-.3,[Gm,A]),(S("g1")-.3,S("g3")-.2,[Bb,F,C,Dm]),(S("g3")-.2,S("i1")-.5,[Gm,Bb,F,A]),(S("i1")-.5,S("i4")-.2,[G,Bm,G,A]),(S("i4")-.2,TOT,[Dadd,G,Dadd,Dadd])]
sched=[]
for a,b,ch in secs:
    n=max(1,round((b-a)/4)); d=(b-a)/n
    for i in range(n): sched.append((a+i*d,d,ch[i%len(ch)]))
sos_lp=butter(2,1500,fs=SR,output="sos")
for s,d,ch in sched:
    n=int((d+2.4)*SR); tt=np.arange(n)/SR; e=np.minimum(1,tt/1.3)*np.clip((d+2.4-tt)/2.4,0,1); e=e*e*(3-2*e)
    for j,m in enumerate(ch):
        for det,pan in((-.05,-.7),(.05,.7),(0,0)):
            fr=f(m+det); ph=rg.random()*6.28; x=np.zeros(n)
            for h in range(1,9): x+=np.sin(2*np.pi*fr*h*tt+ph*h)/h**1.7*np.exp(-fr*h/2600)
            x*=1+.10*np.sin(2*np.pi*(.17+.05*j)*tt+ph)
            add(pad,s,x*e,pan,.030/(1+.12*j))
    r=ch[0]-12 if ch[0]>43 else ch[0]
    add(low,s,(np.sin(2*np.pi*f(r)*tt)+.35*np.sin(4*np.pi*f(r)*tt))*e,0,.10)
pad=np.stack([sosfilt(sos_lp,pad[:,c]) for c in(0,1)],1)
# felt-piano plucks
def note(m,d=3.0,b=1.):
    tt=np.arange(int(d*SR))/SR; fr=f(m); x=sum(np.sin(2*np.pi*fr*h*(1+.0003*h*h)*tt)*a*np.exp(-tt*(1.3+.9*h)) for h,a in((1,1),(2,.42*b),(3,.20*b),(4,.10*b),(5,.05*b)))
    return x*np.minimum(1,tt/.006)
den=lambda x:next((v for a,b,v in[(0,S("h4"),(2.0,.5)),(S("a1"),S("a5"),(.5,.6)),(S("a5"),S("b1"),(1.,.5)),(S("b1"),S("b4")-.7,(.5,.8)),(S("b4")-.7,S("b7"),(.25,.8)),(S("b7"),S("c1"),(1.,.6)),(S("c1"),S("d1"),(.5,.65)),(S("d1"),S("e1"),(1.,.7)),(S("e1"),S("e4")-.4,(.25,.62)),(S("f2")+1,S("g0"),(1.,.55)),(S("g0"),S("g1"),(.5,.5)),(S("g1"),S("g3"),(1.,.7)),(S("g3"),S("i1")-.5,(.5,.7)),(S("i1")-.4,S("i4"),(.5,.75)),(S("i4"),S("i6"),(1.,.8))] if a<=x<b),None)
for s,d,ch in sched:
    x=s;i=0
    while x<s+d-.05:
        q=den(x)
        if q is None: x+=.5;continue
        step,g=q; notes=[c+12 for c in ch[1:]]; m=notes[[0,2,1,3,2,0,3,1][i%8]%len(notes)]+(12 if i%8==6 else 0)
        add(plk,x+rg.normal(0,.006),note(m),.5*np.sin(i*1.7),g*(.05+.025*(i%4==0))*(.8+.4*rg.random())); x+=step;i+=1
# reverb
def ir(sec,lo,hi):
    n=int(sec*SR); tt=np.arange(n)/SR; x=rg.normal(size=(n,2))*np.exp(-tt*6.2/sec)[:,None]; so=butter(2,[lo,hi],"band",fs=SR,output="sos"); x=np.stack([sosfilt(so,x[:,c]) for c in(0,1)],1); return x/np.sqrt((x**2).sum(0))
R=ir(3.6,180,5200)
wet=lambda b,g:b+g*np.stack([fftconvolve(b[:,c],R[:,c])[:N] for c in(0,1)],1)
# effects
def noise(a,b,lo,hi,g,fi=.8,fo=.8,mod=.0):
    n=int((b-a)*SR); tt=np.arange(n)/SR; e=np.clip(tt/fi,0,1)*np.clip((b-a-tt)/fo,0,1)*(1+mod*np.sin(2*np.pi*.23*tt+1)*np.sin(2*np.pi*.11*tt))
    so=butter(2,[lo,hi],"band",fs=SR,output="sos")
    for c in(0,1): x=sosfilt(so,rg.normal(size=n))*e*g; i=int(a*SR); x=x[:N-i]; fx[i:i+len(x),c]+=x
def boom(s,g=.5,fr=46):
    tt=np.arange(int(3.5*SR))/SR; add(fx,s,np.sin(2*np.pi*(fr*tt+9*(1-np.exp(-tt*9))/9*2))*np.exp(-tt*1.7)*np.minimum(1,tt/.004),0,g)
def ping(s,m,g=.12,p=0): add(plk,s,note(m,4,.6),p,g)
def whoosh(s,g=.12,d=1.4):
    n=int(d*SR); tt=np.arange(n)/SR; e=np.sin(np.pi*tt/d)**3; x=rg.normal(size=n); so=butter(2,[300,2600],"band",fs=SR,output="sos"); x=sosfilt(so,x)*e
    p=np.linspace(-.9,.9,n); i=int(s*SR); fx[i:i+n,0]+=x*g*np.cos((p+1)*np.pi/4); fx[i:i+n,1]+=x*g*np.sin((p+1)*np.pi/4)
noise(0,S("h2"),40,160,.10,2,1); noise(S("h4")-.4,S("h6")-.2,60,300,.022,1,1)
boom(.3,.30); whoosh(S("h2")+1.6,.10,3.0); boom(S("h5")-.05,.34); boom(E("h6")+.35,.50)
ping(18.9,81,.10); ping(19.5,86,.08,.4)
noise(S("a5")+3.0,S("b1")-.2,220,1300,.10,2.5,.7,.5)
noise(S("b1")-.35,S("b7")+1.8,350,2600,.030,.8,1.5,.3); noise(S("b1")-.35,S("b7")+1.8,90,300,.05,.8,1.5,.2)
GO=S("b4")-.7; ping(GO,74,.16); ping(GO+2.5,69,.08,.5); ping(GO+5,76,.08,-.5); ping(GO+10,81,.16,-.4); ping(GO+10.12,86,.12,-.4); ping(GO+12.5,57,.12,.4)
c=S("c2"); ping(c+1.1,74,.10,-.5); ping(c+2.2,81,.12); ping(c+2.25,77,.10,.3); ping(c+4.6,84,.07,.6); ping(c+4.6,89,.05,-.3); ping(c+7,86,.09)
noise(S("c3"),S("c4")-.3,300,1500,.05,.6,.6,.4); ping(S("c3")+1.45+.95,77,.1,-.2); ping(S("c3")+2.95,65,.12,.2)
whoosh(S("c4")-.2,.08,2.8); ping(S("c4")+3.2,93,.06,.7)
ping(S("d2")+.9,81,.12); ping(S("d2")+.9,74,.1); boom(127.7,.16)
noise(S("e1"),E("e4")+.35,50,180,.09,3,.15); noise(S("e2")-.1,S("e3")-.2,300,1500,.045,.6,.6,.4)
# riser into the silence
a=S("e3")+2.5;b=E("e4")+.35;n=int((b-a)*SR);tt=np.arange(n)/SR;k=(tt/(b-a))**2.2;add(fx,a,(np.sin(2*np.pi*np.cumsum(110+110*k)/SR)+.5*np.sin(2*np.pi*np.cumsum(165+165*k)/SR))*k,0,.05);noise(a,b,800,5000,.03,b-a,.04)
# heartbeat in the silent view
for i in range(5): boom(E("e4")+1.1+i*1.12,.16,40)
boom(S("f1")+.02,.22,42)
for i,x in enumerate([S("f3")+.1,175.1,176.4,177.6,178.6]): ping(x,[69,72,74,77,81][i],.07,-.4+.2*i)
noise(S("g0")-.2,S("g1")+6.2,220,1300,.06,.6,3.4,.3)
for i in range(3): whoosh(S("g3")+4.4+i*1.61,.05,1.3)
whoosh(S("g4")+1.9,.09,1.8); noise(S("i2")-.1,S("i3")-.2,220,1300,.05,1.2,.5,.4)
q=S("i3")+2.62; ping(q,78,.13); ping(q,81,.13,.3); ping(q+.1,86,.10,-.3); q=S("g0")+6.4; ping(q,69,.10,-.2); ping(q+.02,74,.09,.2); boom(S("i4")-.1,.32)
mus=wet(pad,.55)*.9+wet(plk,.7)*.95+low
gm=env([(0,0),(2,.95),(S("h5")-.25,1),(S("h5")-.05,.25),(E("h6"),.45),(E("h6")+.5,1.5),(S("a1")-.6,1.3),(S("a1"),.95),(S("e1"),1),(S("e4"),1.3),(E("e4")+.33,1.45),(E("e4")+.40,0),(S("f2")-.7,0),(S("f2")+.8,.8),(S("g1"),.95),(S("g1")+4,1.15),(S("i1"),.95),(S("i4"),1.25),(S("i5"),1.1),(TOT-3.2,1.1),(TOT-.3,0),(TOT,0)])
# reverb tail is allowed to ring for a moment after the cut
tail=np.exp(-np.clip(t-(E("e4")+.36),0,None)*2.2)*(t>=E("e4")+.36)*(t<S("f1"))*.55
mus=mus*(gm+tail)[:,None]
# voice
v,sr=sf.read("voice.wav"); v=resample_poly(v,2,1)[:N]; v=np.pad(v,(0,N-len(v)))
v=sosfilt(butter(2,75,"high",fs=SR,output="sos"),v)
e=np.sqrt(np.maximum(sosfilt(butter(1,8,fs=SR,output="sos"),v**2),1e-9)); th=.10; g=np.where(e>th,(e/th)**(-.45),1.); g=np.maximum(sosfilt(butter(1,12,fs=SR,output="sos"),g),.2); v=v*g; v/=np.abs(v).max()/.80
pres=sosfilt(butter(1,[2500,6500],"band",fs=SR,output="sos"),v); v=v+.18*pres
act=(e>.012).astype(float); k=np.ones(int(.35*SR))/int(.35*SR); act=np.clip(fftconvolve(act,k,"same")*1.6,0,1)
duck=1-.74*act
R2=ir(1.1,300,6000); vs=np.stack([v,v],1); vw=np.stack([fftconvolve(v,R2[:,c])[:N] for c in(0,1)],1)
out=vs*.95+vw*.045+(mus*1.0+wet(fx,.18)*(.75+.25*duck[:,None]))*duck[:,None]*.78
out=np.tanh(out*1.05)/1.05
fo=np.clip((TOT-t)/1.2,0,1)[:,None]; out*=fo
sf.write("mix.wav",out,SR,subtype="PCM_24")
def db(x): return 20*np.log10(np.sqrt((x**2).mean())+1e-9)
m=(mus+fx)*duck[:,None]*.78
for a,b in[(3,5),(13.5,20.5),(26.6,30),(42,45),(53,56),(62,69),(75,86),(99,107),(141,146),(153,156),(161,166),(182,189),(205,211),(216,226),(229,233),(241,245)]:
    i,j=int(a*SR),int(b*SR); print(a,b,"voice",round(db(v[i:j]),1),"bed",round(db(m[i:j]),1))
