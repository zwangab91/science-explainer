from eng import *
import skia, OpenEXR, phys
TLs={e['id']:(e['t0'],e['t1']) for e in json.load(open('/tmp/la/src/tl.json'))}
t0=lambda i:TLs[i][0]; t1=lambda i:TLs[i][1]
AM=np.array([1.0,.60,.20],f32); IC=np.array([.34,.62,1.0],f32); WH=np.array([1,.96,.9],f32); RD=np.array([1.,.25,.12],f32)
class Ov:
    def __init__(s): s.s=skia.Surface(W,Hh); s.c=s.s.getCanvas(); s.c.clear(0)
    def comp(s,img,a=1.0,tint=None):
        A=s.s.toarray(colorType=skia.kRGBA_8888_ColorType); ys=np.nonzero(A[...,3].any(1))[0]
        if len(ys)==0: return
        y0,y1=ys[0],ys[-1]+1; q=A[y0:y1]; m=q[...,3]>0; p=q[m].astype(f32)/255   # toarray gives unpremultiplied
        r=img[y0:y1]; al=p[:,3:]*a; col=p[:,:3]**2.2
        if tint is not None: col=col*tint
        r[m]=r[m]*(1-al)+col*al
def pt(col=(0,0,0),a=1.,w=0,blur=0,cap=True):
    p=skia.Paint(AntiAlias=True,Color4f=skia.Color4f(*[float(c) for c in col],float(np.clip(a,0,1))))
    if w: p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(float(w)); p.setStrokeJoin(skia.Paint.kRound_Join)
    if w and cap: p.setStrokeCap(skia.Paint.kRound_Cap)
    if blur: p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,float(blur)))
    return p
def path(P,close=False):
    q=skia.Path(); q.moveTo(float(P[0][0]),float(P[0][1])); [q.lineTo(float(a),float(b)) for a,b in P[1:]]
    if close: q.close()
    return q
def win(a,b,t,f=.5): return float(ss(a-f/2,a+f/2,t)*(1-ss(b-f/2,b+f/2,t)))
def glowline(img,P,col,a=1.,w=2.0,halo=True):
    if a<=.004: return
    if halo: poly(img,P,w*4.5,np.asarray(col)*.07*a)
    poly(img,P,w,np.asarray(col)*1.0*a)
def cutpoly(P,u):
    "first fraction u of a polyline by length"
    P=np.asarray(P,float); s=np.concatenate([[0],np.cumsum(np.hypot(*np.diff(P[:,:2],axis=0).T))]); L=s[-1]*np.clip(u,0,1)
    i=min(np.searchsorted(s,L),len(P)-1); i=max(i,1); f=(L-s[i-1])/max(s[i]-s[i-1],1e-9); return np.vstack([P[:i],P[i-1]*(1-f)+P[i]*f])
def dense(P,n=60):
    P=np.asarray(P,float); return np.vstack([P[i]*(1-u)+P[i+1]*u for i in range(len(P)-1) for u in np.linspace(0,1,n,endpoint=i==len(P)-2)])
def arrows(img,X,Y,ang,L,col,a,w=2.0):
    "arrows with tail at X,Y ; ang measured from +x, y up"
    X,Y,ang=[np.atleast_1d(np.asarray(v,float)) for v in(X,Y,ang)]; n=max(len(X),len(Y),len(ang)); X,Y,ang=[np.broadcast_to(v,(n,)) for v in(X,Y,ang)]; L=np.broadcast_to(L,(n,)).astype(float); a=np.broadcast_to(a,(n,)); C=np.broadcast_to(np.asarray(col,float),(n,3))*a[:,None]
    dx,dy=np.cos(ang)*L,-np.sin(ang)*L; A=np.stack([X,Y],1); B=A+np.stack([dx,dy],1); ww=np.full(n,float(w)); h=np.minimum(.34*L,14.)
    H=[np.stack([B[:,0]-h*np.cos(ang+s),B[:,1]+h*np.sin(ang+s)],1) for s in(-.5,.5)]
    for p,q in((A,B),(H[0],B),(H[1],B)): segs(img,p,q,ww,C); 
    segs(img,A,B,ww*4,C*.07); return B
def sky_dusk(w,h,hy,seed=3,k=1.0,warm=1.0):
    y=np.linspace(0,1,h)[:,None]*np.ones((1,w)); e=np.clip((hy-y*h)/hy,0,1)[...,None]; x=np.linspace(-1,1,w)[None,:,None]*np.ones((h,1,1))
    c=np.array([.016,.032,.085])*1.0+np.array([.05,.075,.15])*np.exp(-e*2.6)+np.array([.62,.24,.085])*warm*np.exp(-e*6.5)*np.exp(-((x-.08)/.75)**2)+np.array([.9,.42,.12])*warm*np.exp(-e*17)*np.exp(-((x-.08)/.45)**2)
    n=noise_tex(1024,2.9,seed,512); n=cv2.resize(n,(w,int(h*3)))[:h]; cl=np.clip(n*.5+.05,0,1)[...,None]*np.exp(-((e-.33)/.24)**2)
    c=c+cl*(np.array([.30,.11,.08])*np.exp(-e*2.2)+np.array([.012,.018,.035]))*.8*warm
    r=np.random.default_rng(seed); st=np.zeros((h,w,3)); N=420; yy=(r.random(N)**1.3*hy*.8).astype(int); xx=(r.random(N)*w).astype(int); st[yy,xx]=(r.pareto(1.6,N)*.10+.05).clip(0,1.6)[:,None]*np.array([.85,.92,1.1]); st=cv2.GaussianBlur(st,(0,0),.8)*4
    return ((c+st*np.clip(e*1.6-.3,0,1))*k).astype(f32)
def load(p):
    o={}
    for q in OpenEXR.File(p,separate_channels=True).parts:
        c={k:v.pixels.astype(f32) for k,v in q.channels.items()}; g={}
        for k,v in c.items(): n,_,ch=k.rpartition('.'); g.setdefault(n,{})[ch]=v
        for n,d in g.items(): o[n or 'RGBA']=np.stack([d[x] for x in 'RGBA'],-1) if 'A' in d else list(d.values())[0]
    return o
def spec(l):  # wavelength nm -> linear rgb, CIE fit (Wyman 2013)
    g=lambda x,m,a,b:np.exp(-.5*((x-m)*np.where(x<m,a,b))**2); l=np.asarray(l,float)
    X=.362*g(l,442.,.0624,.0374)+1.056*g(l,599.8,.0264,.0323)-.065*g(l,501.1,.0490,.0382); Y=.821*g(l,568.8,.0213,.0247)+.286*g(l,530.9,.0613,.0322); Z=1.217*g(l,437.,.0845,.0278)+.681*g(l,459.,.0385,.0725)
    return np.clip(np.stack([3.2406*X-1.5372*Y-.4986*Z,-.9689*X+1.8758*Y+.0415*Z,.0557*X-.2040*Y+1.0570*Z],-1),0,None)
