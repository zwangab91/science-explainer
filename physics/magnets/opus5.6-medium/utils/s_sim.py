from gfx import *
import os
from PIL import Image
TC=2/np.log(1+2**.5)
G=np.array((1.0,.47,.075))*1.0;Bc=np.array((.010,.075,.60))
from scipy.ndimage import gaussian_filter
def lin(m,g=1.):
    """m in 0..1 -> linear colour, dark seam in between"""
    m=m[...,None];c=Bc*(1-m)+G*m;return (c*(1-.45*4*m*(1-m))*g).astype('f4')
def relief(im,m,s1=3.,amt=2.6):
    q=m[::2,::2];a=gaussian_filter(q,s1/2,mode='nearest');b_=gaussian_filter(q,s1*2.2,mode='nearest')
    gy_,gx_=np.gradient(a);g2y,g2x=np.gradient(b_)
    L=-(gx_*.75+gy_*.66)*-1.*s1*.5*amt-(-(g2x*.75+g2y*.66))*-1*0+(g2x*.75+g2y*.66)*s1*2.2*amt*.5
    ao=np.clip(b_-a,0,1)*.9
    f=np.clip(1+L,.25,2.4)*(1-ao*.75)
    f=np.kron(f,np.ones((2,2),'f4'));return im*f[...,None].astype('f4')
_c={}
def load(n):
    if n not in _c:_c[n]=dict(np.load(f'sim/{n}.npz'))
    return _c[n]
SEED=os.environ.get('COOL','2')
yy,xx=np.mgrid[0:H,0:W]
def cells(a,k,gap=.62):
    """upscale kxk px per cell with fine seams"""
    m=np.kron(a,np.ones((k,k),'f4'));p=np.ones(k,'f4');p[-1]=gap;s=np.minimum.outer(p,p)
    return m,np.tile(s,a.shape)
def zoomimg(m,s,z,cx=.5,cy=.5):
    if abs(z-1)<1e-3:return m,s
    w=W/z;h=H/z;x=cx*(W-w);y=cy*(H-h)
    f=lambda q:np.asarray(Image.fromarray(q).resize((W,H),Image.BICUBIC,box=(x,y,x+w,y+h)))
    return f(m),f(s)
ov=Ov()
def thermo(x,y,h,v,al,col=None,mark=None):
    """vertical thermometer, v 0..1"""
    c=col or tuple(np.array((.35,.62,1.))*(1-v)+np.array((1.,.36,.12))*v)
    ov.rrect(x-26,y-26,52,h+92,26,(.01,.015,.03),.72*al);ov.rrect(x-8,y,16,h,8,(.25,.30,.42),.8*al)
    hh=max(8,h*v);ov.rrect(x-8,y+h-hh,16,hh+20,8,c,al);ov.dot(x,y+h+32,20,c,al)
    if mark is not None:ov.line([(x+14,y+h-h*mark),(x+34,y+h-h*mark)],3,UIW,al)
def cool(t):
    d=load('cool'+SEED);tw=float(np.interp(t,[82.9,95.4,111,114],[82.9,95.4,107.2,109]));q=np.clip(tw*24-d['f0'],0,len(d['o'])-2);i=int(q);q-=i;a=(d['o'][i]*(1-q)+d['o'][i+1]*q).astype('f4')/255;T=float(d['T'][i])
    m,s=cells(a,3);z=1.0+1.6*(1-smooth((t-83.6)/3.4))+.05*smooth((t-100)/12)
    m,s=zoomimg(m,s,z);im=relief(lin(m,s[...,None]),m)*.62
    ov.clear();f=win(t,85,112.4,.6)
    if f>0:
        thermo(120,300,420,np.clip((min(T,5)-1.2)/3.8,.04,1),f)
        ov.rrect(60,890,330,124,18,(.01,.015,.03),.74*f)
        up=a.mean();ov.text(90,940,'UP',26,UIG,f,0,track=3);ov.text(360,940,f'{up*100:.0f}%',34,UIG,f,1)
        ov.text(90,988,'DOWN',26,UIB,f,0,track=3);ov.text(360,988,f'{100-round(up*100):.0f}%',34,UIB,f,1)
    return post_np(im,bloom=.09,expo=1.0,vig=.8,grain=.012,ov=ov.done(),seed=int(t*24))
# ---- cliff
Tg=np.linspace(.0,3.2,900);ME=np.where(Tg<TC,np.clip(1-np.sinh(2/np.maximum(Tg,.05))**-4.,0,1)**.125,0)
X0,X1,Y0,Y1=1130,1820,830,300
gx=lambda T:X0+(X1-X0)*(T-1.)/(2.2);gy=lambda m:Y0+(Y1-Y0)*m
def bgnd():
    r=np.hypot((xx-560)/900,(yy-540)/700);return (np.exp(-r*r)[...,None]*np.array((.012,.018,.04))+np.array((.003,.0045,.010))).astype('f4')
BG=bgnd()
def panel(im,a,x,y,k,g=.62):
    m,s=cells(a,k);im[y:y+m.shape[0],x:x+m.shape[1]]=relief(lin(m,s[...,None]),m,2.6,2.2)*g
def cliff(t):
    d=load('heat');i=int(np.clip(round(t*24)-d['f0'],0,len(d['o'])-1));T=float(d['T'][i]);im=BG.copy();ov.clear()
    sp=smooth((t-126.3)/.8) # move to side-by-side
    f=win(t,112.9,126.8,.6)
    if sp<1:
        k=2;pa=d['o'][i].astype('f4')/255;panel(im,pa,110,90,2);im*=1-sp
    if f>0:
        ov.line([(X0,Y1-20),(X0,Y0),(X1+20,Y0)],3,UID,.8*f)
        ov.text(X0,Y1-56,'AGREEMENT',26,UIW,f,0,track=4);ov.text(X1+20,Y0+58,'TEMPERATURE',26,UIW,f,1,track=4)
        ov.text(110,1040,'Simulation: flat Ising model, 202,500 atoms',26,UID,f,0)
        ov.text(X0-18,Y1+10,'100%',24,UID,f,1);ov.text(X0-18,Y0+8,'0',24,UID,f,1)
        g=win(t,117.4,122.3,.7)*f
        if g>0:
            q=smooth((t-117.6)/1.6);P=[(gx(1+2.2*u),gy(.985*(1-u)**1.05)) for u in np.linspace(0,q,60)]
            ov.line(P,3,UID,.85*g,[4,13])
            if q>.5:ov.text(gx(2.15),gy(.60),'what you might expect',28,UID,g*smooth((q-.5)*3),0)
        Ts=d['T'][:i+1];ms=np.abs(d['m'][:i+1]);k=Ts>=1.0
        kk=np.convolve(np.pad(ms,2,'edge'),np.ones(5)/5,'valid')
        P=[(gx(a),gy(b_)) for a,b_ in zip(Ts,kk)][::1]
        for w,al in((16,.10),(8,.22),(4.5,1)):
            if len(P)>1:ov.line(P,w,UIG,al*f)
        x,y=P[-1];ov.dot(x,y,20,UIG,.25*f);ov.dot(x,y,9,(1,.95,.85),f)
        g=smooth((t-124.0)/.6)*f
        if g>0:ov.line([(gx(TC),Y0),(gx(TC),Y1)],2,(1,.45,.3),.7*g,[8,10]);ov.text(gx(TC)+16,Y1+4,'critical temperature',28,(1,.55,.40),g,0)
    if sp>0:
        D=load('pair');j=int(np.clip((t-126)*24,0,199));e=smooth((t-127.0)/.8);q=win(t,126.9,134.4,.6)
        for key,x,lab,c in(('a',110,'3% cooler',UIB),('b',990,'3% warmer',(1,.52,.32))):
            pa=D[key][j][:400,:410].astype('f4')/255;z=np.zeros_like(im);panel(z,pa,x,80,2,.62*e);im=im+z
            ov.text(x+410,960,lab,44,c,q,.5)
    return post_np(im,bloom=.08,expo=1.0,vig=.5,grain=.012,ov=ov.done(),seed=int(t*24))
# ---- critical zoom
_cr={}
def crit(t):
    if not _cr:
        s=np.load('sim/crit_b.npy' if os.path.exists('sim/crit_b.npy') else 'sim/crit.npy').astype('f4')*.5+.5;_cr[0]=s;c=s
        for l in(1,2,3,4):c=c.reshape(c.shape[0]//2,2,c.shape[1]//2,2).mean((1,3));_cr[l]=c
    # cells across the view: 320 -> 1280 -> 5120
    e1=smooth((t-169.3)/2.1);e2=smooth((t-172.2)/2.2);dr=smooth((t-157.6)/11)
    n=320*(1.12-.12*dr)*4**(e1+e2);n=min(n,5120)
    CX,CY=CRC;cx=CX*(1-smooth((e1+e2-1.0)))+2560*smooth(e1+e2-1.0);cy=CY*(1-smooth(e1+e2-1.0))+1440*smooth(e1+e2-1.0)
    h=n*9/16;cx=np.clip(cx,n/2,5120-n/2);cy=np.clip(cy,h/2,2880-h/2)
    ppc=1920/n;l=0
    while ppc*2**l<1. and l<4:l+=1
    def samp(l):
        a=_cr[l];q=2**l;B=((cx-n/2)/q,(cy-h/2)/q,(cx+n/2)/q,(cy+h/2)/q)
        # crop for speed
        x0,y0=int(max(0,B[0]-3)),int(max(0,B[1]-3));x1,y1=int(min(a.shape[1],B[2]+4)),int(min(a.shape[0],B[3]+4))
        return np.asarray(Image.fromarray(a[y0:y1,x0:x1]).resize((W,H),Image.BOX if ppc*q>=2.5 else Image.BILINEAR,box=(max(0,B[0]-x0),max(0,B[1]-y0),min(x1-x0,B[2]-x0),min(y1-y0,B[3]-y0))))
    m=samp(0)
    k=np.clip(np.log2(max(1.,1.6/ppc)),0,3) # sub-pixel cells: majority contrast, as in block-spin coarse graining
    if k>0:m=.5+.5*np.tanh((m-.5)*2*(1+k*.55))/np.tanh(1+k*.55)
    im=lin(m)
    if ppc>=3:
        fx=((np.arange(W)/W*n+cx-n/2)%1);fy=((np.arange(H)/H*h+cy-h/2)%1);g=.14*smooth((ppc-3)/2)
        im=im*(1-g*(np.maximum((fx>1-1.2/ppc)[None,:],(fy>1-1.2/ppc)[:,None])[...,None]))
    im=relief(im,m,4.)*.62;ov.clear()
    f=win(t,162.2,182.0,.7)
    # frames marking the previous view
    for st,nn,cc in((169.3,320,(CX,CY)),(172.2,1280,None)):
        al=smooth((t-st-.15)/.3)*(1-smooth((t-st-3.4)/.8)) if t>st else 0
        if al>0:
            c0=cc or (np.clip(CX,640,4480),np.clip(CY,360,2520));w=nn*ppc;hh=w*9/16
            x=(c0[0]-cx+n/2)*ppc-w/2;y=(c0[1]-cy+h/2)*ppc-hh/2;ov.rrect(x,y,w,hh,8,(1,1,1),.9*al,4)
    if f>0:
        cnt=n*h;s='15 million atoms' if cnt>1.4e7 else f'{int(round(cnt,-3)):,} atoms' if cnt<1e6 else f'{cnt/1e6:.1f} million atoms'
        ov.rrect(W-560,H-140,480,76,20,(.01,.015,.03),.78*f);ov.text(W-320,H-90,s,38,UIW,f,.5)
    return post_np(im,bloom=.09,expo=1.0,vig=.8,grain=.012,ov=ov.done(),seed=int(t*24))
CRC=(2560,1440)
if os.path.exists('sim/crc.txt'):CRC=tuple(map(int,open('sim/crc.txt').read().split()))
def fullheat(t,th):
    d=load('heat');i=int(np.clip(round(th*24)-d['f0'],0,len(d['o'])-1));a=d['o'][i][110:326,30:414].astype('f4')/255
    m,s=cells(a,5,.7);im=relief(lin(m,s[...,None]),m,3.5)*.62;ov.clear();T=float(d['T'][i]);f=smooth((t-217.7)/.5)
    thermo(120,300,420,np.clip((T-1.)/2.1,.04,1),f)
    return post_np(im,bloom=.09,expo=1.0,vig=.8,grain=.012,ov=ov.done(),seed=int(t*24))
