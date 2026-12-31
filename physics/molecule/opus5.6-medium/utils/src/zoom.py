# continuous zoom from the cup to the molecule, and from the ice crystal back out to the window
from film import *
import film
def img(p): return cache(p,lambda:(np.asarray(Image.open(p).convert('RGB'),np.float32)/255))
def crop(im,s,w=None,h=None,cy=0.,cx=0.):  # magnify by s about the centre
    import cv2; h0,w0=im.shape[:2]; w=w or W;h=h or H; k=w0/w/s; M=np.float32([[k,0,(w0-1)/2-(w-1)/2*k+cx*w0],[0,k,(h0-1)/2-(h-1)/2*k+cy*h0]])
    a=im
    if k>1.4: a=cache(('m',id(im),round(k,1)),lambda:cv2.GaussianBlur(im,(0,0),k*.32))
    return cv2.warpAffine(a,M,(w,h),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REFLECT)
CW,FW=.273,.91     # metres across the frame for cup1 / frost1 at magnification 1
def chain(pre,divs,s):
    out=None
    for i,d in enumerate(divs):
        r=s/d
        if out is None: out=np.clip(crop(img(f'still/{pre}{d}.png'),max(r,1)),0,1); continue
        a=float(sst(1.02,1.9,r))
        if a>0: out=out*(1-a)+np.clip(crop(img(f'still/{pre}{d}.png'),max(r,1)),0,1)*a
        elif r<1: break
    return out
def steam(t,x0,y0,s,amt):  # rising wisps, screen-space, (x0,y0) = cup mouth centre in 0..1, s = cup radius in frame widths
    import cv2; w,h=480,270; N=cache('ns',lambda:[ndz(np.random.default_rng(k).normal(size=(24,24)),1) for k in range(3)])
    T=cache('nt',lambda:[cv2.resize(np.tile(gf(np.random.default_rng(k).normal(size=(64,64)),1.0,mode='wrap'),(2,2)).astype(np.float32),(1024,1024),interpolation=cv2.INTER_CUBIC) for k in range(3)])
    Y,X=np.mgrid[0:h,0:w].astype(np.float32); u=(X/w-x0)/s; v=(y0-Y/h)/s*(h/w)
    f=lambda k,a,b:cv2.remap(T[k],(np.mod(a*60,512)).astype(np.float32),(np.mod(b*60,512)).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP)
    wx=f(0,u*.8+3,v*.7-t*.42)*2.2; wy=f(1,u*.8+7,v*.7-t*.38)*1.2; n=f(2,u*1.5+wx*(.4+.5*np.clip(v,0,3)),v*.55-t*.55+wy); n2=f(1,u*2.6+wx*1.2,v*.9-t*.75+wy)
    d=np.clip(n*2.4+.12,0,1)**1.5*np.clip(.6+n2*2,.2,1.3); sp=.62+.18*np.clip(v,0,4); m=np.exp(-(u/sp)**4)*sst(-.12,.35,v)*np.exp(-np.clip(v,0,9)/1.5); a=cv2.resize((d*m).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC); return np.clip(a,0,1)[...,None]*amt*np.array([.80,.86,.95],np.float32)
def screen(a,b): return 1-(1-np.clip(a,0,1))*(1-np.clip(b,0,1))
def s_cup(t,s=1.):
    a=chain('cup',[1,4,16,64],s); r=.183*s; return screen(a,steam(t,.5,.5+.01*s,r,.50*float(1-sst(1.6,5,s)))) if s<5 else a
ZT=[(A('zoom1')-1.0,np.log10(CW/1.13)),(A('zoom1')+.6,-.72),(23.6,-4.75),(31.3,-6.75),(35.6,-8.15),(38.5,-8.52),(A('you1')-.4,-8.72)]
def width(t): return 10**float(keys(t,ZT))
def dots(t,lw,seed=0,scale=1.):  # self-similar bokeh specks: endless zoom
    import cv2; w,h=960,540; a=np.zeros((h,w),np.float32)
    base=-lw*3.3219/1.6; k0=int(np.floor(base))
    for k in range(k0-1,k0+4):
        p=base-k; sc=2**((p)*1.6)*.35; al=float(sst(-3,-1.2,p)*(1-sst(.6,1.7,p)) if True else 0)
        if al<=.01: continue
        R=np.random.default_rng(k+1000+seed); q=R.uniform(-.8,.8,(150,2)); q+=.02*np.sin(t*R.uniform(.2,.6,(150,2))+R.uniform(0,6,(150,2))); sz=R.uniform(.004,.016,150)*w*sc; br=R.uniform(.1,.6,150)
        for (x,y),z,b in zip(q,sz,br):
            X,Y=w/2+x*w*sc,h/2+y*w*sc
            if -60<X<w+60 and -60<Y<h+60 and z>.4: o=np.zeros_like(a) if 0 else None; z=min(z,46); x0,x1,y0,y1=int(X-z-2),int(X+z+3),int(Y-z-2),int(Y+z+3); x0,y0=max(0,x0),max(0,y0)
            else: continue
            if min(x1,w)<=x0 or min(y1,h)<=y0: continue
            gy,gx=np.mgrid[y0:min(y1,h),x0:min(x1,w)]; r=np.hypot(gx-X,gy-Y)/z; g=np.clip((1.06-r)*max(z*.35,1.5),0,1)*(.55+.45*r**2); a[y0:min(y1,h),x0:min(x1,w)]+=g*b*al/(1+z*.05)
    return cv2.resize(a,(W,H),interpolation=cv2.INTER_LINEAR)
def grid(): return cache('gr',lambda:np.meshgrid((np.arange(W)-W/2)/W,(np.arange(H)-H/2)/W))
def waves(t,wd):   # red, green and blue light waves crossing the frame, to scale
    X,Y=grid(); al=float(sst(1.7e-5,7e-6,-wd*0+wd) if 0 else (1-sst(np.log10(6e-6),np.log10(1.8e-5),np.log10(wd)))*sst(np.log10(1.1e-7),np.log10(4e-7),np.log10(wd)))
    if al<=0: return 0
    c,s=np.cos(.35),np.sin(.35); u=X*c+Y*s; v=-X*s+Y*c; u=u+.05*v*v+.012*np.sin(v*7+t*.6); out=[]
    for l,ph in((558e-9,-.22),(548e-9,0),(538e-9,.22)): out.append((.5+.5*np.cos(2*np.pi*(u*wd/l)-t*2.4+ph))**5)
    env=np.exp(-(v/.26)**2); return np.stack(out,-1)*env[...,None]*al*np.array([1.,.80,.50])
def micro(t,wd):
    X,Y=grid(); lw=np.log10(wd); r2=(X*X+Y*Y)[...,None]; w=float(sst(-3.4,-6.6,lw)) if False else float(1-sst(-6.9,-4.6,lw))
    warm=np.array([.50,.17,.035])*(1-1.3*r2)+.02; cold=np.array([.020,.075,.105])*(1-1.6*r2); a=np.clip(warm*(1-w)+cold*w,0,1); d=dots(t,lw)[...,None]*(np.array([1.,.62,.28])*(1-w)+np.array([.25,.6,.75])*w)*.42*float(sst(-7.6,-6.4,lw)); return screen(a,screen(d,waves(t,wd)*.85))
def zmol(t):
    use('me')
    D0=width(t)*1e10/1.658*(50/50); ts=sub(t); D=lambda x:max(width(x)*1e10/1.658,9.5); f0=480; g=lambda x:f0+(x-32)*26; w=float(sst(14,60,D(t)))
    c=ltraj(24)[0]
    def cam(x): o=ip(c,g(x)); a=.3+(x-32)*.05; return look(o+D(x)*np.array([np.cos(.5)*np.sin(a),np.sin(.5),np.cos(.5)*np.cos(a)]),o,(0,1,0),50)
    d=D(t); return lscene(t,[g(x) for x in ts],lambda i:cam(ts[i]),dict(LIQ,focus=d,aperture=.10*(1-w)+.01*w,fogDens=1/(d*1.25+8),shadowR=32+w*30),reach=float(np.clip(d*1.15+10,32,150)),bulk=True,plane=(.62,.86),clr=2.6,clamt=1-w)
def s_zoom(t):
    wd=width(t); lw=np.log10(wd); s=CW/wd
    if lw>-2.8: a=s_cup(t,s)
    if lw<=-1.85:
        b=micro(t,wd); m=float(1-sst(-2.75,-1.85,lw)); a=b if m>=1 else a*(1-m)+b*m
    q=float(1-sst(np.log10(1.3e-8),np.log10(4.2e-8),lw))
    if q>0:
        m=zmol(t).astype(np.float32)/255; a=a*(1-q)+m*q
    # the target: a tiny golden glint that never changes size
    X,Y=grid(); r=np.hypot(X,Y); g=float(sst(A('zoom1')-.4,A('zoom1')+.6,t)*(1-sst(np.log10(1.6e-8),np.log10(5e-8),-lw*0-lw-15.1) if 0 else sst(np.log10(1.5e-8),np.log10(5e-8),lw))); tw=.85+.15*np.sin(t*9)
    if g>0: a=screen(a,(np.exp(-(r/.0011)**2)+.35*np.exp(-r/.006)*tw+.10*np.exp(-r/.03))[...,None]*np.array([1.,.72,.25])*g)
    return a
OT=[(A('out1')+.1,-8.1),(A('out1')+1.6,-7.6),(B('out1')+1.3,-5.2),(A('out2')+3.2,-1.35),(A('out2')+5.6,-.12),(A('out3')+.2,np.log10(FW/1.01))]
def hexrings(t,lw):  # terraces of a growing ice face, self-similar while we pull back
    X,Y=grid(); x,y=Y,X; h=np.maximum.reduce([np.abs(x),np.abs(x*.5+y*.866),np.abs(x*.5-y*.866)])+1e-5; q=np.log2(h)+lw*3.3219; an=np.arctan2(y,x)
    f=np.mod(q*1.5,1); ed=np.exp(-np.minimum(f,1-f)/.016); sh=.5+.5*np.cos(np.floor(an/(np.pi/3)+.0)*2.1+np.floor(q*1.5)*1.7); r2=X*X+Y*Y; T=cache('icen',lambda:gf(np.random.default_rng(3).normal(size=(H*2,W*2)),14*W/1920))[H//2:H//2+H,W//2:W//2+W]; T=T/.02
    b=(np.array([.105,.20,.31])*(1-float(sst(-4.2,-2.4,lw)))+np.array([.40,.52,.66])*float(sst(-4.2,-2.4,lw)))*(1.2-1.5*r2[...,None])*(.93+.10*sh[...,None]+.22*(1-f[...,None])); fade=(1-np.exp(-(h/.05)**2))[...,None]*np.exp(-r2*2.5)[...,None]; return np.clip(b+ed[...,None]*np.array([.16,.23,.27])*fade,0,1)
def flake(t,wd):  # hero frost crystal, high resolution; diameter 9.4 cm on the pane
    import cv2
    def f():
        from scipy.ndimage import distance_transform_edt as edt
        n=1300; dd=np.fromfile('out/hero.bin',np.float32); d=dd[:n*n].reshape(n,n); ag=dd[n*n:].reshape(n,n); s=(d>=1).astype(np.float32); g=np.linspace(-1,1,2600)*n/2*.98; X,Y=np.meshgrid(g,g); y=Y*2/3**.5; x=X-y/2; co=[y+n/2,x+n/2]
        m=gf(mc(s,co,order=1),1.3); a=gf(mc(ag,co,order=1),2.); dt=gf(edt(m>.5),2.); ht=np.minimum(dt,16)/16*9; ht=gf(9*(1-(1-np.minimum(dt,16)/16)**2),2); gy,gx=np.gradient(ht); r=np.hypot(X,Y)/(n/2); l=np.clip(.86+.42*(-gx*.55-gy*.8),.45,1.35)+.10*np.cos(gf(a,9)/ag.max()*2*np.pi*11)*np.clip(dt/14,0,1)-.10*r+.05*gf(np.random.default_rng(1).normal(size=m.shape),1.2)*3
        return np.dstack([np.array([.58,.68,.80])*l[...,None],np.clip(m*1.3-.1,0,1)*.93]).astype(np.float32)
    F=cache('flk',f); full=.0960/(.86)*1.0; k=2600*.0+F.shape[0]*wd/ (full*1.0*1.0)/W; M=np.float32([[k,0,F.shape[1]/2-W/2*k],[0,k,F.shape[0]/2-H/2*k]]); a=F if k<1.4 else cache(('fb',round(k*2)),lambda:cv2.GaussianBlur(F,(0,0),k*.35)); return cv2.warpAffine(a,M,(W,H),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP,borderValue=(0,0,0,0))
def s_out(t):
    lw=float(keys(t,OT)); wd=10**lw; a=None
    if lw<-7.0: a=s_latt(t).astype(np.float32)/255
    if lw>=-7.55:
        b=hexrings(t,lw) if lw<-2.0 else None
        if lw>-2.75:
            f=flake(t,wd); X,Y=grid(); bg=np.array([.25,.33,.47])*(1.-.5*(X*X+Y*Y))[...,None]; f=bg*(1-f[...,3:])+f[...,:3]*f[...,3:]; m=float(sst(-2.75,-1.9,lw)); b=f if b is None else b*(1-m)+f*m
        if lw>-1.32:
            c=chain('frost',[1,4,16],FW/wd); m=float(sst(-1.32,-.95,lw)); b=b*(1-m)+c*m
            if lw>-.5: b=screen(b,steam(t,.5,.93*1-0.0,.083,.45*float(sst(-.5,-.1,lw))))
        if a is None: a=b
        else: m=float(sst(-7.55,-7.05,lw)); a=a*(1-m)+b*m
    return a
