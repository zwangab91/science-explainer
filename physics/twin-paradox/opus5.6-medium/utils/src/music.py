import json,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000;E=json.load(open('events.json'));N=int(E['dur']*SR);rg=np.random.default_rng(4)
vo,_=sf.read('a/vo.wav');from scipy.signal import resample_poly
for l in json.load(open('cues.json'))['lines']:
    for c in E['cut']:assert not l['t']-.02<c/30<l['e']+.02,('the title cut falls inside line',l['id'])
vo=resample_poly(vo,2,1);TA,TB=[c/30 for c in E['cut']];ia,ib=int(round(TA*SR)),int(round(TB*SR));vo=np.concatenate([vo[ia:ib],vo[:ia],vo[ib:]])  # title card first
E['ev']=[[t+(TB-TA if t<TA-.05 else -TA if t<TB-.7 else 0),k,v] for t,k,v in E['ev']]
vo=np.pad(vo,(0,max(0,N-len(vo))))[:N]
f=lambda m:440*2**((m-69)/12)
def lp(x,c,o=2):return sosfilt(butter(o,c,fs=SR,output='sos'),x,axis=0)
def hp(x,c,o=2):return sosfilt(butter(o,c,'high',fs=SR,output='sos'),x,axis=0)
dry=np.zeros((N,2));wet=np.zeros((N,2))
def put(x,t,g=1,pan=0,w=.4):
    i=int(t*SR);
    if i>=N or i<0:return
    x=x[:N-i];s=np.stack([x*np.sqrt((1-pan)/2),x*np.sqrt((1+pan)/2)],1)*g*1.41;dry[i:i+len(x)]+=s*(1-w*.5);wet[i:i+len(x)]+=s*w
def piano(m,d=4,b=1):
    t=np.arange(int(d*SR))/SR;y=0
    for k in range(1,9):
        fr=f(m)*k*np.sqrt(1+.0004*k*k)
        if fr<16000:y=y+np.sin(2*np.pi*fr*t+k)*(b*.55)**(k-1)/k**.6*np.exp(-t*(1.0+.55*k)*(f(m)/300)**.4)
    return y*np.minimum(1,t/.006)*np.minimum(1,(d-t)/.3)
def bell(m,d=2.5):
    t=np.arange(int(d*SR))/SR;return sum(a*np.sin(2*np.pi*f(m)*r*t)*np.exp(-t*q) for r,a,q in[(1,1,2.2),(2.76,.35,5),(5.4,.15,9),(2,.3,3)])*np.minimum(1,t/.003)
def pad(ms,d):
    t=np.arange(int((d+3)*SR))/SR;L=np.zeros((len(t),2))
    for m in ms:
        for k,(dt,c) in enumerate([(-.07,0),(.06,1),(0,0),(.02,1)]):
            fr=f(m+dt);ph=rg.random()*6;y=sum(np.sin(2*np.pi*fr*h*t+ph*h)/h**1.7 for h in range(1,7));L[:,c]+=y*(1+.15*np.sin(2*np.pi*(.11+.03*k)*t+ph))
    e=np.minimum(1,t/2.5)*np.clip((d+3-t)/3,0,1);return L*e[:,None]/len(ms)
# sections: start, end, chords (bass + voicing), brightness, arpeggio density
D=E['dur'];C={'Dadd':[38,57,62,64,69],'Bm':[35,54,59,62,66],'G':[31,55,59,62,66],'A':[33,57,61,64,69],'Em':[40,55,59,64,67],'F#m':[42,54,57,61,66],'Gm':[31,55,58,62,69]}
S=[(0,20.5,['Dadd','Bm','G'],.5,0),(20.5,38.5,['Dadd','A','Bm','G'],1,1),(38.5,66.8,['G','Dadd','Em','A','G'],.7,2),(66.8,88.3,['Bm','F#m','G','Em'],.65,0),(88.3,143.5,['Dadd','A','Bm','G','Dadd','F#m','G','A'],.8,2),(143.5,152.9,['Bm','G'],.6,0),(152.9,174.9,['G','A','F#m','Bm'],.85,1),(174.9,198.8,['Em','G','Dadd','A'],.9,2),(198.8,213,['G','A','Bm'],1,1),(213,D,['G','Dadd'],.8,1)]
KN=np.array(E['KN']);O=lambda t:t if t>=KN[-1,0] and t==D else float(np.interp(t,KN[:,0],KN[:,1]))
CL={l['id']:l for l in json.load(open('cues.json'))['lines']};J1,N1,R1=CL['j1']['t']-.3,CL['n1']['t']-.35,CL['r1']['t']-.35
S=[(O(a),D if b==D else O(b),c,g,r) for a,b,c,g,r in S]
i=[k for k,q in enumerate(S) if q[2]==['G','A','F#m','Bm']][0]  # the roads; after them, Ada's maps get their own sections
S[i:i+1]=[(S[i][0],J1)+S[i][2:],(J1,N1,['Em','G','Dadd','A','Bm'],.7,2),(N1,R1,['G','A','F#m','Bm','G','A'],.8,1)];S[i+3]=(R1,)+S[i+3][1:]
for a,b,ch,g,arp in S:
    ch=ch*max(1,round((b-a)/len(ch)/6.5))   # chords stay about six seconds long, however long the section
    d=(b-a)/len(ch)
    for i,c in enumerate(ch):
        t0=a+i*d;V=C[c];p=pad(V[1:],d);p=lp(p,700+900*g);j=int(t0*SR);n=min(len(p),N-j);wet[j:j+n]+=p[:n]*.05*g;dry[j:j+n]+=p[:n]*.04*g
        tt=np.arange(int((d+1)*SR))/SR;ba=(np.sin(2*np.pi*f(V[0])*tt)+.35*np.sin(4*np.pi*f(V[0])*tt))*np.minimum(1,tt/1)*np.clip((d+1-tt)/1.5,0,1);put(ba,t0,.075*g,0,.1)
        if arp:
            st=.75 if arp==1 else .5;n=int(d/st);pat=[1,3,2,4,3,2,4,3] 
            for k in range(n):
                if arp==1 and k%4==3:continue
                put(piano(V[pat[k%8]]+12*(k%8==5),3.2,.8),t0+k*st+rg.normal()*.006,(.052 if arp==1 else .034)*(1+.3*(k%4==0)),.5*np.sin(k*1.1),.6)
        else:put(piano(V[2]+12,5,.7),t0+.05,.07,-.2,.8);put(piano(V[3]+12,5,.7),t0+d*.5,.05,.25,.8)
for m,q in[(62,0),(69,.18),(74,.36),(78,.54)]:put(piano(m,6,.9),.25+q,.1,0,.8)
# fx
penta=[62,64,66,69,71,74,76,78,81,83]
def noise(d,lo,hi):
    x=rg.standard_normal(int(d*SR));return sosfilt(butter(2,[lo,hi],'band',fs=SR,output='sos'),x)
for t,k,v in E['ev']:
    if k=='candle':put(bell(74+[0,2,4,7,9,12,14,16,19,21][int(v)],1.6),t,.045,(v-4)/9,.6);x=noise(.25,900,5000);put(x*np.exp(-np.arange(len(x))/SR*18),t,.06)
    elif k=='ding':put(bell(penta[int(v)]+12,1.8),t,.075,.45,.5)
    elif k=='dong':put(bell(penta[int(v)],2),t,.095,-.45,.5)
    elif k=='tick':
        tt=np.arange(int(.09*SR))/SR;put((np.sin(2*np.pi*(1900 if v else 1500)*tt)+.4*rg.standard_normal(len(tt)))*np.exp(-tt*75),t,.075,0,.25)
    elif k=='chime':
        for i,m in enumerate([74,78,81]):put(bell(m,3),t+i*.07,.05*v,0,.7)
    elif k=='whoosh':
        n=noise(1.8,150,1800);q=np.linspace(0,1,len(n));put(n*np.sin(np.pi*q**.7)**2,t-.35,.13*v,0,.5)
    elif k=='turn':
        tt=np.arange(int(1.2*SR))/SR;put(np.sin(2*np.pi*(150*tt+120*tt**2))*np.sin(np.pi*tt/1.2)**2,t-.4,.05*v,.3,.5)
    elif k=='flash':put(bell(81,3),t,.09,-.4,.7);put(bell(86,3),t+.02,.08,.4,.7);n=noise(1.4,500,6000);put(n*np.exp(-np.arange(len(n))/SR*4),t,.05,0,.6)
    elif k=='thud':
        tt=np.arange(int(.9*SR))/SR;put(np.sin(2*np.pi*(48*tt+9*(1-np.exp(-tt*22))))*np.exp(-tt*5),t,.4,.2,.25);n=noise(.7,700,5000);put(n*np.exp(-np.arange(len(n))/SR*7),t+.08,.09,.4,.3)
    elif k=='blow':n=noise(1.1,300,2600);q=np.linspace(0,1,len(n));put(n*np.sin(np.pi*q**.6),t,.16,0,.3)
ir=rg.standard_normal((int(3.2*SR),2))*np.exp(-np.arange(int(3.2*SR))/SR*2.1)[:,None];ir=lp(hp(ir,180),5200);ir/=np.sqrt((ir**2).sum(0))
W=np.stack([fftconvolve(wet[:,c],ir[:,c])[:N] for c in(0,1)],1)
mus=dry+W*.9
env=np.sqrt(np.maximum(lp((vo**2)[:,None],4,1)[:,0],0));env/=np.percentile(env,95);duck=1-.4*np.clip(env*1.6,0,1);hold=np.maximum.reduceat(duck*0+1-duck,np.arange(0,N,SR//4)).repeat(SR//4)[:N]
for k in range(1,9):hold=np.maximum(hold,np.pad(hold,(k*SR//4,0))[:N]*(1-k/10))   # the music comes back slowly, so a pause stays a pause
mus*=(1-lp(hold[:,None],1.5,1))
v=hp(vo[:,None],75)[:,0];v=v+.18*hp(v[:,None],3500)[:,0]
v/=np.sqrt((v[np.abs(v)>.01]**2).mean());v*=.125
mr=np.sqrt((mus**2).mean());mus*=.012/mr
fade=np.clip((D-np.arange(N)/SR)/2.2,0,1)
mix=mus*fade[:,None]+(v[:,None]+.04*np.stack([fftconvolve(v,ir[:,c])[:N] for c in(0,1)],1))
sf.write('a/mix.wav',np.tanh(mix*1.05)/1.05,SR,subtype='PCM_24')
print('vo/mus dB',20*np.log10(.125/.012),abs(mix).max())
