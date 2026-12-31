import os as _os;_ROOT=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
import numpy as np,cv2,math,functools
from numba import njit
from PIL import Image,ImageDraw,ImageFont
cv2.setNumThreads(1)
W,H=1920,1080;A=_ROOT+'/a/';PL=__import__('os').environ.get('PL',_ROOT+'/pl/');FD=_ROOT+'/fonts/'
_b=np.load(A+'bb.npz')
def bb(T):
    c=np.array([np.interp(T,_b['T'],_b['rgb'][:,i]) for i in range(3)],np.float32);return c
BBL=np.log(_b['T']);BBR=_b['rgb'].astype(np.float32)
def bbv(T):return np.stack([np.interp(T,_b['T'],_b['rgb'][:,i]) for i in range(3)],-1).astype(np.float32)
SUNC=bb(5772);SUNC=SUNC*np.array([1.03,.985,.90],np.float32) # slightly warm display white
def clamp(x,a=0.,b=1.):return max(a,min(b,x))
def ss(a,b,x):
    u=clamp((x-a)/(b-a));return u*u*(3-2*u)
def lerp(a,b,u):return a+(b-a)*u
def lin(x,xs,ys):return float(np.interp(x,xs,ys))
@njit(cache=True,fastmath=True)
def splat(im,x,y,f,c,s):
    "gaussian point sources: flux f (n), colour c (n,3), sigma s (n)"
    h,w=im.shape[:2]
    for i in range(len(x)):
        r=int(3.2*s[i])+1;xi=int(math.floor(x[i]));yi=int(math.floor(y[i]))
        if xi<-r or yi<-r or xi>=w+r or yi>=h+r:continue
        k=-.5/(s[i]*s[i]);g=f[i]/(6.2832*s[i]*s[i])
        for v in range(max(0,yi-r),min(h,yi+r+1)):
            for u in range(max(0,xi-r),min(w,xi+r+1)):
                q=g*math.exp(k*((u+.5-x[i])**2+(v+.5-y[i])**2))
                im[v,u,0]+=q*c[i,0];im[v,u,1]+=q*c[i,1];im[v,u,2]+=q*c[i,2]
@njit(cache=True,fastmath=True)
def discs(im,cov,x,y,r,c,tex,rx,ry,ld=.70,amb=1.0):
    "sun discs given far first; drawn near first so that hidden pixels cost nothing; limb darkened; small ones by area"
    h,w=im.shape[:2];th,tw=tex.shape;acc=np.zeros((h,w,3),np.float32);cc=np.zeros((h,w),np.float32)
    for i in range(len(x)-1,-1,-1):
        R=r[i];rr=max(R,.55);a0=min(1.,(R/rr)**2)
        x0=max(0,int(x[i]-rr-1.5));x1=min(w-1,int(x[i]+rr+1.5));y0=max(0,int(y[i]-rr-1.5));y1=min(h-1,int(y[i]+rr+1.5))
        for v in range(y0,y1+1):
            dy=(v+.5-y[i])
            for u in range(x0,x1+1):
                fr=1-cc[v,u]
                if fr<.002:continue
                dx=(u+.5-x[i]);d2=dx*dx+dy*dy
                if d2>=(rr+.5)*(rr+.5):continue
                d=math.sqrt(d2);a=rr+.5-d
                if a>1:a=1.
                a*=a0*fr;q=min(1.,d/rr);mu=math.sqrt(max(0.,1-q*q));I=1-ld*(1-mu)
                if rr>7:
                    X=dx/rr;Y=dy/rr;lo=math.atan2(X,mu+1e-6)*.8+rx[i];la=math.asin(max(-1.,min(1.,Y)))*.8+ry[i]
                    tu=(lo%1.)*tw;tv=(la%1.)*th;ii=int(tu)%tw;jj=int(tv)%th;fu=tu-int(tu);fv=tv-int(tv);i2=(ii+1)%tw;j2=(jj+1)%th
                    tt=(tex[jj,ii]*(1-fu)+tex[jj,i2]*fu)*(1-fv)+(tex[j2,ii]*(1-fu)+tex[j2,i2]*fu)*fv
                    I*=1+(tt-1)*min(1.,(rr-7)/20)
                g=1-.46*(1-mu)**1.1;bl=1-.84*(1-mu)**.8
                acc[v,u,0]+=a*I*c[i,0];acc[v,u,1]+=a*I*c[i,1]*g;acc[v,u,2]+=a*I*c[i,2]*bl;cc[v,u]+=a
    for v in range(h):
        for u in range(w):
            k=1-cc[v,u];im[v,u,0]=im[v,u,0]*k+acc[v,u,0];im[v,u,1]=im[v,u,1]*k+acc[v,u,1];im[v,u,2]=im[v,u,2]*k+acc[v,u,2];cov[v,u]=cov[v,u]*k+cc[v,u]
def _nz(n,seed):
    r=np.random.default_rng(seed);f=np.fft.fftfreq(n);k=np.hypot(*np.meshgrid(f,f));return r,k
@functools.lru_cache(None)
def fbm2(n=1024,seed=1,p=1.7,lo=1/1024):
    r,k=_nz(n,seed);F=np.fft.fft2(r.standard_normal((n,n)))/np.maximum(k,lo)**p;F[0,0]=0;a=np.fft.ifft2(F).real;a-=a.mean();return (a/a.std()).astype(np.float32)
@functools.lru_cache(None)
def suntex(n=1024):
    r,k=_nz(n,5);g=np.fft.ifft2(np.fft.fft2(r.standard_normal((n,n)))*np.exp(-((k-.055)/.022)**2)).real;g/=g.std();return (1+.035*np.clip(g,-2.2,2.2)+.05*fbm2(n,9,1.5)).astype(np.float32)
def bloom(im,k=.10,big=.05,th=0.):
    s=cv2.resize(im,(W//4,H//4),interpolation=cv2.INTER_AREA)
    if th:s=np.maximum(s-th,0)
    a=cv2.GaussianBlur(s,(0,0),2.2);s2=cv2.resize(s,(W//16,H//16),interpolation=cv2.INTER_AREA);b=cv2.GaussianBlur(s2,(0,0),4.2)
    return im+k*cv2.resize(a,(W,H),interpolation=cv2.INTER_LINEAR)+big*cv2.resize(b,(W,H),interpolation=cv2.INTER_CUBIC)
def tone(x,exp=1.):
    x=np.maximum(x*exp,0);l=x.max(-1,keepdims=True);# roll-off that keeps hue, then drifts to white
    y=1-np.exp(-x*1.15);m=1-np.exp(-l*1.15);k=y*.55+.45*(x/np.maximum(l,1e-6)*m);w=np.clip((l-2.2)/12,0,1);k=k*(1-w)+w*m
    return np.clip(k,0,1)**(1/2.2)
_g=np.random.default_rng(1).standard_normal((H+64,W+64)).astype(np.float32)
def grain(y,fr,s=.007):
    r=np.random.default_rng(fr);a,b=r.integers(0,64,2);return y+(s*_g[a:a+H,b:b+W])[...,None]
# ---- text
@functools.lru_cache(None)
def font(n,s):
    p={'s':'cormorant-garamond-latin-600-normal','si':'cormorant-garamond-latin-500-italic','i':'inter-latin-500-normal','ib':'inter-latin-600-normal','il':'inter-latin-400-normal'}[n];return ImageFont.truetype(FD+p+'.ttf',s)
@functools.lru_cache(400)
def tsp(t,n,s,sp=0):
    f=font(n,s);wd=int(sum(f.getlength(ch)+sp for ch in t) if sp else f.getlength(t))+30;im=Image.new('L',(wd,int(s*1.6)),0);d=ImageDraw.Draw(im)
    if sp:
        x=15
        for ch in t:d.text((x,s*.15),ch,255,f);x+=f.getlength(ch)+sp
    else:d.text((15,s*.15),t,255,f)
    return np.asarray(im,np.float32)/255
def text(y,t,x,yy,s=34,n='i',a=1.,col=(1,1,1),an='l',sh=.55,sp=0):
    "draw on display-referred image; (x,yy) baseline-ish middle"
    if a<=.004 or not t:return y
    m=tsp(t,n,s,sp);h,w=m.shape;x0=int(round(x-(15 if an=='l' else w/2 if an=='c' else w-15)));y0=int(round(yy-h*.45))
    X0,Y0,X1,Y1=max(0,x0),max(0,y0),min(W,x0+w),min(H,y0+h)
    if X1<=X0 or Y1<=Y0:return y
    k=m[Y0-y0:Y1-y0,X0-x0:X1-x0]
    if sh:
        p=22;q=cv2.GaussianBlur(np.pad(m,p),(0,0),7);bx,by=x0-p,y0-p;a0,b0,a1,b1=max(0,bx),max(0,by),min(W,bx+w+2*p),min(H,by+h+2*p);y[b0:b1,a0:a1]*=1-(np.minimum(q[b0-by:b1-by,a0-bx:a1-bx]*1.6,1)*sh*a)[...,None]
    y[Y0:Y1,X0:X1]=y[Y0:Y1,X0:X1]*(1-(k*a)[...,None])+(k*a)[...,None]*np.array(col,np.float32);return y
def line(y,pts,col,a=1.,w=2,closed=False):
    p=np.asarray(pts,float);x0,y0=np.floor(p.min(0)).astype(int)-w-3;x1,y1=np.ceil(p.max(0)).astype(int)+w+3;x0,y0=max(0,x0),max(0,y0);x1,y1=min(W,x1),min(H,y1)
    if x1<=x0 or y1<=y0 or a<=0:return y
    m=np.zeros((y1-y0,x1-x0),np.uint8);cv2.polylines(m,[np.round((p-(x0,y0))*16).astype(np.int32)],closed,255,w,cv2.LINE_AA,4);k=(m.astype(np.float32)/255*a)[...,None];y[y0:y1,x0:x1]=y[y0:y1,x0:x1]*(1-k)+k*np.array(col,np.float32);return y
