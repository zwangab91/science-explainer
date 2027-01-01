import numpy as np,skia,cv2
from numba import njit
from core import *
_F={}
def font(n,s):
    if n not in _F:_F[n]=skia.Typeface.MakeFromFile(f'fonts/{n}.ttf')
    f=skia.Font(_F[n],s);f.setSubpixel(True);f.setEdging(skia.Font.Edging.kAntiAlias);return f
class HUD:
    """skia overlay in 1920x1080 design units, composited in linear light"""
    def __init__(s,W,H):
        s.k=W/1920;s.a=np.zeros((H,W,4),np.uint8);s.sf=skia.Surface(s.a,skia.kRGBA_8888_ColorType,skia.kPremul_AlphaType);s.c=s.sf.getCanvas();s.c.scale(s.k,s.k)
    def text(s,t,x,y,size=34,f='inter500',col=(1,1,1),a=1.,al='c',track=0):
        if a<=.004:return
        F=font(f,size);p=skia.Paint(AntiAlias=True,Color4f=skia.Color4f(*col,float(a)))
        w=F.measureText(t)+track*(len(t)-1);x-={'l':0,'c':w/2,'r':w}[al]
        if track:
            for ch in t: s.c.drawString(ch,x,y,F,p);x+=F.measureText(ch)+track
        else: s.c.drawString(t,x,y,F,p)
    def line(s,x0,y0,x1,y1,w=2,col=(1,1,1),a=1.):
        s.c.drawLine(x0,y0,x1,y1,skia.Paint(AntiAlias=True,Color4f=skia.Color4f(*col,float(a)),StrokeWidth=w,Style=skia.Paint.kStroke_Style,StrokeCap=skia.Paint.kRound_Cap))
    def path(s,pts,w=2,col=(1,1,1),a=1.,fill=False,close=False):
        p=skia.Path();p.moveTo(*map(float,pts[0]))
        for q in pts[1:]:p.lineTo(float(q[0]),float(q[1]))
        if close:p.close()
        s.c.drawPath(p,skia.Paint(AntiAlias=True,Color4f=skia.Color4f(*col,float(a)),StrokeWidth=w,Style=skia.Paint.kFill_Style if fill else skia.Paint.kStroke_Style,StrokeJoin=skia.Paint.kRound_Join))
    def arrow(s,x0,y0,x1,y1,w=4,col=(1,1,1),a=1.,hd=14):
        s.line(x0,y0,x1,y1,w,col,a);d=np.array([x1-x0,y1-y0],float);d/=np.linalg.norm(d)+1e-9;n=np.array([-d[1],d[0]]);e=np.array([x1,y1])+d*hd*.5
        s.path([e,e-d*hd*1.3+n*hd*.7,e-d*hd*1.3-n*hd*.7],1,col,a,True,True)
    def rrect(s,x,y,w,h,r,col=(1,1,1),a=1.,stroke=0):
        s.c.drawRoundRect(skia.Rect.MakeXYWH(x,y,w,h),r,r,skia.Paint(AntiAlias=True,Color4f=skia.Color4f(*col,float(a)),StrokeWidth=stroke,Style=skia.Paint.kStroke_Style if stroke else skia.Paint.kFill_Style))
    def circ(s,x,y,r,col=(1,1,1),a=1.,stroke=0):
        s.c.drawCircle(x,y,r,skia.Paint(AntiAlias=True,Color4f=skia.Color4f(*col,float(a)),StrokeWidth=stroke,Style=skia.Paint.kStroke_Style if stroke else skia.Paint.kFill_Style))
    def ell(s,x,y,rx,ry,col,a=1.,stroke=0):
        s.c.drawOval(skia.Rect.MakeLTRB(x-rx,y-ry,x+rx,y+ry),skia.Paint(AntiAlias=True,Color4f=skia.Color4f(*col,float(a)),StrokeWidth=stroke,Style=skia.Paint.kStroke_Style if stroke else skia.Paint.kFill_Style))
    def bead(s,x,y,r,col=(.35,.8,1),a=1.,spin=0,spa=1.):
        c=lambda v,al:skia.Color4f(*[min(1,q) for q in v],float(al)).toColor()
        g=skia.GradientShader.MakeRadial((x,y),r*2.6,[c(col,.38*a),c(col,.10*a),c(col,0)],[.3,.6,1.]);s.c.drawCircle(x,y,r*2.6,skia.Paint(AntiAlias=True,Shader=g))
        hi=tuple(.35*q+.65 for q in col);lo=tuple(.45*q for q in col)
        g=skia.GradientShader.MakeRadial((x-r*.35,y-r*.4),r*1.5,[c(hi,a),c(col,a),c(lo,a)],[0,.45,1.]);s.c.drawCircle(x,y,r,skia.Paint(AntiAlias=True,Shader=g))
        if spin and spa>0: s.arrow(x,y+spin*r*.5,x,y-spin*r*.42,max(1.5,r*.17),(0.02,.05,.1),.9*a*spa,r*.42)
    def over(s,im,gain=1.35):
        s.sf.flushAndSubmit() if hasattr(s.sf,'flushAndSubmit') else None
        a=s.a.astype(np.float32)/255;r=a[...,:3]
        al=a[...,3:];c=r/np.maximum(al,1e-4);return im*(1-al)+(c**2.2*gain)*al
@njit(cache=True,fastmath=True)
def radial(im,cx,cy,k,B0,dl,T,col,amp):
    """add sum_n col[n]*T[n](b) with b=dist/k (k px per unit), T on a log grid"""
    H,W,_=im.shape;n=T.shape[1]
    for y in range(H):
        for x in range(W):
            b=np.sqrt((x+.5-cx)**2+(y+.5-cy)**2)/k;u=(np.log(max(b,1e-9))-B0)/dl
            if u>=n-1: continue
            if u<0:u=0.
            i=int(u);f=u-i
            for m in range(T.shape[0]):
                v=(T[m,i]*(1-f)+T[m,i+1]*f)*amp
                im[y,x,0]+=v*col[m,0];im[y,x,1]+=v*col[m,1];im[y,x,2]+=v*col[m,2]
@njit(cache=True,fastmath=True)
def splat_b(im,X,Y,R,C):
    H,W,_=im.shape
    for i in range(len(X)):
        r=max(R[i],.6);q=int(r*(3.7 if r>8 else 2.5))+1;x0=int(X[i]);y0=int(Y[i]);g=1/(2*r*r)
        if x0<-q or y0<-q or x0>W+q or y0>H+q: continue
        for y in range(max(0,y0-q),min(H,y0+q+1)):
            for x in range(max(0,x0-q),min(W,x0+q+1)):
                w=max(0.,np.exp(-((x+.5-X[i])**2+(y+.5-Y[i])**2)*g)-(.0011 if r>8 else 0.))
                im[y,x,0]+=w*C[i,0];im[y,x,1]+=w*C[i,1];im[y,x,2]+=w*C[i,2]
@njit(cache=True,fastmath=True)
def splat_a(im,X,Y,R,C):
    H,W,_=im.shape
    for i in range(len(X)):
        r=max(R[i],.6);q=int(r*2.5)+1;x0=int(X[i]);y0=int(Y[i]);g=1/(2*r*r)
        if x0<-q or y0<-q or x0>W+q or y0>H+q: continue
        for y in range(max(0,y0-q),min(H,y0+q+1)):
            for x in range(max(0,x0-q),min(W,x0+q+1)):
                w=np.exp(-((x+.5-X[i])**2+(y+.5-Y[i])**2)*g)
                im[y,x,0]+=w*C[i,0];im[y,x,1]+=w*C[i,1];im[y,x,2]+=w*C[i,2]
EARLY=False   # set by scenes.frame
def splat(im,X,Y,R,C):
    """soft round dots. The glow's outer edge was improved while the film was being drawn; pieces finished before
    that were kept, so the film contains both versions (splat_a = earlier, splat_b = later)"""
    (splat_a if EARLY else splat_b)(im,X,Y,R,C)
@njit(cache=True,fastmath=True)
def sprites(im,X,Y,K,A,B0,dl,T,col,bmax):
    H,W,_=im.shape;n=T.shape[1]
    for i in range(len(X)):
        R=K[i]*bmax
        for y in range(max(0,int(Y[i]-R)),min(H,int(Y[i]+R)+1)):
            for x in range(max(0,int(X[i]-R)),min(W,int(X[i]+R)+1)):
                b=np.sqrt((x+.5-X[i])**2+(y+.5-Y[i])**2)/K[i]
                if b>bmax: continue
                u=max((np.log(max(b,1e-9))-B0)/dl,0.);j=min(int(u),n-2);f=u-j;ed=min(1.,(bmax-b)/bmax*4)*A[i]
                q0=q1=q2=0.
                for m in range(T.shape[0]):
                    v=(T[m,j]*(1-f)+T[m,j+1]*f)*ed
                    q0+=v*col[m,0];q1+=v*col[m,1];q2+=v*col[m,2]
                al=(1-np.exp(-3.5*(q0+q1+q2)))*.9
                im[y,x,0]=im[y,x,0]*(1-al)+q0;im[y,x,1]=im[y,x,1]*(1-al)+q1;im[y,x,2]=im[y,x,2]*(1-al)+q2
def h01(a):
    a=np.asarray(a,np.uint64);a=(a^(a>>np.uint64(30)))*np.uint64(0xbf58476d1ce4e5b9);a=(a^(a>>np.uint64(27)))*np.uint64(0x94d049bb133111eb);a=a^(a>>np.uint64(31));return (a>>np.uint64(11)).astype(float)/2**53
D=np.load('atoms.npz');BL=np.log(D['B']);B0,DL=BL[0],BL[1]-BL[0]
AI=D['I'].astype(np.float64);AQ=D['q'];AC=D['cnt'];TOP=D['top'];OI=D['offI'];OQ=D['offq'];OR=D['offr']
LC=np.array([[1.,.56,.16],[.16,.66,1.],[.72,.30,1.],[.14,.95,.55],[1.,.26,.38],[1.,.56,.12]])
def bg(W,H,t,a=1.):
    y,x=np.mgrid[-1:1:H*1j,-1.78:1.78:W*1j].astype(np.float32);r=np.exp(-(x*x+y*y*1.4)*.7)
    im=np.empty((H,W,3),np.float32)
    for i,(p,q) in enumerate(((.0035,.007),(.005,.013),(.010,.030))): im[...,i]=(p+q*r)*a
    n=90;i=np.arange(n);s=h01(i*7+11);X=((h01(i*7+1)+t*.004*(s-.5))%1)*W;Y=((h01(i*7+2)+t*.003*(s+.3))%1)*H
    R=(2+16*h01(i*7+3)**2)*W/1920;C=np.array([.25,.45,.9])[None]*(.10/(1+R[:,None]*1920/W*.55)*(0.5+.5*np.sin(t*.5+s[:,None]*40)))*a*.55
    splat(im,X,Y,R,C);return im
def dust(im,t,cx,cy,k,Q,cnt,cols,n=2200,amp=1.,rot=0.,seed=0):
    """points drawn from the computed electron density, each living about 1.5 s"""
    s=im.shape[1]/1920;tot=cnt.sum()
    if tot<=0 or amp<=0:return
    i=np.arange(n);ph=t/1.6+h01(i*13+5+seed);c=np.floor(ph);f=ph-c;key=(i*1000003+c.astype(int)*7919+seed*31+17)
    p=(cnt**.5)/(cnt**.5).sum();L=np.searchsorted(np.cumsum(p),h01(key*5+1)).clip(0,len(cnt)-1)
    u=h01(key*5+2)*255;j=u.astype(int).clip(0,254);r=Q[L,j]*(1-u+j)+Q[L,j+1]*(u-j);z=h01(key*5+3)*2-1;a=2*np.pi*h01(key*5+4);q=np.sqrt(1-z*z)
    X,Y,Z=r*q*np.cos(a),r*q*np.sin(a),r*z;m=1+.12*Z/ (r.max()+1e-9)
    w=np.sin(np.pi*f)**2;R=(1.2+1.1*h01(i*3+9))*s;C=cols[L]*(w*amp*.9)[:,None]+(w*amp*.25)[:,None]
    splat(im,cx+X*k*m,cy+Y*k*m,R,C)
def cloud(im,t,cx,cy,k,Z,off=False,amp=1.,layers=None,n=2200,dusta=1.):
    """Z may be fractional: blends neighbouring atoms"""
    s=im.shape[1]/1920;cx,cy,k=cx*s,cy*s,k*s
    if off:
        radial(im,cx,cy,k,B0,DL,OI[Z-1][None]*1.,LC[:1],.16*amp);dust(im,t,cx,cy,k,OQ[Z-1][None],np.array([Z*1.]),LC[:1],n,amp*dusta);return
    z=int(Z);f=Z-z;T=AI[z-1]*(1-f)+(AI[min(z,85)]*f if f else 0);cn=AC[z-1]*(1-f)+(AC[min(z,85)]*f if f else 0)
    w=np.ones(6) if layers is None else np.asarray(layers,float)
    w=w*np.minimum(1,.45+.55*cn/2)*(cn>0)
    radial(im,cx,cy,k,B0,DL,T*w[:,None],LC,.13*amp);Q=AQ[z-1] if f<.5 else AQ[min(z,85)];dust(im,t,cx,cy,k,Q,(AC[z-1] if f<.5 else AC[min(z,85)])*(w>0.02),LC,n,amp*dusta)
def nucleus(im,cx,cy,r,a=1.):
    s=im.shape[1]/1920;splat(im,np.array([cx,cx])*s,np.array([cy,cy])*s,np.array([r,r*3.2])*s,np.array([[5.,2.6,1.2],[.5,.16,.05]])*a)
