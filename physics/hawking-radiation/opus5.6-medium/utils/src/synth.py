# Building blocks for music and effects. Run inside audio.py, which defines END, np and sg first.
SR=48000;N=int((END+.5)*SR);rng=np.random.default_rng(5)
mu=np.zeros((N,2),np.float32);fx=np.zeros((N,2),np.float32)
hz=lambda m:440*2**((m-69)/12)
def put(b,t,x,g=1,pan=0):
    i=int(t*SR)
    if i>=N or i<0:return
    if x.ndim==1:x=np.stack([x*np.cos((pan+1)*np.pi/4),x*np.sin((pan+1)*np.pi/4)],1)*1.2
    n=min(len(x),N-i);b[i:i+n]+=g*x[:n]
def lp(x,f,o=2):return sg.sosfilt(sg.butter(o,f,fs=SR,output='sos'),x,axis=0)
def hp(x,f,o=2):return sg.sosfilt(sg.butter(o,f,'high',fs=SR,output='sos'),x,axis=0)
def env(n,a,r):
    e=np.ones(n);a=min(int(a*SR),n//2);r=min(int(r*SR),n//2);e[:a]=.5-.5*np.cos(np.pi*np.arange(a)/a);e[n-r:]=.5+.5*np.cos(np.pi*np.arange(r)/r);return e
def pad(ms,d,cut=900,a=2.5,r=3):
    n=int(d*SR);t=np.arange(n)/SR;o=np.zeros((n,2))
    for m in ms:
        for c in(0,1):
            for dt in(-.06,.045):
                f=hz(m+dt*(1 if c else -1));ph=rng.random();k=np.zeros(n)
                for h in range(1,7):k+=np.sin(2*np.pi*(f*h*t+ph*h)+.6*np.sin(2*np.pi*.11*t+h+c))/h**1.7
                o[:,c]+=k
    return lp(o,cut)*env(n,a,r)[:,None]/len(ms)*.16
def pluck(m,d=1.8,b=1.):
    n=int(d*SR);t=np.arange(n)/SR;f=hz(m);e=np.exp(-t*3.2);return (np.sin(2*np.pi*f*t+1.4*b*np.exp(-t*9)*np.sin(2*np.pi*2*f*t))*e+.25*np.sin(2*np.pi*2.001*f*t)*np.exp(-t*5))*np.minimum(1,t/.004)*.2
def boom(d=5,f0=62,f1=30):
    n=int(d*SR);t=np.arange(n)/SR;f=f1+(f0-f1)*np.exp(-t*5);return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*1.1)*np.minimum(1,t/.01)*.8+lp(rng.normal(0,1,n),160)*np.exp(-t*3)*.8
def noise(d,lo,hi):
    x=rng.normal(0,1,(int(d*SR),2));return hp(lp(x,hi),lo)
def section(t0,t1,chords,cut,g,a=2.5,r=3):
    d=(t1-t0)/len(chords)
    for i,c in enumerate(chords):put(mu,t0+i*d-(1.0 if i else 0),pad(c,d+(2.2 if i<len(chords)-1 else 0)+(1.0 if i else 0),cut,a if i==0 else 2,r if i==len(chords)-1 else 2.4),g)
def arp(t0,t1,chords,g,bpm=84,step=.5):
    d=(t1-t0)/len(chords);q=60/bpm*step;k=0;t=t0
    while t<t1-.8:
        c=chords[min(int((t-t0)/d),len(chords)-1)];n=sorted(c)[-3:];p=[n[0]+12,n[1]+12,n[2]+12,n[1]+12,n[2]+12,n[0]+24,n[2]+12,n[1]+12][k%8]
        w=np.clip((t-t0)/3,0,1)*np.clip((t1-t)/2.5,0,1);put(mu,t,pluck(p),g*w*(.8+.4*(k%4==0)),.5*np.sin(k*1.3));k+=1;t+=q
