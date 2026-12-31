import numpy as np, cv2, math, json, os
from numba import njit, prange
from PIL import Image, ImageDraw, ImageFont
W,H,FPS=1920,1080,24
cv2.setNumThreads(1)
CY=np.array([.18,.72,1.],np.float32); VI=np.array([.62,.25,1.],np.float32)
OR=np.array([1.,.48,.12],np.float32); WH=np.array([1,1,1],np.float32)
def ss(a,b,x):
    if a==b: return float(x>=a)
    u=min(1,max(0,(x-a)/(b-a))); return u*u*(3-2*u)
def lerp(a,b,u): return a+(b-a)*u
def win(t,a,b,i=.6,o=.6): return ss(a,a+i,t)*(1-ss(b-o,b,t))
def black(w=W,h=H): return np.zeros((h,w,3),np.float32)
def up(im): return cv2.resize(im,(W,H),interpolation=cv2.INTER_CUBIC).clip(0)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
VIG=(1-.42*(((xx/W-.5)*1.25)**2+((yy/H-.5)*1.1)**2)*2).clip(.2,1)[...,None]
def bloom(im,amt=.5):
    a=cv2.resize(im,(W//4,H//4),interpolation=cv2.INTER_AREA); a=np.maximum(a-.25,0)
    s=np.zeros_like(a)
    for sg,w in((3,.5),(10,.3),(34,.2)):
        if sg>5:
            b=cv2.resize(a,(W//16,H//16),interpolation=cv2.INTER_AREA); b=cv2.GaussianBlur(b,(0,0),sg/4); b=cv2.resize(b,(W//4,H//4),interpolation=cv2.INTER_LINEAR)
        else: b=cv2.GaussianBlur(a,(0,0),sg)
        s+=w*b
    return im+amt*cv2.resize(s,(W,H),interpolation=cv2.INTER_LINEAR)
def finish(im,seed,amt=.6,grain=.011):
    im=bloom(im,amt)*VIG
    x=im*.9; x=(x*(2.51*x+.03))/(x*(2.43*x+.59)+.14)
    x=np.clip(x,0,1); l=x@np.array([.25,.6,.15],np.float32); x=np.clip(l[...,None]+(x-l[...,None])*1.18,0,1)**(1/2.2)
    r=np.random.default_rng(seed); n=r.standard_normal((H//2,W//2),dtype=np.float32)
    n=cv2.resize(n,(W,H),interpolation=cv2.INTER_LINEAR)
    return x+n[...,None]*grain
_glow={}
def glow(im,x,y,r,col,a=1.,core=0.):
    """soft inverse-ish glow, r px"""
    R=int(r*4)+2; x0,x1=max(0,int(x)-R),min(im.shape[1],int(x)+R); y0,y1=max(0,int(y)-R),min(im.shape[0],int(y)+R)
    if x0>=x1 or y0>=y1: return
    Y,X=np.ogrid[y0:y1,x0:x1]; d2=((X-x)**2+(Y-y)**2)/(r*r)
    g=a*np.exp(-d2*1.2)
    if core: g=g+core*np.exp(-d2*14)
    im[y0:y1,x0:x1]+=(g.astype(np.float32)[...,None]*np.asarray(col,np.float32))
@njit(fastmath=True,cache=True)
def splats(im,xs,ys,rs,cols):
    h,w=im.shape[:2]
    for i in range(len(xs)):
        r=rs[i]; R=int(3*r)+1; x=xs[i];y=ys[i]
        if x<-R or y<-R or x>w+R or y>h+R: continue
        for v in range(max(0,int(y)-R),min(h,int(y)+R+1)):
            for u in range(max(0,int(x)-R),min(w,int(x)+R+1)):
                g=math.exp(-((u-x)**2+(v-y)**2)/(r*r))
                im[v,u,0]+=g*cols[i,0];im[v,u,1]+=g*cols[i,1];im[v,u,2]+=g*cols[i,2]
def lines(im,pts,col,a=1.,w=2,gl=8):
    m=np.zeros((H,W),np.uint8)
    cv2.polylines(m,[np.round(np.asarray(pts)*16).astype(np.int32)],False,255,w,cv2.LINE_AA,4)
    m=m.astype(np.float32)/255
    if gl:
        s=cv2.resize(m,(W//4,H//4),interpolation=cv2.INTER_AREA); s=cv2.GaussianBlur(s,(0,0),gl/4)
        m=m+cv2.resize(s,(W,H))*1.6
    im+=m[...,None]*np.asarray(col,np.float32)*a
F={}
FONTS=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','fonts','')
SHADOW=True   # soft dark halo behind small captions; render.py switches it per segment, see BUILD.md
def font(kind,s):
    k=(kind,s)
    if k not in F:
        p={'serif':FONTS+'InstrumentSerif.ttf','ital':FONTS+'InstrumentSerif-I.ttf','sans':FONTS+'Inter-Medium.otf','light':FONTS+'InterDisplay-Light.otf'}[kind]
        F[k]=ImageFont.truetype(p,s)
    return F[k]
_tc={}
def text(img,s,x,y,kind='sans',size=30,col=(1,1,1),a=1.,anchor='mm',track=0):
    """draw on finished 0..1 image"""
    if a<=.003: return
    k=(s,kind,size,track)
    if k not in _tc:
        f=font(kind,size)
        wd=int(f.getlength(s)+track*len(s))+40; ht=int(size*1.7)
        m=Image.new('L',(wd,ht)); d=ImageDraw.Draw(m)
        if track:
            cx=20
            for ch in s: d.text((cx,ht//2),ch,font=f,fill=255,anchor='lm'); cx+=f.getlength(ch)+track
        else: d.text((20,ht//2),s,font=f,fill=255,anchor='lm')
        _tc[k]=np.asarray(m,np.float32)/255
    m=_tc[k]; h,w=m.shape
    x0=int(x-(w/2 if anchor[0]=='m' else 20 if anchor[0]=='l' else w-20)); y0=int(y-h/2)
    a0,b0=max(0,-x0),max(0,-y0); a1,b1=min(w,W-x0),min(h,H-y0)
    if a0>=a1 or b0>=b1: return
    sub=m[b0:b1,a0:a1,None]*a; r=img[y0+b0:y0+b1,x0+a0:x0+a1]
    if kind=='sans' and SHADOW:
        sh=cv2.GaussianBlur(m,(0,0),7)[b0:b1,a0:a1,None]*a*1.1; r*=1-np.clip(sh,0,.75)
    r*=(1-sub); r+=sub*np.asarray(col,np.float32)
def rule(img,t,t0,n,s,d=4.6):
    a=win(t,t0,t0+d,.7,.7)
    if a<=0: return
    text(img,f'RULE {n}',W/2,H-196,'sans',22,(.55,.8,.95),a,track=6)
    text(img,s,W/2,H-134,'serif',66,(1,1,1),a)
# ---------- hydrogen volume ----------
@njit(fastmath=True,cache=True,inline='always')
def orb(x,y,z,c):
    # c real/imag coefs for 1s,2pz,3dz2,4fz3,2s  (atomic units)
    r=math.sqrt(x*x+y*y+z*z)+1e-6
    e1=math.exp(-r)*.5642
    e2=math.exp(-r*.5)
    e3=math.exp(-r/3)
    e4=math.exp(-r*.25)
    p=z*e2*.0997
    d=(3*z*z-r*r)*e3*.00284
    f=z*(5*z*z-3*r*r)*e4*.0000821
    s=(2-r)*e2*.0997
    re=c[0]*e1+c[2]*p+c[4]*d+c[6]*f+c[8]*s
    im=c[1]*e1+c[3]*p+c[5]*d+c[7]*f+c[9]*s
    return re,im
def _mknoise():
    import os
    if os.path.exists('cache/n3.npy'): return np.load('cache/n3.npy')
    n=96; r=np.random.default_rng(3); f=np.fft.fftfreq(n)*n
    K=np.sqrt(f[:,None,None]**2+f[None,:,None]**2+f[None,None,:n//2+1]**2)
    def fld(k0,p,k1): 
        F=np.fft.rfftn(r.standard_normal((n,n,n)))*np.where(K>k0,1/np.maximum(K,1)**p,0)*np.exp(-(K/k1)**2); v=np.fft.irfftn(F,s=(n,n,n)); return v/v.std()
    a=fld(1.5,2.3,26); b=fld(2.5,2.0,30)
    rid=np.exp(-np.abs(a)*2.2); w=(.30+1.55*rid**1.3)*(.75+.3*np.clip(b,-1.6,2.2))
    w=np.clip(w/w.mean(),.05,4).astype(np.float32); np.save('cache/n3.npy',w); return w
N3=_mknoise()
@njit(fastmath=True,cache=True,inline='always')
def tex(T,x,y,z):
    x=x%96.;y=y%96.;z=z%96.
    i=int(x);j=int(y);k=int(z);f=x-i;g=y-j;h=z-k
    i%=96;j%=96;k%=96;i2=(i+1)%96;j2=(j+1)%96;k2=(k+1)%96
    a=T[i,j,k]*(1-h)+T[i,j,k2]*h;b=T[i,j2,k]*(1-h)+T[i,j2,k2]*h
    c=T[i2,j,k]*(1-h)+T[i2,j,k2]*h;d=T[i2,j2,k]*(1-h)+T[i2,j2,k2]*h
    return (a*(1-g)+b*g)*(1-f)+(c*(1-g)+d*g)*f
@njit(fastmath=True,cache=True)
def volume(w,h,cam,fwd,right,upv,foc,R,N,c,scale,mode,sep,dref,seed,gain,colA,colB,shell,T,tt0,nf):
    """mode0 hydrogen superposition, mode1 antisymmetric pair along x, mode2 separate pair"""
    out=np.zeros((h,w,3),np.float32)
    for j in range(h):
        for i in range(w):
            u=(i+.5-w/2)/(w/2)/foc; v=-(j+.5-h/2)/(w/2)/foc
            dx=fwd[0]+u*right[0]+v*upv[0];dy=fwd[1]+u*right[1]+v*upv[1];dz=fwd[2]+u*right[2]+v*upv[2]
            n=1/math.sqrt(dx*dx+dy*dy+dz*dz);dx*=n;dy*=n;dz*=n
            b=cam[0]*dx+cam[1]*dy+cam[2]*dz; q=cam[0]**2+cam[1]**2+cam[2]**2-R*R
            D=b*b-q
            if D<=0: continue
            D=math.sqrt(D); t0=max(0.,-b-D); t1=-b+D
            if t1<=0: continue
            st=(t1-t0)/N
            ign=(52.9829189*((.06711056*(i+5.588*seed)+.00583715*(j+3.1*seed))%1.))%1.
            tt=t0+st*ign; r0=0.;g0=0.;b0=0.
            for k in range(N):
                x=(cam[0]+dx*tt)*scale;y=(cam[1]+dy*tt)*scale;z=(cam[2]+dz*tt)*scale
                tt+=st
                if mode==0: re,im=orb(x,y,z,c)
                else:
                    ra=math.sqrt((x+sep)**2+y*y+z*z);rb=math.sqrt((x-sep)**2+y*y+z*z)
                    A=math.exp(-ra)*.5642;B=math.exp(-rb)*.5642
                    if mode==1: re=abs(c[0]*B-c[1]*A); im=0.   # psi(r1,r) with r1 fixed: exact exchange zero
                    else: re=math.sqrt(A*A+B*B); im=0.
                d=re*re+im*im; L=d/dref
                if L<5e-5: continue
                a=math.sqrt(d)+1e-12
                ph=.5+.5*re/a
                body=.44*L**.62/(1+.25*L**.62)*L/(L+.012)
                hot=L/(L+1.6)
                sh=0.
                wr=(cam[0]+dx*(tt-st))**2+(cam[1]+dy*(tt-st))**2+(cam[2]+dz*(tt-st))**2; wr=1-wr/(R*R); wr=max(0.,wr); wr=1-(1-wr)**4 if wr<1 else 1.
                e=(body+sh)*st*gain*wr
                m=(ph*ph*(3-2*ph))*.7+.3*min(1.,L*1.5)-.35*max(0.,1-L*4)*ph
                r0+=e*(colB[0]+(colA[0]-colB[0])*m+hot*.5);g0+=e*(colB[1]+(colA[1]-colB[1])*m+hot*.42);b0+=e*(colB[2]+(colA[2]-colB[2])*m+hot*.1)
            out[j,i,0]=r0;out[j,i,1]=g0;out[j,i,2]=b0
    return out
def camera(dist,az,el,foc=1.9):
    c=np.array([dist*math.cos(el)*math.sin(az),-dist*math.cos(el)*math.cos(az),dist*math.sin(el)])
    f=-c/np.linalg.norm(c); r=np.cross(f,[0,0,1.]); r/=np.linalg.norm(r); u=np.cross(r,f)
    return c,f,r,u,foc
def proj(P,cam):
    c,f,r,u,foc=cam; d=np.asarray(P,float)-c; z=d@f
    zz=np.where(z>1e-3,z,1e-3)
    return W/2+(d@r)/zz*foc*W/2, H/2-(d@u)/zz*foc*W/2, z
def cloud(cam,coef=(1,),phase=(0,),R=6.,scale=1.,dref=.06,gain=.32,mode=0,sep=0.,seed=0,N=64,colA=CY,colB=VI,shell=1.,tm=None,nf=10.,res=(960,540)):
    c=np.zeros(10)
    for i,(a,p) in enumerate(zip(coef,phase)): c[2*i]=a*math.cos(p);c[2*i+1]=a*math.sin(p)
    if mode==1: c[0],c[1]=coef
    o=volume(res[0],res[1],cam[0],cam[1],cam[2],cam[3],cam[4],R,N,c,scale,mode,sep,dref,seed%16,gain*1.25,colA.astype(np.float64),colB.astype(np.float64),shell,N3,(seed/24. if tm is None else tm)*.25%40,nf)
    return up(cv2.GaussianBlur(o,(0,0),.7))
_r=np.random.default_rng(4); DUST=_r.uniform(-1,1,(900,3)); DS=_r.uniform(.3,1,900)
def dust(im,cam,t,size=14.,a=.22,col=(.35,.55,.8)):
    P=((DUST+np.array([.004,.003,.005])*t+1)%2-1)*size
    x,y,z=proj(P,cam); ok=z>.4
    b=a*DS[ok]*np.clip(z[ok]/3,0,1)*(1-ss(0,1,0))
    splats(im,x[ok].astype(np.float32),y[ok].astype(np.float32),np.clip(9/z[ok],1.1,7).astype(np.float32),(b[:,None]*np.asarray(col)/np.clip(9/z[ok],1,4)[:,None]).astype(np.float32))
def proton(im,cam,a=1.,r=.10,P=(0,0,0)):
    x,y,z=proj(np.array([P]),cam)
    if z[0]<=.05: return
    s=r/z[0]*cam[4]*W/2
    glow(im,x[0],y[0],max(2,s),OR,1.1*a,2.2*a); glow(im,x[0],y[0],max(4,s*3.2),OR,.16*a)
# fixed sample points; brightness = |psi|^2 / (density of the sample points), so light is exactly proportional to |psi|^2
def _pts(shape,th,n,seed):
    r=np.random.default_rng(seed); R=r.gamma(shape,th,n); d=r.normal(size=(n,3)); d/=np.linalg.norm(d,axis=1)[:,None]; return d*R[:,None]
def _pdf(P,shape,th):
    R=np.linalg.norm(P,axis=-1)+1e-9; return R**(shape-1)*np.exp(-R/th)/(math.gamma(shape)*th**shape)/(4*np.pi*R*R)
S1=_pts(3,.5,7000,31); S2=_pts(5,1.,7000,32); S3=_pts(7,1.5,7000,33); S4=_pts(9,2.,7000,34)
def psi(P,co):
    x,y,z=P.T; r=np.sqrt((P**2).sum(1)); c=list(co)+[0]*(4-len(co))
    return c[0]*np.exp(-r)*.5642+c[1]*z*np.exp(-r/2)*.0997+c[2]*(3*z*z-r*r)*np.exp(-r/3)*.00284+c[3]*z*(5*z*z-3*r*r)*np.exp(-r/4)*.0000821
def specks(im,cam,P,w,col,a=1.,size=1.15):
    x,y,z=proj(P,cam); ok=(z>.3)&(w>.02); k=np.clip(9/z,.5,1.6); w=np.clip(w,0,4)
    splats(im,x[ok].astype(np.float32),y[ok].astype(np.float32),np.clip(size*k[ok],.95,2.4).astype(np.float32),(np.broadcast_to(col,(len(P),3))[ok]*(w*k*a)[ok][:,None]).astype(np.float32))
CUES=json.load(open('vo/cues.json')); Q=CUES['cues']
