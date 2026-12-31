"""The film's own song, cafe noise, test library and song matcher (after A. Wang, ISMIR 2003).
python3 dsp.py song | cafe | lib | match"""
import numpy as np,sys,os,soundfile as sf
from scipy.signal import butter,sosfilt,resample_poly,fftconvolve
from scipy.ndimage import maximum_filter
FS=16000;hz=lambda m:440*2**((m-69)/12)
# ------------------------------------------------------------------ a tiny cafe trio: piano, bass, brushes
def piano(f,d,fs,g=1.):
    x=np.arange(int((d+.35)*fs))/fs;v=0
    for h in range(1,9):
        fh=f*h*np.sqrt(1+.0004*h*h)
        if fh<fs*.47:v=v+np.sin(2*np.pi*fh*x+h)*np.exp(-x*(1.1+.55*h)*(f/300)**.4)/h**1.25
    return g*v*np.clip(x/.004,0,1)*np.clip((d+.35-x)/.3,0,1)
def bass(f,d,fs,g=1.):
    x=np.arange(int((d+.1)*fs))/fs;v=sum(np.sin(2*np.pi*f*h*x)*np.exp(-x*(1.5+h))/h**1.1 for h in range(1,6));return g*v*np.clip(x/.006,0,1)*np.clip((d+.1-x)/.09,0,1)
def render(notes,dur,fs,seed=0,bpm=112):
    """notes: (kind,beat,length,midi,gain); swing eighths; brushes on every beat"""
    N=int(dur*fs);y=np.zeros(N,'f4');b=60/bpm;r=np.random.default_rng(seed)
    def put(t,v):
        i=int(t*fs);n=min(len(v),N-i)
        if n>0:y[i:i+n]+=v[:n].astype('f4')
    sw=lambda t:int(t)+((t%1)*4/3 if t%1<=.5 else 2/3+(t%1-.5)*2/3)
    for k,t,l,m,g in notes:put(sw(t)*b,(piano if k=='p' else bass)(hz(m),l*b,fs,g))
    br=butter(2,[2200/(fs/2),min(.95,6800/(fs/2))],'band',output='sos')
    for q in range(int(dur/b)):
        for o,g in((0,.055 if q%2 else .03),(2/3,.018)):
            n=int(.16*fs);x=np.arange(n)/fs;put((q+o)*b,g*sosfilt(br,r.standard_normal(n))*np.exp(-x*(22 if o==0 else 40)))
    return y
def ode():
    """Beethoven, Symphony No. 9, finale theme (1824, public domain), our own arrangement in D"""
    A=[66,66,67,69,69,67,66,64,62,62,64,66];E1=[(66,1.5),(64,.5),(64,2)];E2=[(64,1.5),(62,.5),(62,2)]
    B=[(64,1),(64,1),(66,1),(62,1),(64,1),(66,.5),(67,.5),(66,1),(62,1),(64,1),(66,.5),(67,.5),(66,1),(64,1),(62,1),(64,1),(57,2)]
    mel=[(m,1) for m in A]+E1+[(m,1) for m in A]+E2+B+[(m,1) for m in A]+E2
    ch=[(38,(54,57,61,64)),(43,(55,59,62,66)),(38,(54,57,61,64)),(45,(55,59,61,64))]  # Dmaj9 Gmaj7 D A7
    a1=[0,1,0,3];a2=[0,1,3,0];bb=[3,0,3,3];pr=a1+a2+bb+a2;N=[];t=0
    for m,l in mel:N.append(('p',t,l*.95,m+12,.40));N.append(('p',t,l*.9,m,.13));t+=l
    for i,c in enumerate(pr):
        root,v=ch[c]
        for o in((0,1.4),(2.5,.9)):
            for m in v:N.append(('p',i*4+o[0],o[1],m,.075))
        nx=ch[pr[(i+1)%16]][0]
        for j,m in enumerate((root,root+7,root+12,nx+(2 if nx<=root else -1))):N.append(('b',i*4+j,.9,m,.42))
    return N,64
def made_up(seed):
    """an invented song: random key, tempo, chords and tune, same instruments"""
    r=np.random.default_rng(1000+seed);key=int(r.integers(-6,6));bpm=int(r.integers(84,150));mj=r.random()<.6;sc=np.array([0,2,4,5,7,9,11] if mj else [0,2,3,5,7,8,10]);N=[];deg=[int(r.choice([0,3,4,5,1])) for _ in range(8)];deg=deg+deg;p=int(r.integers(5,10));t=0
    S=lambda d:int(12*(d//7)+sc[d%7])
    motif=[(int(r.integers(-2,3)),float(r.choice([.5,1,1,1,1.5,2]))) for _ in range(24)];k=0
    while t<64:
        dp,l=motif[k%24];k+=1;p=int(np.clip(p+dp,2,14));m=62+key+S(p);N.append(('p',t,l*.95,m,.40));N.append(('p',t,l*.9,m-12,.13));t+=l
    for i,d in enumerate(deg):
        for o,l in((0,1.4),(2.5,.9)):
            for j in(0,2,4,6):N.append(('p',i*4+o,l,50+key+S(d+j),.075))
        for j,q in enumerate((0,4,7,int(r.integers(1,6)))):N.append(('b',i*4+j,.9,38+key+S(d+q)-(12 if S(d+q)+key>8 else 0),.42))
    return N,bpm
# ------------------------------------------------------------------ analysis
WIN,HOP=2048,512;w_=np.hanning(WIN);KMAX=400  # bins of 7.8 Hz, up to 3.1 kHz; slices 0.128 s, one every 0.032 s
def spec(y):
    n=(len(y)-WIN)//HOP+1;i=np.arange(WIN)+HOP*np.arange(n)[:,None];return np.abs(np.fft.rfft(y[i]*w_,axis=1))[:,:KMAX].T/(w_.sum()/2)
def peaks(S,per=30):
    """local maxima in a neighbourhood of about 0.4 s by 120 Hz; at most `per` strongest in each second"""
    L=np.log(S+1e-6);M=(maximum_filter(L,(17,13))==L)&(np.arange(KMAX)[:,None]>11);f,t=np.where(M);a=S[f,t];sec=(t*HOP/FS).astype(int);keep=np.zeros(len(t),bool)
    for s in np.unique(sec):j=np.where(sec==s)[0];keep[j[np.argsort(-a[j])[:per]]]=True
    o=np.where(keep)[0];o=o[np.argsort(t[o]*1000+f[o])];return t[o],f[o],a[o]
FAN=8
def pairs(t,f):
    """each star with the next FAN stars in its target zone; one number per pair: pitch 1, pitch 2, gap"""
    P=[]
    for i in range(len(t)):
        n=0
        for j in range(i+1,len(t)):
            d=t[j]-t[i]
            if d>63:break
            if d<2 or abs(f[j]-f[i])>127:continue
            P.append((i,j));n+=1
            if n==FAN:break
    P=np.array(P);h=(f[P[:,0]].astype(np.int64)<<18)|(f[P[:,1]].astype(np.int64)<<8)|(t[P[:,1]]-t[P[:,0]]);return h,t[P[:,0]],P
# in the film, cafe time = film time and song time = film time + 6.3 s; the phone listens from 8 to 16 s
T0,TL,TC=14.3,8.0,8.0;NLIB=1000
def one(s):
    N,b=made_up(s);y=render(N,34.,FS,s,b);t,f,a=peaks(spec(y));h,tt,_=pairs(t,f);return h,tt
def sung():
    """the same tune sung: other key, other tempo, one voice with vibrato, no band"""
    N,_=ode();r=np.random.default_rng(9);fs=FS;y=np.zeros(int(40*fs));b=60/104;sc=0
    for k,t,l,m,g in [q for q in N if q[0]=='p' and q[4]==.40]:
        d=l*b;x=np.arange(int(d*fs))/fs;f=hz(m-12+3+r.normal(0,.12))*(1+.012*np.sin(2*np.pi*5.4*x)*np.clip(x/.25,0,1)-.03*np.exp(-x*25));ph=2*np.pi*np.cumsum(f)/fs;v=0
        for h in range(1,12):
            fh=hz(m-9)*h;A=sum(a*np.exp(-((fh-c)/w)**2) for c,w,a in((650,220,1.),(1080,260,.6),(2650,400,.25)))+.05;v=v+A*np.sin(h*ph)
        i=int((t*b+r.normal(0,.03)+.1)*fs);v=v*np.clip(x/.05,0,1)*np.clip((d-x)/.08,0,1);y[i:i+len(v)]+=v
    return y/np.abs(y).max()*.8
if __name__=='__main__':
    k=sys.argv[1]
    if k=='song':
        N,_=ode();y=render(N,35.,48000,5);y/=np.abs(y).max();sf.write('data/ode48.wav',y*.8,48000);sf.write('data/ode16.wav',resample_poly(y*.8,1,3),FS,subtype='FLOAT')
    if k=='cafe':
        from kokoro_onnx import Kokoro
        K=Kokoro("../models/kokoro-v1.0.onnx","../models/voices-v1.0.bin");r=np.random.default_rng(3);D=24.;Y=np.zeros((int(D*48000),2))
        TX=["So I told her we could just take the early train instead, and she laughed, because nobody in that family has ever been early for anything.","Do you want to split one of those? I can never finish a whole one, but I always think that I can.","No, the other street, the one behind the market, with the blue door. You walk past it every single morning.","It was raining, of course, so we stayed inside and played cards until about two in the morning.","I think the meeting moved to Thursday. Or maybe that was last week. Honestly, I've lost track.","He bought the bicycle in March, and he has ridden it exactly once, to the shop and back.","Wait, is that the same dog? The one that ate the sandwich? I love that dog.","My sister swears by this place. She says the secret is the oven, it's older than all of us."]
        V=['am_michael','bf_emma','am_fenrir','af_bella','bm_george','af_nicole','am_puck','bf_isabella']
        for i,(v,tx) in enumerate(zip(V,TX)):
            a,s=K.create(tx,voice=v,speed=1.05);a=resample_poly(a,2,1);a/=np.sqrt((a**2).mean());p=np.linspace(-.8,.8,8)[(i*3)%8];g=.7+.5*r.random();off=int(r.uniform(0,len(a)))
            a=np.roll(np.tile(np.concatenate([a,np.zeros(int(r.uniform(.3,1.)*48000))]),6),-off)[:len(Y)];Y[:len(a),0]+=a*g*np.sqrt((1-p)/2);Y[:len(a),1]+=a*g*np.sqrt((1+p)/2)
        L=int(1.1*48000);ir=r.standard_normal((L,2))*np.exp(-np.arange(L)/48000*7)[:,None];ir/=np.sqrt((ir**2).sum(0));wet=np.stack([fftconvolve(Y[:,c],ir[:,c])[:len(Y)] for c in(0,1)],1)
        Y=.55*Y+.75*wet;V0=Y.copy();x=np.arange(int(.5*48000))/48000
        for z in np.sort(r.uniform(.4,D-1,17)):
            f0=r.uniform(2300,4300);v=sum(np.sin(2*np.pi*f0*q*x)*np.exp(-x*d)*g for q,d,g in((1,16,1),(1.51,22,.6),(2.33,30,.5),(3.1,44,.3)));p=r.uniform(-.8,.8);i=int(z*48000);g=r.uniform(.5,1.6);Y[i:i+len(v),0]+=v*g*(1-p)/2;Y[i:i+len(v),1]+=v*g*(1+p)/2
        n=r.standard_normal(Y.shape);n=sosfilt(butter(1,[90/24000,900/24000],'band',output='sos'),n,axis=0);Y+=n*.5;V0+=n*.5;q_=np.sqrt((Y**2).mean());Y/=q_;V0/=q_;sf.write('data/voices48.wav',V0*.1,48000,subtype='FLOAT');sf.write('data/cafe48.wav',Y*.1,48000,subtype='FLOAT')
    if k=='lib':
        from multiprocessing import Pool
        with Pool(4) as p:R=p.map(one,range(NLIB),chunksize=10)
        y=sf.read('data/ode16.wav')[0];t,f,a=peaks(spec(y));h,tt,_=pairs(t,f);R.append((h,tt))
        np.savez_compressed('data/lib.npz',h=np.concatenate([q[0] for q in R]),t=np.concatenate([q[1] for q in R]),s=np.concatenate([np.full(len(q[0]),i) for i,q in enumerate(R)]))
    if k=='match':
        y=sf.read('data/ode16.wav')[0];c=resample_poly(sf.read('data/cafe48.wav')[0].mean(1),1,3);i0=int(T0*FS);n=int(TL*FS);s=y[i0:i0+n];c=c[int(TC*FS):int(TC*FS)+n]
        D=np.load('data/lib.npz');out={}
        o=np.argsort(D['h'],kind='stable');H,TT,SS=D['h'][o],D['t'][o],D['s'][o]
        for snr in(20,6,3,0,-3,-6,-9):
            g=np.sqrt((s**2).mean()/(c**2).mean())*10**(-snr/20);x=s+c*g;t,f,a=peaks(spec(x));h,tt,P=pairs(t,f);lo=np.searchsorted(H,h);hi=np.searchsorted(H,h,'right')
            q=np.concatenate([np.arange(a_,b_) for a_,b_ in zip(lo,hi)]);qi=np.repeat(np.arange(len(h)),hi-lo);so=SS[q];off=TT[q]-tt[qi];best=np.zeros(NLIB+1,int);tot=np.bincount(so,minlength=NLIB+1)
            for z in range(NLIB+1):
                m=so==z
                if m.any():best[z]=np.unique(off[m],return_counts=True)[1].max()
            print('SNR %3d dB: %d stars %d pairs; right song %d in line (of %d hits); best wrong song %d; wrong songs with a hit %d; top is right: %s'%(snr,len(t),len(h),best[-1],tot[-1],best[:-1].max(),(tot[:-1]>0).sum(),best.argmax()==NLIB))
