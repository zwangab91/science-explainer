import numpy as np,cv2,json,os,sys,functools
from PIL import Image,ImageDraw,ImageFont,ImageFilter
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/';sys.path[:0]=[ROOT+'bl',ROOT+'film'];cv2.setNumThreads(1)
from v import rd
import phys
W,H,FPS=1920,1080,24
_C=json.load(open('cues.json'));C={(c['id'],c['i']):(c['t0'],c['t1']) for c in _C['cues']};DUR=_C['dur']
q=lambda i,k=0,e=0:C[(i,k)][e]
O=os.environ.get('ODIR','o/')
ss=lambda a,b,x:(lambda u:u*u*(3-2*u))(float(np.clip((x-a)/(b-a),0,1)))
lerp=lambda a,b,k:a+(b-a)*k
def win(t,a,b,i=.4,o=.4): return ss(a,a+i,t)*(1-ss(b-o,b,t))
@functools.lru_cache(12)
def ex(n):
    a=rd(O+n+'.exr').copy();return a if a.shape[1]==W or n.startswith(('a','S_','W_')) else cv2.resize(a,(W,H*a.shape[1]//a.shape[1] if 0 else H),interpolation=cv2.INTER_LANCZOS4)
@functools.lru_cache(6)
def zz(n):
    z=rd(O+n+'_z.exr')[...,0].copy();z=cv2.resize(z,(W,H));z[z<=.01]=1e4;z=cv2.erode(z,np.ones((9,9)));return cv2.GaussianBlur(1/z,(0,0),3)
@functools.lru_cache(8)
def feather_(h,w,e=9):
    y=np.minimum(np.arange(h)+1,h-np.arange(h));x=np.minimum(np.arange(w)+1,w-np.arange(w));m=np.clip(np.minimum(y[:,None],x[None])/e,0,1).astype('f4');return m[...,None]
def multi(base,n,i):
    """paste the small rendered windows of frame i on a copy of the plate"""
    b=base.copy();p=f'{O}{n}_{i:04d}'
    if not os.path.exists(p+'.json'): return b
    for k,c in enumerate(json.load(open(p+'.json'))):
        a=rd(f'{p}_{k}.exr');h,w=a.shape[:2];y,x=c[1],c[0];h=min(h,H-y);w=min(w,W-x);a=a[:h,:w];m=np.ones((h,w,1),'f4');f=feather_(h,w).copy()
        if y<=0: f=np.maximum(f,0);f[:9]=f[9:10]
        if y+h>=H: f[-9:]=f[-10:-9]
        if x<=0: f[:,:9]=f[:,9:10]
        if x+w>=W: f[:,-9:]=f[:,-10:-9]
        b[y:y+h,x:x+w]=b[y:y+h,x:x+w]*(1-f)+a*f
    return b
GX,GY=np.meshgrid(np.arange(W,dtype='f4'),np.arange(H,dtype='f4'))
def warp(im,iz=None,zoom=1.,cx=.5,cy=.5,tx=0.,ty=0.,f=2240.,z0=None):
    """zoom about (cx,cy) plus a small sideways camera move with true parallax from the depth picture"""
    X=(GX-cx*W)/zoom+cx*W;Y=(GY-cy*H)/zoom+cy*H
    if iz is not None and (tx or ty):
        i0=0 if z0 is None else 1/z0;SX,SY=X,Y
        for _ in range(4): d=cv2.remap(iz,SX,SY,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)-i0;SX=X+f*tx*d;SY=Y+f*ty*d
        X,Y=SX,SY
    return cv2.remap(im,X.astype('f4'),Y.astype('f4'),cv2.INTER_CUBIC if zoom>1.05 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
def over(b,s,x,y,sc=1.,a=1.,rot=0.):
    """premultiplied sprite s, its centre at pixel (x,y)"""
    h,w=s.shape[:2];M=cv2.getRotationMatrix2D((w/2,h/2),rot,sc);M[0,2]+=x-w/2;M[1,2]+=y-h/2;r=cv2.warpAffine(s,M,(W,H),flags=cv2.INTER_AREA if sc<.7 else cv2.INTER_LINEAR);return b*(1-r[...,3:]*a)+r[...,:3]*a
# ---------------------------------------------------------------- finishing
yy,xx=(GY/H-.5),(GX/W-.5);VG=(1-.62*(xx*xx+yy*yy))[...,None].astype('f4')
def finish(im,seed,expo=1.,fade=1.):
    im=np.maximum(im,0)*expo;s=cv2.resize(np.minimum(im,12),(W//4,H//4),interpolation=cv2.INTER_AREA);b=0
    for sg,k in((3,.045),(10,.035),(34,.03)): b=b+k*cv2.GaussianBlur(np.maximum(s-.35,0),(0,0),sg)
    x=(im+cv2.resize(b,(W,H)))*VG*.9;x=np.clip(x*(2.51*x+.03)/(x*(2.43*x+.59)+.14),0,1)**(1/2.2)
    g=np.random.default_rng(seed).normal(0,.0085,(H//1,W//1,1)).astype('f4');return (x+g*(1-.6*x))*fade
F=dict(c='cormorant-garamond-latin-600-normal',ci='cormorant-garamond-latin-500-italic',i='inter-latin-400-normal',im='inter-latin-500-normal',ib='inter-latin-600-normal')
@functools.lru_cache(200)
def tx_(s,sz,f,tr):
    ft=ImageFont.truetype(f'fonts/{F[f]}.ttf',sz);w=sum(ft.getlength(c)+tr for c in s)-tr if tr else ft.getlength(s);m=int(sz*.7)+8;im=Image.new('L',(int(w)+2*m,int(sz*1.35)+2*m));d=ImageDraw.Draw(im);y=m+sz
    if tr:
        x=m
        for c in s: d.text((x,y),c,font=ft,fill=255,anchor='ls');x+=ft.getlength(c)+tr
    else: d.text((m,y),s,font=ft,fill=255,anchor='ls')
    a=np.asarray(im,'f4')/255;sh=np.asarray(im.filter(ImageFilter.GaussianBlur(sz*.18+3)),'f4')/255;return a[...,None],np.clip(sh*1.5,0,1)[...,None]*.62,w,m,y
LAB=[]
def text(s,x,y,sz=34,f='im',col=(1,1,1),a=1.,anc='m',tr=0.): 
    if a>.004: LAB.append(('t',s,x,y,sz,f,col,a,anc,tr))
def arrow(x,y,L,col,w=9,a=1.):
    """vertical arrow from (x,y); L>0 down, L<0 up; total length |L|"""
    if a>.004 and abs(L)>3: LAB.append(('a',x,y,L,col,w,a))
def line(p,r,col=(1,1,1),w=2,a=1.):
    if a>.004: LAB.append(('l',p,r,col,w,a))
def flush(im):
    for l in LAB:
        if l[0]=='t':
            _,s,x,y,sz,f,col,a,anc,tr=l;A,Sh,w,m,yb=tx_(s,int(sz),f,tr);x0=int(round(x-m-(w/2 if anc=='m' else w if anc=='r' else 0)));y0=int(round(y-yb));h_,w_=A.shape[:2];X0,Y0=max(0,x0),max(0,y0);X1,Y1=min(W,x0+w_),min(H,y0+h_)
            if X1<=X0 or Y1<=Y0: continue
            A=A[Y0-y0:Y1-y0,X0-x0:X1-x0]*a;Sh=Sh[Y0-y0:Y1-y0,X0-x0:X1-x0]*a;r=im[Y0:Y1,X0:X1];r[:]=r*(1-Sh)*(1-A)+np.array(col,'f4')*A
        else:
            if l[0]=='a':
                _,x,y,L,col,w,a=l;s=np.sign(L);L=abs(L);hd=min(3.2*w,L*.75);hw=hd*.62;w=min(w,hw*.75);P=[(-w/2,0),(w/2,0),(w/2,L-hd),(hw,L-hd),(0,L),(-hw,L-hd),(-w/2,L-hd)];P=np.array([(x+u,y+s*v) for u,v in P])
            else: _,p,r_,col,w,a=l;p,r_=np.array(p,float),np.array(r_,float);d=r_-p;n=np.array([-d[1],d[0]])/np.hypot(*d)*w/2;P=np.array([p+n,r_+n,r_-n,p-n])
            lo=np.maximum(np.floor(P.min(0)-14),0).astype(int);hi=np.minimum(np.ceil(P.max(0)+14),(W,H)).astype(int)
            if (hi<=lo).any(): continue
            m=np.zeros(((hi[1]-lo[1])*4,(hi[0]-lo[0])*4),'u1');cv2.fillPoly(m,[np.round((P-lo)*4).astype(int)],255);m=cv2.resize(m,(hi[0]-lo[0],hi[1]-lo[1]),interpolation=cv2.INTER_AREA).astype('f4')/255;sh=cv2.GaussianBlur(m,(0,0),5)[...,None]*.5*a;m=m[...,None]*a;r=im[lo[1]:hi[1],lo[0]:hi[0]];r[:]=r*(1-sh)*(1-m)+np.array(col,'f4')*m
    LAB.clear();return im
GOLD=(1.,.80,.42);BLUE=(.60,.83,1.);WH=(.97,.97,.95);DIM=(.80,.82,.85);RED=(1.,.50,.40)
# ---------------------------------------------------------------- the falling view: camera falls with the objects past a tower wall
@functools.lru_cache(2)
def wallim(blur):
    a=ex('W_wall');h=a.shape[0];b=cv2.GaussianBlur(np.concatenate([a,a,a]),(0,0),blur)[h:2*h];return np.concatenate([b,b,b[:200]])
def wall(s,v,dim=.46,blur=3.6,zoom=1.12,xo=0.,w=W):
    """s: distance fallen in px, v: px per frame"""
    a=wallim(blur);h=ex('W_wall').shape[0];k=int(min(abs(v)*.8,150));y=(s%h);Y=(GY[:H+2*k+2,:]*0+0) if 0 else None
    yy_=((np.arange(-k,H+k)/zoom+y)%h);xs=((np.arange(w)+xo-W/2)/zoom+W/2);mx=np.broadcast_to(xs.astype('f4'),(len(yy_),w));my=np.broadcast_to(yy_.astype('f4')[:,None],(len(yy_),w));b=cv2.remap(a,mx.copy(),my.copy(),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    if k>1: b=cv2.blur(b,(1,k))
    return b[k:k+H]*dim
VEL=360. # px/s of the plain falling view
def fv(t,t0=0.,ramp=0.,**k):
    u=t-t0;s=VEL*u if not ramp else VEL*(u-ramp/2 if u>ramp else u*u/(2*ramp));v=VEL if not ramp else VEL*min(1,u/ramp);return wall(s,v/FPS,**k)
sw=lambda t,a,f,p=0:a*np.sin(t*f+p)
# ---------------------------------------------------------------- shots
MF=43/36*1920
def s_wide(t):
    k=(t-0)/8.2;return warp(ex('M_wide'),zz('M_wide'),lerp(1.0,1.16,ss(0,9.,t)),.45,.52,tx=lerp(-.10,.14,k),f=1920,z0=6.)
def s_med(t):
    t0=RA;i=int(np.clip((t-t0)*24+1e-6,0,6));im=multi(ex('M_med'),'am',i);return warp(im,zz('M_med'),lerp(1.0,1.12,ss(q('a2')-.5,12.8,t)),.49,.42,tx=lerp(-.05,.05,(t-8)/4.5),f=MF,z0=4.)
def s_title(t):
    u=t-TT0;im=warp(ex('M_title'),None,1.02+.012*u,.5,.45);a=ss(.35,1.1,u)*(1-ss(3.3,3.8,u))
    text('The Hammer',960,392,118,'c',WH,a);text('and the Feather',960,512,118,'c',WH,a);text('Do heavy things fall faster?',960,612,44,'i',GOLD,ss(1.1,1.8,u)*(1-ss(3.3,3.8,u)));return im
RB=q('b1',1,0)+1.25
def s_room(t):
    i=int(np.clip((t-RB)*24+1e-6,0,101));im=multi(ex('E_room'),'ar',i);im=warp(im,zz('E_room'),1.0+.05*ss(16.5,24.5,t),.5,.55,tx=lerp(-.05,.05,(t-16.5)/8),f=2240,z0=3.8)
    text('1.2 m drop, slowed 3 times',64,1016,28,'i',DIM,win(t,RB-.2,q('b1',1,1)+.6),'l');return im
def s_floor(t,a,b): return warp(ex('E_floor'),zz('E_floor'),lerp(1.02,1.12,(t-a)/(b-a)),.55,.6,tx=lerp(-.03,.03,(t-a)/(b-a)),f=2450,z0=1.1)
def s_slab0(t):
    a=q('b2');im=warp(ex('E_slab0'),None,lerp(1.0,1.022,(t-a)/7),.62,.36);text('Aristotle, 4th century BC',960,850,38,'ci',(.20,.15,.10),0);return im
CR0=q('c1',2)+.15;RC=q('c1',4,1)+.12
def s_paper(t):
    i=int(np.clip((t-CR0)*24,0,34)) if t<RC else 34+int((t-RC)*24+1e-6);i=min(i,214);im=multi(ex('E_paper'),'ap',i)
    im=warp(im,zz('E_paper'),1.0+.07*ss(32,50,t),.5,.55,tx=lerp(-.06,.06,(t-31.5)/19.5),f=2240,z0=3.8)
    text('same weight',960,1000,40,'im',GOLD,win(t,q('c1',3),RC));text('slowed 3 times',64,1016,28,'i',DIM,win(t,RC,q('c2',2)),'l');return im
def s_desk(t):
    a=q('d1')-.4;im=warp(ex('E_desk'),zz('E_desk'),lerp(1.0,1.13,ss(a,a+9,t)),.36,.62,tx=lerp(-.022,.026,(t-a)/8.5),f=1920,z0=1.35)
    text('Galileo, around 1600',64,1016,30,'i',DIM,win(t,q('d1')+1.2,q('d1',0,1)),'l');return im
D2=q('d2')-.3
def s_sup(t):
    a=q('d1',2)-.2;u=t-a;im=fv(t,a,.8);d=150*max(0,u-.5)**1.55;im=over(im,ex('S_big'),700,430+.42*d,1.,1,sw(t,2,.8));im=over(im,ex('S_small'),1260,430-.42*d,1.,1,sw(t,3,1.1,1))
    e=win(t,a+.6,D2+.1,.4,.2);text('heavy',700,430+.42*d+262,36,'im',WH,e);text('light',1260,430-.42*d+170,36,'im',WH,e);text('If heavy things fell faster',64,1016,34,'i',DIM,e,'l');return im
D4=q('d4',2)
def s_tied(t):
    im=fv(t,q('d1',2)-.2,.8);x=960;y=530+22*np.exp(-(t-D2)*2.2)*np.cos((t-D2)*9);im=over(im,ex('S_tied'),x,y,1.,1,sw(t,1.5,.9))
    e=1-ss(D4-.35,D4-.05,t);a1=ss(q('d2',1)+.8,q('d2',1)+1.2,t)*e;arrow(1140,300,-lerp(20,130,a1),BLUE,14,a1);text('holds back',1180,250,36,'im',BLUE,a1,'l')
    a2=ss(q('d2',2)+.9,q('d2',2)+1.3,t)*e;a3=ss(q('d3',1)+.2,q('d3',1)+.6,t)*e;bad=ss(q('d4',1),q('d4',1)+.3,t)
    text('SLOWER',430,560,72,'ib',tuple(lerp(np.array(BLUE),np.array(RED),bad)),a2);text('than the heavy stone alone',430,612,27,'i',DIM,a2);text('FASTER',1490,560,72,'ib',tuple(lerp(np.array(GOLD),np.array(RED),bad)),a3);text('because the pair is heavier',1490,612,27,'i',DIM,a3)
    if bad>0:
        for x_ in(430,1490): line((x_-175,535),(x_-175+350*bad,535),RED,8,e*bad)
    return im
def s_slack(t):
    im=fv(t,q('d1',2)-.2,.8);im=over(im,ex('S_slack'),930,470,1.,1,sw(t,1.2,.8));e=ss(D4+2.6,D4+3.1,t);line((560,690),(1360,690),WH,2,.7*e);text('same speed',960,752,44,'im',WH,e);text('without air',960,1010,34,'i',DIM,ss(D4+.8,D4+1.3,t));return im
E1=q('e1')-.45
def s_pull(t):
    im=fv(t,E1,0);im=over(im,ex('S_big'),700,330,1.,1,sw(t,2,.8));im=over(im,ex('S_small'),1260,330,1.,1,sw(t,3,1.1,1));k=ss(q('e1',1)+.5,q('e1',1)+1.4,t)
    arrow(700,520,400*k,GOLD,20,k);arrow(1260,440,50*k,GOLD,20,k);text("gravity pulls 8 times harder",745,760,34,'im',GOLD,ss(q('e1',1)+1.2,q('e1',1)+1.7,t),'l');return im
B0=q('e2')-.3
RX=np.array([[np.cos(np.radians(16)),-np.sin(np.radians(16)),0],[np.sin(np.radians(16)),np.cos(np.radians(16)),0],[0,0,1]])@np.array([[1,0,0],[0,np.cos(np.radians(7)),-np.sin(np.radians(7))],[0,np.sin(np.radians(7)),np.cos(np.radians(7))]])
def s_brick(t):
    im=fv(t,B0,0);PX=600.;t1=q('e2',1);tg=q('e2',3)+.25;g=ss(tg,tg+.8,t);gx=lerp(.17,.030,g);gz=lerp(.17,.030,g);cy=lerp(480,430,g);r1=q('e3',2)-.1;xx0=960-190*ss(r1,r1+.7,t)
    n=ss(t1-.1,t1+.9,t);S1=ex('S_brick1');
    for r in range(5):
        for c in range(2):
            p=RX@np.array([(c-.5)*(.43+gx),0,(r-2)*(.13+gz)]);k=ss(0,1,n*1.6-.06*((r*2+c)*.7));first=(r==2 and c==0)
            if first: x,y=lerp(960,xx0+p[0]*PX,n),lerp(480,cy-p[2]*PX,n)
            else:
                if k<=0: continue
                x,y=xx0+p[0]*PX+(1-k)*(900 if c else -900),cy-p[2]*PX
            im=over(im,S1,x,y);a=(1-ss(tg-.3,tg,t));arrow(x,y+lerp(46,42,n),36,GOLD,9,a*(ss(B0+.6,B0+1.,t) if first else k**3))
    if g>=.999 or g>.7: im=over(im,ex('S_brickG'),xx0,cy,1,ss(.7,1,g))
    a=ss(q('e3')+.2,q('e3')+1.,t);arrow(xx0,cy+255,360*a*(ss(0,1,a)),GOLD,26,a);text('10 times the pull',xx0+48,cy+420,36,'im',GOLD,ss(q('e3')+.8,q('e3')+1.3,t),'l');text('10 times as much to get moving',xx0,cy-275,36,'im',BLUE,ss(q('e3',1)+.7,q('e3',1)+1.3,t))
    k=ss(r1,r1+.9,t)
    if k>0: x=lerp(2200,1400,k);im=over(im,S1,x,cy);arrow(x,cy+46,36,GOLD,9,k);text('same fall',x,cy-90,36,'im',WH,ss(r1+.8,r1+1.2,t))
    return im
FR=q('f1',1)+.2;SLF=14.;FSD=np.load('cache/fsteady.npy') if os.path.exists('cache/fsteady.npy') else None;_HD=phys.drag_fall(**phys.HAM,h=8.)
def fpush(tt):
    v0,v1=(np.interp(tt+e,FSD[:,0],FSD[:,4]) for e in(-.05,.05));e0=max(tt-.05,0);return float(np.clip(1-(np.interp(tt+.05,FSD[:,0],FSD[:,4])-(np.interp(e0,FSD[:,0],FSD[:,4]) if tt>.0 else 0))/(tt+.05-e0)/phys.g,0,1.25)) if tt>0 else 0
def s_push(t):
    tt=max(0,(t-FR)/SLF);PXM=600/3.2*1.0 # wall scale: 1 m = 188 px behind sprites enlarged 3.2 times
    zf=np.interp(tt,FSD[:,0],FSD[:,2]) if tt>0 else 0;vf=np.interp(tt,FSD[:,0],FSD[:,4]) if tt>0 else 0;yh=np.interp(tt,_HD[:,0],_HD[:,1]);vh=np.interp(tt,_HD[:,0],_HD[:,2]);k=620.
    L=wall(zf*k,vf*k/SLF/FPS,w=958,xo=100);R_=wall(yh*k,vh*k/SLF/FPS,w=958,xo=862);im=np.zeros((H,W,3),'f4');im[:,:958]=L;im[:,962:]=R_
    j=min(tt*12*SLF,179);i0=int(j);fr=j-i0;Z4=np.zeros((H,W,4),'f4');S=multi(Z4,'af',i0)*(1-fr)+multi(Z4,'af',min(i0+1,179))*fr;im=over(im,S,480,470,1.);im=over(im,ex('S_hammer'),1440,470,.98)
    pf=fpush(tt);ph=.5*1.2*phys.HAM['Cd']*phys.HAM['A']*vh*vh/(phys.HAM['m']*phys.g);a=ss(FR-1.6,FR-1.,t);LW=250
    x1,x2=480+330,1440+330
    for x,p,v,nm in((x1,pf,vf,'feather'),(x2,ph,vh,'hammer')):
        arrow(x,476,LW*a,GOLD,18,a);text('weight',x,476+LW+46,30,'im',GOLD,a);arrow(x,464,-LW*p,BLUE,18,a*ss(0,.03,p));text("air's push",x,464-LW*max(p,.0)-22,30,'im',BLUE,a*ss(0,.02,tt));text(f'{v:.1f} m/s',x-330,960,54,'im',WH,a);text(nm,x-430,120,36,'im',WH,ss(E9:=FR-2.2,E9+.5,t))
    text('steady speed',480,1006,30,'i',DIM,ss(q('f2',1)+2.,q('f2',1)+2.5,t));text('each arrow is compared with its own weight · slowed 14 times',960,1056,24,'i',DIM,a);return im
RT=q('f4',3,1)+.35;AN=[('all of the air','1.16 s'),('one tenth','0.57 s'),('one hundredth','0.49 s'),('no air','0.48 s')];TX=[-1.02,-.34,.34,1.02]
def s_tubes(t):
    i=int(np.clip((t-RT)*24+1e-6,0,119));o=multi(np.zeros((H,W,4),'f4'),'at',i);im=ex('T_bare')*(1-o[...,3:])+o[...,:3]*1.6+(ex('T_glass')-ex('T_bare'))*.55
    z=1.0;a0=q('f3',1)-.2;zoom=lerp(1.10,1.0,ss(a0,a0+3.5,t));im=warp(im,None,zoom,.5,.5);px_=64/36*1920/6.6
    for j,(n,s) in enumerate(AN):
        x=960+TX[j]*px_;a=ss(q('f4',j)+(.9 if j==0 else .1),q('f4',j)+(1.4 if j==0 else .5),t);text(n,x,1000,36,'im',WH,a);tl=RT+4*float(s[:4])+.1;text(s,x,1046,30,'i',GOLD,ss(tl,tl+.3,t))
    text('feather takes',150,1046,26,'i',DIM,ss(RT+2.1,RT+2.5,t));text('1.15 m drop, calculated, slowed 4 times',1880,40,24,'i',DIM,ss(RT-.3,RT,t),'r');return im
def s_globe(t):
    a=q('g1',1)-.3;return warp(ex('M_globe'),None,lerp(1.0,1.45,ss(a-1,a+5.5,t)),.44,.42)
def s_wide2(t):
    a=q('g2')-.35;im=warp(ex('M_wide'),zz('M_wide'),lerp(1.32,1.22,(t-a)/4.4),.52,.45,tx=lerp(.12,-.10,(t-a)/4.4),f=1920,z0=6.);text('2 August 1971',64,980,46,'c',WH,win(t,a+.5,q('g2',1,1)+.5),'l');text('Apollo 15, Commander David Scott',64,1026,28,'i',DIM,win(t,q('g2',1)-.1,q('g2',1,1)+.5),'l');return im
RM=q('g2',2,1)+.75
CUT=RM+1.0 # cut on the action to the low view, still at real speed (108 rendered frames per lunar second)
def s_drop(t):
    if t>=CUT:
        i=int(np.clip((t-RM)*108+1e-6,60,239));im=warp(multi(ex('M_low'),'al',i),None,1.0,.5,.8);text('real speed',64,1016,28,'i',DIM,win(t,CUT-1,q('g3')+.2),'l');return im
    a=q('g2',2)-.2;i=int(np.clip((t-RM)*24+1e-6,0,53));im=multi(ex('M_med'),'am',i);im=warp(im,zz('M_med'),1.0+.03*ss(a,q('g3',0,1)+.6,t),.49,.55,tx=0)
    e=win(t,q('g2',2)+.5,RM-.05);text('1,320 g',600,475,38,'im',WH,e);text('about 1.2 g',1235,475,38,'im',WH,e);text('real speed',64,1016,28,'i',DIM,win(t,RM-.1,q('g3')+.2),'l');return im
RL=q('g3',0,1)+.45
def s_low(t):
    i=int(np.clip(66+(t-RL)*24+1e-6,60,239));im=multi(ex('M_low'),'al',i);im=warp(im,None,1.0+.06*ss(RL,q('g4',2,1)+.6,t),.5,.8)
    text('slowed 4.5 times',64,1016,28,'i',DIM,win(t,RL+.2,RL+5.),'l');k=ss(q('g4',1)+.9,q('g4',1)+1.4,t);text('the same drop',1856,60,28,'i',DIM,k,'r');text('Moon 1.2 s',1856,112,42,'im',WH,k,'r');text('Earth 0.5 s',1856,164,42,'im',BLUE,k,'r');return im
def s_tug(t):
    a=q('h1')-.4;g=ex('M_globe')*.9;im=np.zeros_like(g);im[440:]=g[:640];im=np.roll(im,-260,1);im[:,-260:]=0;im=im+stars()*(im.max(-1,keepdims=True)<.002)*.6
    y=lerp(0,14,ss(a,a+9,t));im=over(im,ex('S_hammer'),700,175+y,.33,1,sw(t,2,.9)+12);k=ss(a+.8,a+1.6,t);k2=ss(q('h1')+1.6,q('h1')+2.3,t);arrow(700,262+y,84*k,GOLD,11,k);arrow(700,640,-84*k2,GOLD,11,k2)
    text('the Moon pulls the hammer',745,310+y,28,'im',WH,k,'l');text('the hammer pulls the Moon, equally hard',745,606,28,'im',WH,k2,'l');text('not to scale',1856,1016,24,'i',DIM,k,'r')
    b=ss(q('h1',1)+.2,q('h1',1)+.8,t);text('The Moon moves',1500,690,34,'im',WH,b);b=ss(q('h1',1)+1.7,q('h1',1)+2.3,t);text('0.000 000 01',1500,790,88,'im',GOLD,b);text("of a proton's width",1500,850,34,'im',WH,b);return im
def s_slab1(t):
    a=q('i1')-.35;b=q('i1',1);k=ss(b+.1,b+.9,t);im=ex('E_slab0')*(1-k)+ex('E_slab1')*k;return warp(im,None,lerp(1.022,1.0,(t-a)/4.8),.62,.40)
def s_bal(t):
    im=fv(t,q('i1',2)-.3,0);u=q('i1',2);im=over(im,ex('S_big'),640,430,1.,1,sw(t,2,.8));im=over(im,ex('S_small'),1330,430,1.,1,sw(t,3,1.1,1));k=ss(u+.1,u+.8,t);j=ss(u+2.2,u+2.8,t)
    arrow(640,620,330*k,GOLD,20,k);arrow(1330,540,41*k,GOLD,20,k);text('8 times the pull',685,790,36,'im',GOLD,k,'l');text('8 times as much to get moving',640,190,36,'im',BLUE,j);return im
@functools.lru_cache(1)
def stars():
    r=np.random.default_rng(7);s=np.zeros((H,W,3),'f4');n=1500;x,y=r.integers(2,W-2,n),r.integers(2,H-2,n);b=.05*(1-r.random(n))**-.75;c=np.array([1.,.92,.82])+r.random((n,1))*np.array([-.25,.0,.3]);s[y,x]=(np.minimum(b,3.)[:,None]*c);return cv2.GaussianBlur(s,(0,0),.9)*3
def s_trio(t):
    a=q('i1',3)-.3;k=ss(q('i2')-.6,q('i2')+2.2,t);im=fv(t,a,0)*(1-k)+stars()*k;im=over(im,ex('S_hammer'),400+sw(t,6,.5),500,.62,1,sw(t,2.,.6)+lerp(0,8,k));im=over(im,ex('S_feather'),800+sw(t,5,.6,1),500,.62,1,sw(t,3.,.7)-lerp(0,10,k));im=over(im,ex('S_astro'),1360,540+sw(t,5,.45,2),1.05,1,sw(t,1.5,.5)+lerp(0,5,k))
    text('side by side',800,900,42,'im',WH,win(t,q('i1',3)+2.8,q('i2')-.2));return im
def s_end(t):
    a=q('i3')-.4;im=warp(ex('M_final'),zz('M_final'),lerp(1.0,1.20,ss(a-1,a+10,t)),.56,.66,tx=lerp(-.035,.035,(t-a)/9),f=50/36*1920,z0=1.1);return im
RA=q('a2',0,1)-.25;TT0=q('a3',0,1)+.25
EX={'s_room':1.0}
SH=[(0,q('a2')-.35,s_wide),(q('a2')-.35,TT0,s_med),(TT0,q('b1')-.35,s_title),(q('b1')-.35,q('b2')-.35,s_room),(q('b2')-.35,q('c1')-.4,s_slab0),(q('c1')-.4,q('d1')-.4,s_paper),(q('d1')-.4,q('d1',2)-.2,s_desk),(q('d1',2)-.2,D2,s_sup),(D2,D4-.15,s_tied),(D4-.15,E1,s_slack),(E1,B0,s_pull),(B0,q('f1')-.4,s_brick),(q('f1')-.4,q('f3')-.3,s_push),(q('f3')-.3,q('f3',1)-.2,lambda t:s_floor(t,q('f3')-.3,q('f3',1)-.2)),(q('f3',1)-.2,q('g1',1)-.3,s_tubes),(q('g1',1)-.3,q('g2')-.35,s_globe),(q('g2')-.35,q('g2',2)-.2,s_wide2),(q('g2',2)-.2,RL,s_drop),(RL,q('h1')-.4,s_low),(q('h1')-.4,q('i1')-.35,s_tug),(q('i1')-.35,q('i1',2)-.3,s_slab1),(q('i1',2)-.3,q('i1',3)-.3,s_bal),(q('i1',3)-.3,q('i3')-.4,s_trio),(q('i3')-.4,DUR+1,s_end)]
HARD={1,2,8} # straight cuts into these shots
def frame(n):
    t=n/FPS;k=[i for i,s in enumerate(SH) if s[0]<=t<s[1]][0];d=.16;im=SH[k][2](t);keep=list(LAB)
    if k+1<len(SH) and k+1 not in HARD and SH[k][1]-t<d:
        LAB.clear();j=SH[k+1][2](SH[k+1][0]+1e-3);w=.5-.5*(SH[k][1]-t)/d;im=im*(1-w)+j*w;LAB.clear();LAB.extend(keep)
    if k>0 and k not in HARD and t-SH[k][0]<d:
        LAB.clear();j=SH[k-1][2](SH[k][0]-1e-3);w=.5+.5*(t-SH[k][0])/d;im=im*w+j*(1-w);LAB.clear();LAB.extend(keep)
    fade=ss(0,1.0,t)*(1-ss(DUR-1.8,DUR-.2,t));out=finish(im.astype('f4'),n,1.,1.);out=flush(out)*fade;return (np.clip(out,0,1)*255+.5).astype('u1')
if __name__=='__main__':
    for a in sys.argv[2:]: cv2.imwrite(f'{sys.argv[1]}/f_{float(a):07.2f}.jpg',frame(int(float(a)*FPS))[...,::-1])
