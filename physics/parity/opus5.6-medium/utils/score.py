import json,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve,resample_poly
sr=48000;J=json.load(open('cues.json'));cu={(c['id'],c['i']):c for c in J['cues']};T=lambda a,i=0:cu[a,i]['t0'];Ee=lambda a,i=0:cu[a,i]['t1']
Q=T('b1')-26.801;D=J['dur']-.1;N=int(D*sr);mus=np.zeros((N,2));fx=np.zeros((N,2));rng=np.random.default_rng(3)
def put(b,x,t,g=1,pan=0):
    i=int(t*sr)
    if i<0:x=x[-i:];i=0
    n=min(len(x),N-i)
    if n<=0:return
    l,r=np.cos((pan+1)*np.pi/4)*1.414,np.sin((pan+1)*np.pi/4)*1.414
    b[i:i+n,0]+=x[:n]*g*l;b[i:i+n,1]+=x[:n]*g*r
hz=lambda m:440*2**((m-69)/12)
def filt(x,f,k='low',o=2):return sosfilt(butter(o,np.array(f)/(sr/2),k,output='sos'),x)
_x=np.arange(4096)/4096*2*np.pi;WT=sum(np.sin(h*_x)/h**1.7 for h in range(1,7))
def pad(notes,t0,t1,g=.05,br=1400,a=2.2,r=2.8):
    n=int((t1-t0+r)*sr);t=np.arange(n)/sr;env=np.clip(t/a,0,1)**1.5*np.clip((t1-t0+r-t)/r,0,1)**1.5
    for ch in(0,1):
        s=np.zeros(n)
        for m in notes:
            for d in(-.07,.0,.06):
                f=hz(m+d+(.015 if ch else -.015));p=rng.random()*6.28
                s+=WT[((f*t+p)*4096).astype(np.int64)&4095]*(1+.25*np.sin(2*np.pi*.17*t+p))
        s=filt(s,br)*env*g/len(notes)**.5;i=int(t0*sr);k=min(n,N-i);mus[i:i+k,ch]+=s[:k]
def bell(m,d=3.5,b=1.0):
    t=np.arange(int(d*sr))/sr;f=hz(m);x=sum(a*np.sin(2*np.pi*f*r*t)*np.exp(-t*k) for a,r,k in((1,1,1.6),(.45*b,2.0,2.6),(.22*b,3.01,4),(.1*b,5.4,8)));return x*np.clip(t/.004,0,1)*np.clip((d-t)/.3,0,1)
def noise(d):return rng.standard_normal(int(d*sr))
def swell(d,f0,f1):
    x=noise(d);n=len(x);out=np.zeros(n);B=2048;w=np.hanning(B*2)
    for i in range(0,n-B*2,B):
        f=f0*(f1/f0)**(i/n);out[i:i+2*B]+=filt(x[i:i+2*B],[f*.6,min(f*1.6,20000)],'band')*w
    return out
def boom(d=2.5,f=46):t=np.arange(int(d*sr))/sr;return np.sin(2*np.pi*(f*t+14*(1-np.exp(-t*9))/9*2))*np.exp(-t*2.1)
# harmony (D minor / F colours, brightening toward the end)
b=[ (0,T('a3')),(T('a3'),(17.5+Q)),((17.5+Q),(26.4+Q)) ]
pad([38,50,57,62,65],0,8.4,.055);pad([34,46,53,62,65],8.4,15.6,.055);pad([36,48,55,60,67],15.6,(21.6+Q),.06);pad([38,50,57,64,69,74],(22.3+Q),(25.8+Q),.085,2400,.6)
def prog(t0,t1,ch,g=.05,br=1500):
    d=(t1-t0)/len(ch)
    for i,c in enumerate(ch):pad(c,t0+i*d,t0+(i+1)*d,g,br)
Fm=[41,53,60,65,69];C_=[36,48,55,64,67];Bb=[34,46,53,62,65];Dm=[38,50,57,62,65];Gm=[31,43,50,58,62];Am=[33,45,52,60,64];Ds=[38,50,57,64,69];Dmaj=[38,50,57,66,69]
prog((26.8+Q),(53.2+Q),[Fm,C_,Bb,Fm],.05,1700);prog(T('c1')-.3,T('c3')-.5,[Gm,Dm,Gm],.05,1200);prog(T('c3')-.2,T('d1')-.8,[Bb,Gm,Am],.05,1200)
prog(T('d1'),T('e1')-1,[Dm,Bb,Fm,C_],.048,1400);prog(T('e1'),T('f1')-1,[Gm,Dm,Bb],.05,1100);prog(T('f1'),T('g1')-1,[Dm,C_],.05,1300)
br=T('g2')+.62
prog(T('g1'),br-.1,[Dm,Gm],.055,1500);pad(Ds,br+.2,T('h1')-.8,.075,2600,.4);prog(T('h1'),T('i1')-1,[Bb,Gm,Dm],.045,1000)
prog(T('i1'),T('i2'),[Dm,Bb,C_],.05,1500);pad([33,45,52,57,64],T('i2'),T('i3'),.05,1300,.5,.6);pad(Dmaj,T('i3')+.1,T('i4')+1,.07,2600,.3);pad([31,43,50,59,62,66],T('i4')+1.4,T('i4')+4,.06,2400);pad([38,50,57,62,66,69,74],T('i4')+4,D-3,.08,2800,1.5)
# sparse arpeggio carrying the pulse
def arp(t0,t1,seqs,step=.6,g=.03):
    k=0;t=t0
    while t<t1:
        c=seqs[int((t-t0)/(t1-t0)*len(seqs))%len(seqs)];put(mus,bell(c[[2,4,3,4,2,3][k%6]]+12,2.6,.6),t,g*(.7+.5*rng.random()),.5*np.sin(k*1.3));k+=1;t+=step
arp((27.5+Q),(52.5+Q),[Fm,C_,Bb,Fm],.5,.026);arp(T('c3')+.5,T('d1')-1.5,[Bb,Gm,Am],.75,.02);arp(T('d1')+.5,T('e1')-1.2,[Dm,Bb,Fm,C_],.6,.022);arp(T('g1'),br-.8,[Dm,Gm],.4,.022);arp(T('h2'),T('i1')-1,[Gm,Dm],.8,.02);arp(T('i1')+.4,T('i2'),[Dm,Bb,C_],.5,.024);arp(T('i4')+.5,D-4,[[31,43,50,59,62],Dmaj,Dmaj],.5,.028)
# effects
put(fx,boom(3,42),(22.45+Q),.34);put(fx,swell(2.2,300,6000),(20.3+Q),.10)
for m,p in((62,-.4),(69,.4),(74,0)):put(fx,bell(m,5),22.5+Q+.06*abs(p)*10,.06,p)
put(fx,swell(1.8,400,3500),T('b1',1)-.2,.05)
for s in range(33,45):
    c=filt(noise(.03),[1800,6500],'band')*np.exp(-np.arange(int(.03*sr))/sr*160);g=.16*min(1,(s-32)/2)*min(1,(45-s)/2)
    put(fx,c,s,g,-.6);put(fx,c,s+.004,g,.6)
def pop(t,pan,m):put(fx,boom(1.2,62),t,.22,pan);put(fx,swell(.7,5000,700),t,.09,pan);[put(fx,bell(q,2.4),t+.05*i,.035,pan) for i,q in enumerate(m)]
pop(T('c1',3)+.55,-.5,[69,74]);pop(T('c1',3)+2.05,.5,[69,74,77]);put(fx,swell(1.6,500,2500),T('c2')+.9,.05);put(fx,bell(57,3),T('c2')+2.4,.05)
tk=Ee('c3',1)-1.0;put(fx,bell(81,1.6),tk,.03,-.4);put(fx,bell(86,1.6),tk+.12,.03,.1);put(fx,boom(2,40),T('c3',2)+3.8,.25)
put(fx,swell(1.6,400,3500),T('d1',2)+.6,.05);put(fx,swell(1.5,400,3000),T('d2',1)-.9,.05);put(fx,boom(1.6,50),T('d3')+.5,.2)
c0,c1=T('e2',2)+2.9,T('e2',2)+7.2;d=c1-c0;t=np.arange(int(d*sr))/sr;x=np.sin(2*np.pi*np.cumsum(900*(.12)**(t/d))/sr)*np.sin(np.pi*t/d)**.7
put(fx,x,c0,.018);put(fx,filt(noise(d+2),[3000,9000],'band')*np.sin(np.pi*np.arange(int((d+2)*sr))/((d+2)*sr))**2,c0,.02)
for i in range(16):put(fx,bell(86+[0,3,7,10][i%4]+12*(i%3==0),1.4),c1-1.6+i*.13+.05*rng.random(),.010,rng.random()*1.6-.8)
tb=Ee('e2',2)-2.9
def hum(t0,t1,g):
    n=int((t1-t0)*sr);t=np.arange(n)/sr;e=np.clip(t/.7,0,1)*np.clip((t1-t0-t)/.7,0,1);put(fx,(np.sin(2*np.pi*55*t)+.5*np.sin(2*np.pi*110*t)+.2*np.sin(2*np.pi*165*t))*e,t0,g)
hum(tb,T('f1')-.6,.05);rv=T('f1',2)+.35;rv2=T('f1',3)+.5;hum(T('f1')+.2,(rv+rv2)/2,.035);hum((rv+rv2)/2,T('g1')-.7,.035);put(fx,boom(1.6,38),rv+.1,.25);put(fx,swell(rv2-rv,250,1800),rv,.05)
# detector clicks: audibly sparse, then dense, then in between as the sample warms
wt,we=T('f2',1)+.3,Ee('f2',1)-.2;t=T('f1',0)+2.6
while t<T('g1')-1:
    mid=(rv+rv2)/2;r=4.5 if t<mid else 17-8*np.clip((t-wt)/(we-wt),0,1);t+=rng.exponential(1/r)
    c=filt(noise(.012),[1500,7000],'band')*np.exp(-np.arange(int(.012*sr))/sr*420);put(fx,c,t,.20,.15*rng.standard_normal())
put(fx,boom(1.4,50),T('g1',1),.16);put(fx,swell(.9,600,9000),br-.9,.14)
put(fx,boom(3.5,40),br,.55);cr=filt(noise(1.6),2500,'high')*np.exp(-np.arange(int(1.6*sr))/sr*5.5);put(fx,cr,br,.20)
for i in range(110):
    q=rng.exponential(.55);f=rng.uniform(2200,9000);dd=.12+.35*rng.random();tt=np.arange(int(dd*sr))/sr
    put(fx,(np.sin(2*np.pi*f*tt)+.6*np.sin(2*np.pi*f*1.51*tt))*np.exp(-tt*rng.uniform(12,40)),br+.02+q,.035*np.exp(-q*.8),rng.uniform(-.2,1))
put(fx,swell(.6,900,3500),T('h1',1),.07)
for k,p in((T('h2')+.9,-.5),(T('h2')+1.3,0)):[put(fx,bell(m,2.6),k+.05*j,.028,p) for j,m in enumerate((74,81,86))]
put(fx,bell(50,4,.3),T('h2',1)+.6,.07,.5);put(fx,swell(4,250,1600),T('i1',2)-.3,.05)
q0,q1=Ee('i2'),T('i3');k=q0
while k<q1-.1:put(fx,boom(.5,58),k,.22);put(fx,boom(.4,52),k+.2,.13);k+=.8
for i,m in enumerate((62,66,69,74,78)):put(fx,bell(m,4),T('i3')+.15+.07*i,.045,.3)
put(fx,boom(3,37),T('i4')+4,.25)
# room
n=int(2.8*sr);ir=np.stack([filt(rng.standard_normal(n),6000)*np.exp(-np.arange(n)/sr*2.4) for _ in(0,1)],1);ir/=np.sqrt((ir**2).sum(0))
wet=lambda x,a:x+a*np.stack([fftconvolve(x[:,c],ir[:,c])[:N] for c in(0,1)],1)
mus=wet(mus,.55);fx=wet(fx,.35)
vo,_=sf.read('audio/vo.wav');vo=resample_poly(vo,2,1)[:N];vo=np.pad(vo,(0,N-len(vo)));vo=filt(vo,75,'high');vo/=np.abs(vo).max()
e=fftconvolve(np.abs(vo),np.ones(2400)/2400,'same').clip(0);# gentle levelling
gate=(e>.012).astype(float);k=int(.45*sr);env=fftconvolve(gate,np.hanning(k)/np.hanning(k).sum(),'same')
lv=lambda x:np.sqrt((x[np.abs(x).sum(1)>1e-4]**2).mean())
vo2=np.tanh(vo*1.5)/np.tanh(1.5);vr=np.sqrt((vo2[e>.02]**2).mean())
mus*=vr*.40/lv(mus);mix=mus*(1-.52*env)[:,None]+fx*(1-.3*env)[:,None]*.85+(vo2[:,None]+.05*wet(np.repeat(vo2[:,None],2,1),1.)-.05*vo2[:,None])
f=np.ones(N);f[-int(1.6*sr):]=np.linspace(1,0,int(1.6*sr))**1.5;mix*=f[:,None]
sf.write('audio/mix.wav',mix/np.abs(mix).max()*.9,sr);sf.write('audio/bed.wav',(mus+fx)/np.abs(mus+fx).max()*.8,sr)
s=lambda a,b,x:20*np.log10(np.sqrt((x[int(a*sr):int(b*sr)]**2).mean())+1e-9)
print('vo rms',20*np.log10(vr));[print(n,'%.1f'%s(a,b,mus*(1-.52*env)[:,None]+fx*.85*(1-.3*env)[:,None])) for n,a,b in(('hook',2,8),('title',22.5,26),('clock',38,42),('forces',80,90),('cold',140,146),('clicks lo',155,157),('clicks hi',161,163),('break',br,br+2),('pauli',192,198),('quiz',q0,q1),('end',236.5,240))]
