import numpy as np,ctypes as ct,json,gzip,os
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from functools import lru_cache
W,H=1920,1080;FPS=24
L=ct.CDLL(os.path.join(os.path.dirname(os.path.abspath(__file__)),'vr.so'));f4=np.float32
def fp(a): return None if a is None else a.ctypes.data_as(ct.c_void_p)
def F_(*a): return np.array(a,f4)
i_,f_=ct.c_int,ct.c_float
@lru_cache(4)
def vol(f):
    b=gzip.open(f).read();h=np.frombuffer(b[:12],'i4');return (np.frombuffer(b[12:],'u1').reshape(h[2],h[1],h[0]).astype(f4)/255)**2
def glass(v,cam,w,h,spp=1,seed=0,sig=1.,tea=(.0036,.0125,.029),stream=0.,sx=0.,sy=0.,srr=2.5,rod=None,tp=0.):
    o=np.empty((h,w,3),f4);n=v.shape if v is not None else(1,1,1);r=rod or (0,0,0);p=F_(1.,sig,*tea,stream,sx,sy,srr,1. if rod else 0.,*r,tp)
    L.glass(fp(v),i_(n[2]),i_(n[0]),fp(F_(*cam)),fp(p),i_(w),i_(h),i_(spp),i_(seed),fp(o));return o
def dye(a,b,cam,w,h,col=((1.5,.55,.10),(.10,.75,1.4)),light=(-.5,-.6,.6),sig=.3,amb=.12,step=.7,seed=0):
    o=np.empty((h,w,4),f4);z,y,x=a.shape;L.dye(fp(a),fp(b),i_(x),i_(y),i_(z),fp(F_(*cam)),fp(F_(*col[0],*col[1])),fp(F_(*light)),f_(sig),f_(amb),f_(step),i_(w),i_(h),i_(seed),fp(o));return o
def box(a,cam,w,h,far=170,step=.6,thr=.2,hot=.6,gain=1.4,clip=None,seed=0):
    o=np.empty((h,w,4),f4);L.box(fp(a),i_(a.shape[0]),fp(F_(*cam)),f_(far),f_(step),f_(thr),f_(hot),f_(gain),fp(None if clip is None else F_(*clip)),i_(w),i_(h),i_(seed),fp(o));return o
def up(a,w=W,h=H):
    if a.shape[:2]==(h,w): return a
    return np.stack([np.asarray(Image.fromarray(np.ascontiguousarray(a[...,k])).resize((w,h),Image.BICUBIC)) for k in range(a.shape[2])],-1)
def ds(a): h,w=a.shape[0]//2*2,a.shape[1]//2*2;a=a[:h,:w];return (a[::2,::2]+a[1::2,::2]+a[::2,1::2]+a[1::2,1::2])*.25
def blur1(a):
    p=np.pad(a,((2,2),(2,2),(0,0)),'edge');a=(p[:-4]+4*p[1:-3]+6*p[2:-2]+4*p[3:-1]+p[4:])/16;return (a[:,:-4]+4*a[:,1:-3]+6*a[:,2:-2]+4*a[:,3:-1]+a[:,4:])/16
def bloom(a,k=.09):
    lv=[];x=np.minimum(ds(a),12.)
    for _ in range(6): x=ds(x);lv.append(blur1(x))
    s=lv[-1]
    for l in lv[-2::-1]: s=l+up(s,l.shape[1],l.shape[0])*1.0
    return a+up(s)*k*.4
_yy,_xx=np.mgrid[0:H,0:W].astype(f4);VG=(1-.55*(((_xx/W-.5)**2)+((_yy/H-.5)**2)))[...,None]
def tone(a,seed=0,expo=1.,bk=.09,fade=1.,grain=.010):
    a=bloom(a,bk)*VG*expo*.9;a=np.clip(a*(2.51*a+.03)/(a*(2.43*a+.59)+.14),0,1)**(1/2.2);r=np.random.default_rng(seed);n=r.random((H,W,1),f4)+r.random((H,W,1),f4)-1
    return np.clip((a+n*grain)*fade,0,1)
def ss(a,b,x): u=np.clip((x-a)/(b-a),0,1);return u*u*(3-2*u)
def win(t,a,b,i=.6,o=.6): return float(ss(a,a+i,t)*(1-ss(b-o,b,t)))
def kf(t,*k):
    ts=[q[0] for q in k];vs=[np.asarray(q[1],float) for q in k]
    if t<=ts[0]: return vs[0]
    for i in range(len(k)-1):
        if t<ts[i+1]: return vs[i]+(vs[i+1]-vs[i])*ss(ts[i],ts[i+1],t)
    return vs[-1]
FT=dict(i='inter-latin-400-normal',im='inter-latin-500-normal',ib='inter-latin-600-normal',c='cormorant-garamond-latin-500-normal',cb='cormorant-garamond-latin-600-normal',ci='cormorant-garamond-latin-500-italic',g='inter-greek-400-normal',d='dejavu')
RT=os.path.dirname(os.path.abspath(__file__))
@lru_cache(64)
def font(f,s): return ImageFont.truetype(f'{RT}/fonts/{FT[f]}.ttf',s)
@lru_cache(400)
def tx(s,sz,f,tr):
    ft=font(f,sz)
    if s.startswith('$'): # mixed fonts: greek and maths signs
        s=s[1:];fs=[font('g',sz) if 0x370<=ord(c)<0x400 else font('d',int(sz*.86)) if c in '∇∂²·−×→≈³' else ft for c in s]
    else: fs=[ft]*len(s)
    same=all(q is ft for q in fs) and not tr
    w=ft.getlength(s) if same else sum(q.getlength(c)+tr for q,c in zip(fs,s))-tr
    m=int(sz*.6)+6;im=Image.new('L',(int(w)+2*m,int(sz*1.5)+2*m));d=ImageDraw.Draw(im);b=m+sz*1.05
    if same: d.text((m,b),s,font=ft,fill=255,anchor='ls')
    else:
        x=m
        for q,c in zip(fs,s): d.text((x,b),c,font=q,fill=255,anchor='ls');x+=q.getlength(c)+tr
    sh=np.asarray(im.filter(ImageFilter.GaussianBlur(sz*.16+2)),f4)/255
    return np.asarray(im,f4)/255,np.clip(sh*1.6,0,1),w,m,b
def text(im,s,x,y,sz=30,f='i',col=(1,1,1),a=1.,anc='l',tr=0.,sh=.55):
    if a<.004: return
    A,S,w,m,b=tx(s,sz,f,tr);x0=int(round(x-m-(0 if anc=='l' else w/2 if anc=='m' else w)));y0=int(round(y-b));h_,w_=A.shape
    X0,Y0,X1,Y1=max(0,x0),max(0,y0),min(W,x0+w_),min(H,y0+h_)
    if X0>=X1 or Y0>=Y1: return
    q=(slice(Y0-y0,Y1-y0),slice(X0-x0,X1-x0));r=im[Y0:Y1,X0:X1];r*=1-S[q][...,None]*sh*a;k=A[q][...,None]*a;r*=1-k;r+=k*np.array(col,f4)
def draw(im,fn,x0=0,y0=0,x1=W,y1=H,ss_=2):
    """vector shapes: fn(ImageDraw, scale) on a transparent layer, supersampled"""
    x0,y0,x1,y1=map(int,(x0,y0,x1,y1));l=Image.new('RGBA',((x1-x0)*ss_,(y1-y0)*ss_),(0,0,0,0));fn(ImageDraw.Draw(l),lambda *p:[((q-(x0 if i%2==0 else y0))*ss_) for i,q in enumerate(p)],ss_);l=np.asarray(l.resize((x1-x0,y1-y0),Image.BOX),f4)/255;r=im[y0:y1,x0:x1];a=l[...,3:];r*=1-a;r+=l[...,:3]*a
def rgba(c,a=1.): return tuple(int(255*min(1,max(0,v))) for v in c)+(int(255*min(1,max(0,a))),)
tCY=(.52,.86,1.);tAM=(1.,.74,.38);tW=(.95,.96,.98);tG=(.66,.71,.78)
C={}
def cues():
    c=json.load(open(RT+'/cues.json'))
    for q_ in c['cues']: C[(q_['id'],q_['i'])]=(q_['t0'],q_['t1'])
    return c['dur']
DUR=cues()
def q(id,i=0,e=0): return C[(id,i)][e]
def save(im,fn,sc=1): Image.fromarray((im*255+.5).astype('u1')).resize((int(W*sc),int(H*sc)),Image.BOX if sc<1 else Image.NEAREST).save(fn,quality=92)
