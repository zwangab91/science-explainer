import os as _os;_ROOT=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
import json,sys,os
from eng import *
CU=json.load(open(_ROOT+'/src/cues.json'));DUR=CU['dur'];C={(c['id'],c['i']):(c['t0'],c['t1']) for c in CU['cues']}
def q(i,j=0,e=0):return C[(i,j)][e]
LY=9.461e15
LAM=1e25          # light-years: average distance a line of sight travels before it meets a star (phys.py)
AGE=13.8e9
STARTINT=[2.7,2.25,1.55]   # display tint and gain: warm white, hot enough to bloom
WARM=(1,.86,.62);SOFT=(.86,.90,.97);DIM=(.66,.72,.82)
# ------------------------------------------------ plates
class Lake:
    def __init__(s,cam):
        L=lambda p:np.load(f'{PL}lake_{cam}_{p}.npy').astype(np.float32)
        s.dome=L('dome');s.lan=L('lan');s.dusk=L('dusk') if cam=='w' else 0;s.vis=np.clip(L('vis')[...,1],0,1.02);s.ph,s.pw=s.vis.shape
        s.f=(23 if cam=='w' else 27)/36*s.pw;s.hy=(.74 if cam=='w' else .7045)*s.ph;s.cx=s.pw/2
        S=np.load(A+'stars.npy');k=S[:,1]>.12;S=S[k];s.sx=s.cx+s.f*S[:,0]/S[:,1];s.sy=s.hy-s.f*S[:,2]/S[:,1];m=(s.sy<s.hy+20)&(s.sx>-60)&(s.sx<s.pw+60)&(s.sy>-60);s.sx=s.sx[m];s.sy=s.sy[m];s.mag=S[m,3];s.col=bbv(S[m,4]);s.col=s.col/s.col.max(1,keepdims=True)*.75+.25*s.col/s.col.mean(1,keepdims=True)
        s.fl=10**(-.4*s.mag*.80)
        # soft Milky Way: galactic latitude glow times count-based texture
        G=np.load(A+'gal.npz');yy,xx=np.mgrid[0:s.ph//4,0:s.pw//4]*4.0;d=np.stack([(xx-s.cx)/s.f,np.ones_like(xx),(s.hy-yy)/s.f],-1);d/=np.linalg.norm(d,axis=-1,keepdims=True);sb=d@G['P'];lon=np.arctan2(d@G['Q'],d@G['C'])
        t=cv2.resize(fbm2(512,21,1.6),(xx.shape[1],xx.shape[0]),interpolation=cv2.INTER_CUBIC);t2=cv2.resize(fbm2(512,33,1.9),(xx.shape[1],xx.shape[0]),interpolation=cv2.INTER_CUBIC)
        g=np.exp(-np.abs(sb+.02*t2)/.13)*np.clip(1+.22*t,.2,2)*(1-.62*np.exp(-((sb+.015*t2)/.035)**2)*np.clip(.55+.4*t2,0,1));s.mw=cv2.resize((g[...,None]*np.array([.80,.93,1.22])).astype(np.float32),(s.pw,s.ph),interpolation=cv2.INTER_LINEAR)
    def view(s,z,cx,cy):
        "z: output px per plate px; (cx,cy) plate point at the frame centre"
        k=W/s.pw*z;return np.float32([[k,0,W/2-k*cx*s.pw],[0,k,H/2-k*cy*s.ph]]),k
    def __call__(s,M,k,sky=0.,skyc=(1,1,1),stars=1.,lan=1.,dusk=0.,t=0.,mw=1.,extra=None,dim=None,ground=1.,redden=0.):
        w=lambda a:cv2.warpAffine(a,M,(W,H),flags=cv2.INTER_LINEAR if k<1.6 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
        sc=np.asarray(skyc,np.float32)*sky;im=w(s.dome)*sc if sky else np.zeros((H,W,3),np.float32)
        if lan:im+=w(s.lan)*lan*(1+.05*math.sin(t*9.1)+.04*math.sin(t*14.7+1)+.03*math.sin(t*23.3))
        if dusk:im+=w(s.dusk)*dusk
        V=w(s.vis)
        if stars>0 or extra is not None:
            st=np.zeros((H,W,3),np.float32);X=M[0,0]*s.sx+M[0,2];Y=M[1,1]*s.sy+M[1,2];on=(X>-20)&(X<W+20)&(Y>-20)&(Y<H+60)
            fl=s.fl[on]*(1+.22*np.sin(t*(5+3*np.modf(s.sx[on]*.37)[0])+s.sx[on])*(s.mag[on]<4.5));
            if dim is not None:fl=fl*dim[on]
            col=s.col[on].astype(np.float32)
            if redden:col=col*(1-redden)+redden*np.array([1.25,.55,.25],np.float32)
            sg=.62+.55*np.clip((3.2-s.mag[on])/4,0,1)
            splat(st,X[on],Y[on],(fl*stars*105*min(k,1.6)**.5).astype(np.float64),col,sg.astype(np.float64))
            if mw*stars>0:st+=w(s.mw)*(.030*mw*min(stars,1))
            if extra is not None:st+=extra
            hy=M[1,1]*s.hy+M[1,2];rf=np.zeros_like(st);iy=int(round(hy))
            if iy<H:
                n=min(H-iy,iy);n=max(n,0);rf[iy:iy+n]=st[iy-n:iy][::-1];rf=cv2.GaussianBlur(rf,(0,0),sigmaX=1.3,sigmaY=5.5)
            yy=np.arange(H)[:,None]<hy;im+=np.where(yy[...,None],st,rf)*V[...,None]*ground
        return im
_lk={}
def lake(c):
    if c not in _lk:_lk[c]=Lake(c)
    return _lk[c]
NIGHT=.0050;NC=(.62,.80,1.25)   # faint night-sky light on the ground
def fin(im,t,ex=1.,bk=.10,bg=.05):return grain(tone(bloom(im,bk,bg),ex),int(t*24))
# ------------------------------------------------ random suns in space (Poisson), seen in perspective
class Suns:
    def __init__(s,tau=5.,near=.16,rad=.030,seed=3,hf=(1.15,.68)):
        "unit length = mean free path; sphere radius rad; density n = 1/(pi rad^2)"
        r=np.random.default_rng(seed);n=1/(math.pi*rad**2);Om=4*hf[0]*hf[1] # box pyramid: volume = Om z^3/3
        N=int(n*Om*tau**3/3);u=r.random(N);z=tau*u**(1/3);k=z>near;z=z[k];N=len(z);s.X=r.uniform(-hf[0],hf[0],N)*z;s.Y=r.uniform(-hf[1],hf[1],N)*z;s.Z=z;s.rad=rad;o=np.argsort(-z);s.X,s.Y,s.Z=s.X[o],s.Y[o],s.Z[o];s.rx=r.random(N);s.ry=r.random(N)
        T=np.clip(r.normal(5700,380,N),4700,6900);c=bbv(T);s.c=(c/c[:,1:2]*np.array(STARTINT)*r.normal(1,.05,(N,1))).astype(np.float32);s.r=np.sqrt(s.X**2+s.Y**2+s.Z**2)
    def draw(s,f=960/1.02,R=9.,soft=.10,yaw=0,adv=0.,B=1.,near=.05,cx=W/2,cy=H/2,im=None,cov=None,clear=0.):
        if im is None:im=np.zeros((H,W,3),np.float32);cov=np.zeros((H,W),np.float32)
        Z=s.Z-adv;k=(Z>near)&(s.r<R)&(np.hypot(s.X,s.Y)>=clear*s.rad);X,Y,Z=s.X[k],s.Y[k],Z[k];cy_,sy_=math.cos(yaw),math.sin(yaw);X,Z=X*cy_-Z*sy_,X*sy_+Z*cy_;m=Z>near;X,Y,Z=X[m],Y[m],Z[m];c=s.c[k][m];b=np.clip((R-s.r[k][m])/soft,0,1)[:,None]
        x=cx+f*X/Z;y=cy+f*Y/Z;r=f*s.rad/Z;discs(im,cov,x,y,r*np.sqrt(b[:,0]),(c*B).astype(np.float32),suntex(),s.rx[k][m],s.ry[k][m]);return im,cov
_su={}
def suns(**k):
    key=str(sorted(k.items()))
    if key not in _su:_su[key]=Suns(**k)
    return _su[key]
# ------------------------------------------------ S1 opening
def s_open(t):
    L=lake('w');u=t/q('a2');z=1.02+.05*ss(0,8,t);M,k=L.view(z,.5,.5-.0)
    d=.85*(1-ss(.6,5.6,t))**1.6;st=ss(2.2,6.4,t)
    return fin(L(M,k,sky=NIGHT*st,skyc=NC,stars=st,lan=.35+.65*st,dusk=d,t=t,mw=st),t,1.25),[]
def s_close(t):
    L=lake('c');z=1.05+.07*ss(q('a2')-1,q('a2',2)+1,t);M,k=L.view(z,.5,.47)
    return fin(L(M,k,sky=NIGHT,skyc=NC,t=t),t,1.25),[]
def s_fly(t):
    a=q('a2',1)-.6;S=suns(tau=1.7,near=.05,rad=.016,seed=9);im,_=S.draw(adv=.30*(t-a)*.42,R=lerp(.55,1.7,ss(a+1.2,q('a2',2)+4.5,t)),soft=.12,yaw=.05*(t-a)*.5-.12,B=1.25,near=.004,clear=2.2)
    return fin(im,t,1.,.22,.16),[]
def s_blaze(t):
    a=q('a2',3)-.25;L=lake('w');M,k=L.view(1.10+.03*(t-a),.5,.5);v=NIGHT*10**(3.9*ss(a+.2,a+2.7,t));return fin(L(M,k,sky=v,skyc=SUNC,stars=1,t=t),t,1.25,.12,.10),[]
# title: letters filled with suns
_T={}
def title_mask():
    if 'm' not in _T:
        im=Image.new('L',(W,H),0);d=ImageDraw.Draw(im);d.text((W/2,485),"Olbers' Paradox".replace("'","\u2019"),255,font('s',236),anchor='mm');_T['m']=np.asarray(im,np.float32)/255
        r=np.random.default_rng(12);ys,xs=np.where(_T['m']>.5);n=21000;i=r.integers(0,len(xs),n);_T['x']=xs[i]+r.random(n);_T['y']=ys[i]+r.random(n);_T['o']=r.random(n);_T['r']=2.0+3.4*r.random(n)**2.5;T=np.clip(r.normal(5700,600,n),4300,8000);c=bbv(T);_T['c']=(c/c[:,1:2]*np.array(STARTINT)).astype(np.float32);_T['rx']=r.random(n)
        N=2600;_T['bx']=r.random(N)*W;_T['by']=r.random(N)*H;_T['bf']=.6*r.random(N)**-.75
    return _T
def s_title(t):
    a=q('a3')-.35;T=title_mask();u=(t-a)/5.2;p=.012*(max(t-a,0)/.8)**2 if t-a<.8 else lerp(.012,1.02,ss(-.35,1.,(t-a-.8)/3.4)**1.6)
    im=np.zeros((H,W,3),np.float32);cov=np.zeros((H,W),np.float32);splat(im,T['bx'],T['by'],np.minimum(T['bf'],14)*.5,np.ones((len(T['bx']),3),np.float32)*np.array([.8,.9,1.1],np.float32),np.full(len(T['bx']),.75))
    k=T['o']<p;sc=1.0+.03*(t-a)/6;x=(T['x'][k]-W/2)*sc+W/2;y=(T['y'][k]-H/2)*sc+H/2;g=np.clip((p-T['o'][k])/.03,0,1);discs(im,cov,x,y,T['r'][k]*g*sc,T['c'][k]*1.15,suntex(),T['rx'][k],T['rx'][k])
    out=1-ss(q('a3',1,1)+1.6,q('a3',1,1)+2.4,t);al=ss(a+2.6,a+3.6,t)*out
    return fin(im*(.0+out),t,1.05,.26,.20),[("Why is the night sky dark?",W/2,690,50,'si',al,SOFT,'c')]
# ------------------------------------------------ S2 forest
_F={}
def _exr(p):
    import OpenEXR
    P=OpenEXR.File(p).parts;return P[0].channels['ViewLayer.Combined'].pixels[...,:3].astype(np.float32),np.minimum(P[1].channels['ViewLayer.Depth.Z'].pixels.astype(np.float32),3000)
def forest():
    if not _F:
        a,z=_exr(_ROOT+'/bl/t/forest_full.exr');g,gz=_exr(_ROOT+'/bl/t/forest_ground.exr');h,w=z.shape;f=25/36*w;yy,xx=np.mgrid[0:h,0:w].astype(np.float32);hy=h/2+.06*w
        tree=((z<gz*.965-.12)&(z<1500)).astype(np.float32);sky=(gz>1500)
        e=(hy-yy)/f;s=np.stack([np.interp(e,[-.02,0,.08,.3,.7],c) for c in([1.5,1.55,1.35,.80,.42],[1.22,1.25,1.15,.86,.56],[.80,.84,.93,.95,.86])],-1).astype(np.float32)
        hz=np.clip(1-np.exp(-gz/300),0,1)[...,None];G=g*1.9*(1-hz)+hz*np.array([1.35,1.12,.76],np.float32)*.9
        _F.update(a=a,z=z,h=h,w=w,hy=hy,tree=tree,bg=np.where(sky[...,None],s,G).astype(np.float32),gd=(1-tree)*(~sky),lz=np.log(np.maximum(z,1)))
    return _F
def s_forest(t):
    F=forest();a=q('b1')-.5
    lR=lin(t,[a,q('b2'),q('b2',1),q('b2',1,1)+.2,q('b2',2)+1],[math.log(26),math.log(27),math.log(46),math.log(300),math.log(500)]);R=math.exp(lR);z=F['z']
    k0=np.clip((lR-F['lz'])/.055,0,1);k=cv2.GaussianBlur(k0*F['tree'],(0,0),.8)[...,None];hz=np.clip(1-np.exp(-z/230.),0,1)[...,None]*.6;hc=np.array([.95,.86,.62],np.float32)*(.22+.78*math.exp(-R/140));tr=F['a']*1.8*(1-hz)+hc*hz*.8
    kg=(k0*np.maximum(F['gd']*ss(30,70,R),F['tree'])*(z<1500))[...,None];im=F['bg']*(1-kg)+(F['a']*1.8*(1-hz)+hc*hz*.8)*kg;im=im*(1-k)+tr*k
    zm=1.01+.012*(t-a);s=W/F['w']*zm;return cv2.warpAffine(im,np.float32([[s,0,W/2-s*F['w']/2],[0,s,H/2-s*(F['h']/2+.03*F['h']*(zm-1)*8)]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
def s_for(t):
    im=s_forest(t);l=im.mean(-1,keepdims=True);im=np.maximum(l+(im-l)*1.30,0)*np.array([1.06,1.0,.90],np.float32);return fin(im**1.12*1.12,t,1.0,.09,.06),[]
def s_wall(t):
    a=q('b3')-.3;S=suns(tau=5.,near=.16,rad=.030);u=ss(a+.4,q('b3',1,1)-.3,t);R=.24*(5.4/.24)**(u**1.15);im,_=S.draw(R=R,soft=.12*R,adv=.045*(t-a)*.35,B=lerp(1.25,1.0,u))
    return fin(im,t,1.,.17,.10),[]
# ------------------------------------------------ S3 window
_w={}
WX0,WX1,WY0,WY1=.152*W,.4941*W,.2043*H,.8125*H
def winplates():
    if not _w:
        r=lambda n:cv2.resize(np.load(f'{PL}win_{n}.npy').astype(np.float32),(W,H),interpolation=cv2.INTER_AREA);w=r('win');_w['w']=w;_w['l']=r('lan');m=np.clip((w[...,1]-.72)/.22,0,1);_w['m']=m[...,None]
        rm=w.copy();rm*=(1-_w['m']);_w['room']=rm
        N=360;rg=np.random.default_rng(8);_w['sx']=rg.uniform(WX0,WX1,N);_w['sy']=rg.uniform(WY0,WY1,N)
    return _w
D1=170.   # radius in pixels of the first star in the window
def winframe(t,x,y,r,c,ex=1.,rx=None,lamp=1.):
    P=winplates();im=np.zeros((H,W,3),np.float32);cov=np.zeros((H,W),np.float32)
    if len(x):discs(im,cov,np.asarray(x,float),np.asarray(y,float),np.asarray(r,float),np.asarray(c,np.float32),suntex(),np.asarray(rx if rx is not None else np.arange(len(x))*.37),np.arange(len(x))*.61)
    Y0,Y1,X0,X1=int(WY0),int(WY1),int(WX0),int(WX1);f=float(cov[Y0:Y1,X0:X1].mean());im+=(1-cov[...,None])*np.array([.004,.006,.013],np.float32)
    return im*P['m']+P['room']*f*SUNC*2.2+P['l']*lamp*np.array([1,1,1],np.float32),f
CXW,CYW=(WX0+WX1)/2,(WY0+WY1)/2
_ly={}
def layers():
    if not _ly:
        r=np.random.default_rng(41);w=WX1-WX0;Lx=[];n1=1
        for k in range(1,19):
            m=1 if k==1 else k*k;R=D1/k
            if k==1:x,y=[CXW],[CYW]
            elif k==2:x,y=[CXW-w*.25,CXW+w*.25]*2,[CYW-w*.25]*2+[CYW+w*.25]*2
            else:x,y=r.uniform(WX0,WX1,m),r.uniform(WY0,WY1,m)
            T=np.clip(r.normal(5700,420,m),4700,7000);c=bbv(T);c=c/c[:,1:2]*np.array(STARTINT);Lx.append((np.array(x,float),np.array(y,float),np.full(m,R),c.astype(np.float32),r.random(m)))
        _ly['L']=Lx
    return _ly['L']
def covex(n):
    "mean share of the window covered by the first n layers, from the drawn discs"
    if 'cv' not in _ly:
        L=layers();cv=[0.]
        for n_ in range(1,19):
            cov=np.zeros((H,W),np.float32);im=np.zeros((H,W,3),np.float32)
            for j in range(n_)[::-1]:discs(im,cov,L[j][0],L[j][1],L[j][2],L[j][3],suntex(),L[j][4],L[j][4])
            cv.append(float(cov[int(WY0):int(WY1),int(WX0):int(WX1)].mean()))
        _ly['cv']=cv
    return _ly['cv'][n]
def s_win(t):
    a=q('c1',3);L=layers();u=ss(a+.2,a+2.2,t);k=1+u
    x,y,r,c,rx=L[0];im,f=winframe(t,x,y,r/k,c*1.05,rx=rx)
    TX=1060;b=q('c1',2);al=ss(b,b+.5,t)*(1-ss(q('c2')-.5,q('c2')-.1,t))
    o=[("1 star",TX,430,64,'ib',al,WARM,'l'),(f"distance × {k:.1f}" if 1.02<k<1.98 else ("distance × 2" if k>=1.98 else "distance × 1"),TX,520,40,'i',al,SOFT,'l'),(f"area × {1/k**2:.2f}" if 1.02<k<1.98 else ("area × ¼" if k>=1.98 else "area × 1"),TX,580,40,'i',al,SOFT,'l')]
    return fin(im,t,1.15,.12,.07),o
def pyr(P,t,yaw):
    x,y,z=P[...,0],P[...,1],P[...,2];return x,y,z
def s_diag(t):
    "side view: the same window opening, one star at distance 1 and four at distance 2"
    a=q('c2')-.3;yaw=-.98+.10*(t-a)/6.6;pit=.30;cy,sy=math.cos(yaw),math.sin(yaw);cp,sp=math.cos(pit),math.sin(pit);C0=np.array([0,0,1.95]);D=5.3;f=1750
    def pj(p):
        p=np.atleast_2d(np.asarray(p,float))-C0;x=p[:,0]*cy-p[:,2]*sy;z=p[:,0]*sy+p[:,2]*cy;y=p[:,1]*cp-z*sp;z=p[:,1]*sp+z*cp+D;return np.stack([W/2+f*x/z,H/2+30+f*y/z],1),z
    im=np.zeros((H,W,3),np.float32);r_=np.random.default_rng(3);n=900;splat(im,r_.random(n)*W,r_.random(n)*H,.5*r_.random(n)**-.6*.7,np.ones((n,3),np.float32)*np.array([.7,.85,1.1],np.float32),np.full(n,.7))
    s=.40;sq=lambda z:[(-s*z,-s*z,z),(s*z,-s*z,z),(s*z,s*z,z),(-s*z,s*z,z)];u2=ss(a+1.0,a+3.0,t);u4=ss(q('c2',1),q('c2',1)+1.4,t)
    rs=.40*2*(D1/(WX1-WX0))
    P=[((0,0,1.5),1.)]+[((sx*s*1.5,sy_*s*1.5,3.0),u4) for sx in(-1,1) for sy_ in(-1,1)]
    P=[((p[0],p[1],p[2]),g) for p,g in P]
    X=[];Y=[];R=[];Z=[]
    for p,g in P:
        if g<=0:continue
        xy,z=pj(p);X.append(xy[0,0]);Y.append(xy[0,1]);R.append(f*rs*1.5/z[0]*g**.6);Z.append(z[0])
    o=np.argsort(-np.array(Z));cov=np.zeros((H,W),np.float32);X,Y,R=[np.array(v)[o] for v in(X,Y,R)];c=np.tile((np.array(STARTINT)*1.0).astype(np.float32),(len(X),1));discs(im,cov,X,Y,R,c,suntex(),np.arange(len(X))*.31,np.arange(len(X))*.17)
    y=tone(bloom(im,.22,.12),1.05);ed=(.45,.70,1.)
    e0=pj((0,0,0))[0][0];z1=1.5
    for zz,al,wd in((1.5,1.,3),(3.0,u2,3)):
        p=pj(sq(zz))[0];m=np.zeros((H,W),np.uint8);cv2.fillPoly(m,[np.round(p*16).astype(np.int32)],255,cv2.LINE_AA,4);y+=(m.astype(np.float32)/255*.055*al)[...,None]*np.array(ed,np.float32);line(y,p,ed,.9*al,wd,True)
    far=lerp(1.5,3.0,u2);p=pj(sq(far))[0]
    for c_ in p:line(y,[e0,c_],ed,.42,2)
    if u2>.02:
        g=pj([(0,-s*3,3),(0,s*3,3)])[0];line(y,g,ed,.35*u4,2);g=pj([(-s*3,0,3),(s*3,0,3)])[0];line(y,g,ed,.35*u4,2)
    cv2.circle(y,(int(e0[0]),int(e0[1])),9,(.98,.98,1.),-1,cv2.LINE_AA)
    p1=pj(sq(1.5))[0];p2=pj(sq(3.))[0];o=[("your eye",e0[0],e0[1]+48,32,'i',1,SOFT,'c'),("distance 1",p1[:,0].mean(),p1[:,1].max()+46,32,'i',1,SOFT,'c'),("1 star",p1[:,0].mean(),p1[:,1].min()-44,40,'ib',1,WARM,'c'),("distance 2: four times the area",p2[:,0].mean(),p2[:,1].max()+50,32,'i',u2,SOFT,'c'),("4 stars",p2[:,0].mean(),p2[:,1].min()-46,40,'ib',u4,WARM,'c')]
    return grain(y,int(t*24)),o
def s_win2(t):
    L=layers();a=q('c2',2)-.25;TX=1060
    if t<q('c3')+.2:
        # swap between the single star and the four small ones
        u=ss(a+.9,a+1.5,t);x,y,r,c,rx=L[1];im,f=winframe(t,x,y,r,c*1.05,rx=rx);al=1-ss(q('c3')-.4,q('c3')+.1,t)
        i0=12;P1=(TX+82,400);o=[("4 × ¼ = 1",TX,560,84,'ib',al*ss(a+.7,a+1.2,t),WARM,'l'),("the same light as one star up close",TX,650,36,'i',al*ss(q('c2',3)-.2,q('c2',3)+.3,t),SOFT,'l')]
        return fin(im,t,1.15,.12,.07),o
    b=q('c3');n=lin(t,[b+.2,q('c3',0,1),q('c3',1,1)-.7,q('c3',1,1)+.2],[1.6,5,17.5,18]);X=[];nn=int(math.ceil(n))
    for j in range(nn)[::-1]:
        x,y,r,c,rx=L[j];g=1. if j<nn-1 else ss(0,1,n-(nn-1));X.append((x,y,r*g**.5,c*1.05,rx))
    x,y,r,c,rx=[np.concatenate(v) for v in zip(*X)];im,f=winframe(t,x,y,r,c,rx=rx);al=ss(b+.2,b+.7,t);cv=lerp(covex(max(nn-1,0)),covex(nn),ss(0,1,n-(nn-1)))
    fl=int(min(18,max(1,math.floor(n+.02))));im*=1/(1+.35*f)
    return fin(im,t,1.15,.12,.07),[(f"{max(2,fl)} layers of stars",TX,450,60,'ib',al,WARM,'l'),(f"{100*cv:.0f}% of the window covered" if cv<.985 else f"{min(99,100*cv):.0f}% of the window covered",TX,535,38,'i',al,SOFT,'l'),("each layer adds the same light, near or far",TX,600,32,'i',al*(1-ss(q('c3',1),q('c3',1)+.6,t)),DIM,'l')]
# ------------------------------------------------ S4 the real sky
SUNL=1.96e9  # cd/m2, average brightness of the Sun's disc
def reach(t):
    r0=q('d1',1);moon=math.log10(LAM*4.1e-11);day=math.log10(LAM*1.6e-5)
    return lin(t,[r0,q('d2'),q('d2',0,1),q('d2',0,1)+.9,q('d3',0,.5) if 0 else q('d3')+1.2,q('d3',0,1)+.3,q('d4')+.4,q('d4',1)+3.2,q('d4',1,1)+.4],[4.0,13.3,moon,moon+.15,day-.35,day,day+.25,25.0,26.])
def num(e):
    v=10**e
    if e<6:return f"{v:,.0f}" if v<1e4 else f"{round(v,-3):,.0f}"
    N=[(24,'trillion trillion'),(21,'billion trillion'),(18,'million trillion'),(15,'thousand trillion'),(12,'trillion'),(9,'billion'),(6,'million')]
    for p,n in N:
        if e>=p:
            x=10**(e-p);return (f"{x:.0f}" if x<9.95 else f"{int(round(x,-1 if x<99.5 else -2))}")+' '+n
def skylev(e):return 1-math.exp(-10**(e-math.log10(LAM)))
def s_fill(t):
    L=lake('w');a=q('d1')-.6;e=reach(t);f=skylev(e);z=1.03+.10*ss(a,q('d4',2),t);M,k=L.view(z,.5,.52)
    lum=SUNL*f     # sky brightness, cd/m2
    # the camera adapts, but less than fully: display level rises with the logarithm of the true brightness
    lv=float(np.interp(math.log10(max(lum,1e-9)),[-5,-3,-1.5,-1.1,0,2,4.4,4.7,6.2,7.7,9.3],[0,.0012,.040,.075,.115,.24,.85,1.0,1.9,5.5,16]))
    star=1-.0*f;im=L(M,k,sky=NIGHT*(1-ss(-3,-1,math.log10(max(lum,1e-9))))+lv,skyc=np.array([.95,1,1.10],np.float32)*(1-ss(-1,4,math.log10(max(lum,1e-9))))+(SUNC*.45+.55)*ss(-1,4,math.log10(max(lum,1e-9))),stars=1.,lan=1/(1+lv*14),t=t)
    im_=fin(im,t,1.25,.10,.06)
    # steam at the end
    st=ss(q('d4',2)-.2,q('d4',3),t)
    if st>0:
        n=fbm2(1024,51,1.9);yy,xx=np.mgrid[0:H,0:W].astype(np.float32);m=cv2.remap(n,(xx*.42+t*14)%1024,(yy*.55+t*150)%1024,cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP);m2=cv2.remap(fbm2(1024,52,1.7),(xx*.8-t*20)%1024,(yy*.9+t*230)%1024,cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP)
        g=np.clip((yy/H-.46)/.4,0,1);al=np.clip(st*1.5*g+.24*(m+.6*m2)*g*st*1.6,0,1);wh=ss(q('d4',3)-.2,q('d4',3,1)+.2,t);al=np.maximum(al,wh);im_=im_*(1-al[...,None])+al[...,None]*np.array([1,.985,.95],np.float32)
    dark=lv<.30;o=ss(q('d1',1)-.2,q('d1',1)+.4,t)*(1-ss(q('d4',2)-.4,q('d4',2)+.1,t))
    pc=100*f;ps=f"{pc:.0f}%" if pc>=1 else ("less than 1%")
    if pc>98.9:ps='99%+'
    ink=(1,1,1) if lv<.42 else (.10,.09,.08);ak=(1,1,1) if lv<.42 else (.16,.14,.12);sh=.55 if lv<.42 else 0
    T=[("We can see stars out to",96,96,30,'i',o,ak,'l',sh),(num(e)+" light-years",96,152,56,'ib',o,ink,'l',sh),("sky covered by stars: "+ps,96,214,30,'i',o,ak,'l',sh),("An imagined universe: endless, unchanging, filled with stars like the Sun",96,H-60,26,'i',o,(1,1,1) if lv<3 else ak,'l',.75 if lv<3 else 0)]
    return im_,T
# ------------------------------------------------ S5 dust
def s_real(t):
    L=lake('c');M,k=L.view(1.18+.01*(t-q('e1')),.5,.42);return fin(L(M,k,sky=NIGHT,skyc=NC,t=t),t,1.25),[]
def s_dust(t):
    a=q('e2')-.4;S=suns(tau=5.,near=.35,rad=.030,seed=5);im,_=S.draw(adv=.02*(t-a)*.3,yaw=.012*(t-a)*.3)
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32);p=(t-a)*7;s=lambda sd,sc,dx,pw:cv2.remap(fbm2(1024,sd,pw),(xx*sc+dx)%1024,(yy*sc+dx*.3)%1024,cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP)
    wx=s(61,.28,p*.5,1.9);X=(xx-W/2)/960;Y=(yy-H/2)/540;d=1.95-1.35*np.sqrt((X*.92)**2+(Y*1.05)**2)+.42*wx+.30*s(62,.62,p*.8,1.7)+.10*s(63,1.6,p,1.4);sl=1-ss(a+.3,a+2.0,t);d=d-2.6*sl;tau=np.clip(d,0,None)**1.5*4.2
    T=math.exp(lin(t,[a,q('e2',2),q('e2',3),q('e2',3,1)-1.5,q('e2',3,1)-.4],[math.log(300),math.log(300),math.log(1100),math.log(4300),math.log(5700)]))
    # surface brightness of the dust relative to the stars, sigma T^4, in the display's band via Planck at 550 nm
    pl=lambda T:1/math.expm1(1.4388e7/(550*T));B=pl(T)/pl(5700);disp=B**.42;c=bb(T);c=c/c.max()*(1 if T>1400 else (T/1400)**2);hw=ss(3000,5200,T);gl=((c*(1-hw)+hw*np.array([1.,.80,.52]))*np.array([1.,.93,.80])*disp*2.0)
    shade=.030*(1+.5*np.clip(s(64,1.1,p,1.5),-1.5,2))[...,None]*np.array([1.,.72,.5],np.float32);rim=np.exp(-((tau-.55)/.45)**2)[...,None]*.12*np.array([1,.66,.36],np.float32)*(1-ss(900,3000,T))
    tr=np.exp(-tau)[...,None];tex=1+.05*np.clip(s(65,.9,p,1.5),-2,2)[...,None]
    im=im*tr+(1-tr)*((shade+rim)*(1-ss(1500,4500,T))+gl*tex)
    al=ss(q('e2',1)-.1,q('e2',1)+.4,t)*(1-ss(q('e2',2)-.3,q('e2',2),t));a2=ss(q('e2',2)+.2,q('e2',2)+.8,t)*(1-ss(q('e2',3,1)-.1,q('e2',3,1)+.4,t))
    ink=(1,1,1) if T<2100 else (.08,.05,.03)
    return fin(im,t,1.,.13,.08),[("Heinrich Olbers, 1823",W/2,H/2-20,58,'s',al,(1,.93,.80),'c'),("\u201cdust blocks the light\u201d".replace('\u201c','').replace('\u201d',''),W/2,H/2+48,34,'i',al,SOFT,'c'),((f"dust: {round(T-273,-2):,.0f} °C" if T<2000 else f"the dust, now vapour: {round(T-273,-2):,.0f} °C"),W/2,H/2,52,'ib',a2,ink,'c',.5 if T<2100 else 0)]
# ------------------------------------------------ S6 Poe
def s_poe(t):
    if 'b' not in _w:_w['b']=np.load(PL+'book.npy').astype(np.float32)
    b=_w['b'];a=q('f1')-.5;h,w=b.shape[:2];z=1.02+.16*ss(a-1,q('f2')+1,t);k=W/w*z;cx,cy=lerp(.5,.485,ss(a,q('f2'),t))*w,lerp(.5,.56,ss(a,q('f2'),t))*h
    im=cv2.warpAffine(b,np.float32([[k,0,W/2-k*cx],[0,k,H/2-k*cy]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)*(1+.03*math.sin(t*9)+.03*math.sin(t*13.7))
    al=ss(q('f1',1)+.2,q('f1',1)+.8,t);return fin(im,t,1.45,.08,.05),[("Edgar Allan Poe, Eureka, 1848",W-90,H-70,38,'s',al,(1,.92,.78),'r')]
# ------------------------------------------------ S7 bubble
_bu={}
_zs={}
def zoomstars(im,lh,amt,seed=1,n=7000):
    "an endless scatter of far lights that looks the same at every scale (layers fade in and out as the view grows)"
    if not _zs:r=np.random.default_rng(seed);_zs['p']=[(r.uniform(-1,1,n),r.uniform(-1,1,n),np.minimum(r.random(n)**-.6,9),(lambda c:(c/c.max(1,keepdims=True)).astype(np.float32))(bbv(np.clip(r.normal(5600,1200,n),3300,11000)))) for _ in range(5)]
    for k in range(int(math.floor(lh))-1,int(math.floor(lh))+3):
        u=lh-k            # layer of size 10^k metres-or-light-years: visible while the view is 0.05 to 1 times its size
        a=ss(-1.15,-.55,u)*(1-ss(-.15,.0,u))
        if a<=0:continue
        x,y,f,c=_zs['p'][k%5];s=10**(-u)*W/2;X=W/2+x*s;Y=H/2+y*s;m=(X>0)&(X<W)&(Y>0)&(Y<H);splat(im,X[m],Y[m],(f[m]*3.2*a*amt).astype(np.float64),c[m],np.full(m.sum(),.8))
def bub():
    if not _bu:
        r=np.random.default_rng(77);n=52000;R=3.4*r.random(n)**(1/3);v=r.normal(size=(n,3));v/=np.linalg.norm(v,axis=1,keepdims=True);k=R>.03;_bu['p']=(v*R[:,None])[k];_bu['r']=R[k];T=np.clip(r.normal(5600,1100,k.sum()),3300,11000);c=bbv(T);_bu['c']=(c/c.max(1,keepdims=True)).astype(np.float32);_bu['f']=(.5+r.random(k.sum())**-.45*.6).clip(0,4)
    return _bu
def s_bub(t):
    B=bub();a=q('f2')-.4;t1=q('f2',2)+.9;t2=q('f3')-.3;ct=lin(t,[t1,t2],[0,1.])if t<t2 else 1.;on=ss(q('f2',2)-.1,q('f2',2)+.8,t)
    out=ss(q('f4')+.2,q('f4',1)+3.9,t);dist=2.75*10**(14.46*clamp((t-q('f4')-.2)/(q('f4',1,1)-.9-q('f4')-.2))**1.2) if t>q('f4')+.2 else 2.75
    yaw=.10*(t-a)*.8;pit=.32;cy,sy=math.cos(yaw),math.sin(yaw);cp,sp=math.cos(pit),math.sin(pit);p=B['p'];x=p[:,0]*cy-p[:,2]*sy;z=p[:,0]*sy+p[:,2]*cy;y=p[:,1]*cp-z*sp;z=p[:,1]*sp+z*cp+dist;f=1050.;im=np.zeros((H,W,3),np.float32)
    if dist<60:
        k=(z>.12);X=W/2+f*x[k]/z[k];Y=H/2+f*y[k]/z[k];r=B['r'][k];seen=np.clip((ct-r)/.012,0,1);fl=np.exp(-np.clip((ct-r)/.05,0,9))*seen*(ct<.999)
        L=(1/np.maximum(z[k],.5)**2)*B['f'][k];g=seen*(1.+2.2*fl);dimc=np.array([.30,.42,.75],np.float32);c=B['c'][k]*g[:,None].astype(np.float32)+dimc*((1-seen)*.13*on*(1-ss(3.,5.5,dist)))[:,None].astype(np.float32);sg=np.clip(1.15/np.sqrt(np.maximum(z[k],.3)),.62,2.1)
        splat(im,X,Y,(L*30).astype(np.float64),c.astype(np.float32),sg)
    Rp=ct
    if ct>.004:
        rr=f*Rp/math.sqrt(max(dist**2-Rp**2,1e-6)) if dist>Rp*1.01 else 5000
        if rr>.8:
            yy,xx=np.mgrid[0:H,0:W].astype(np.float32);d=np.sqrt((xx-W/2)**2+(yy-H/2)**2)/rr;lim=np.where(d<1,(1/np.sqrt(np.maximum(1-d*d,.004))-1)*.030,0)+np.exp(-np.abs(d-1)*rr/2.2)*.42+np.exp(-np.abs(d-1)*rr/16)*.05;im+=(lim*np.array([.36,.66,1.05],np.float32)[:,None,None]).transpose(1,2,0)*1.0
        else:pass
        if rr<14:splat(im,np.array([W/2.]),np.array([H/2.]),np.array([60.]),np.array([[.4,.7,1.1]],np.float32),np.array([1.6]))
    # zoomed out: the wall of stars closes in at the far edge of view
    e=math.log10(max(dist*AGE,1));w=0.
    if dist>3.2:zoomstars(im,e,1.6*ss(math.log10(4*AGE),math.log10(40*AGE),e))
    if out>0:
        yy,xx=np.mgrid[0:H,0:W].astype(np.float32);d=np.sqrt((xx-W/2)**2+(yy-H/2)**2)/f*dist*AGE;w=1-np.exp(-d/LAM);im+=w[...,None]*np.array(STARTINT,np.float32)*.8*np.array([1,.9,.74],np.float32)
        if dist*AGE*.2>1e13 and e<24.8:
            pass
    splat(im,np.array([W/2.]),np.array([H/2.]),np.array([34.]),np.array([[.75,.95,1.2]],np.float32),np.array([1.9]))
    yr=ct*13.8;lab=ss(q('f2',2)+.3,q('f2',2)+.9,t)*(1-ss(q('f4')-.2,q('f4')+.3,t));o=[("you",W/2+18,H/2+34,28,'i',ss(a+.3,a+.9,t)*(1-ss(q('f4',0,1),q('f4',1),t))*(1-ss(10.7,11.1,e)),(.75,.90,1),'l'),(f"{yr:.1f} billion years",96,120,58,'ib',lab,(1,1,1),'l'),("since the stars switched on",96,178,30,'i',lab,DIM,'l'),("bright: light has reached us      dim: still on its way",96,H-64,28,'i',lab*ss(t1+.5,t1+1,t),DIM,'l')]
    a1=ss(q('f2',1),q('f2',1)+.5,t)*(1-ss(q('f2',2)-.3,q('f2',2)+.1,t));o+=[("age of the universe",96,178,30,'i',a1,DIM,'l'),("13.8 billion years",96,120,58,'ib',a1,(1,1,1),'l')]
    a2=ss(q('f3',1),q('f3',1)+.6,t)*(1-ss(q('f4')-.2,q('f4')+.3,t));o+=[("Expanding space also dims starlight, by roughly half.",W-96,H-104,28,'i',a2,DIM,'r'),("Age does most of the work.",W-96,H-64,28,'i',a2,DIM,'r')]
    a3=ss(q('f4')+.6,q('f4')+1.2,t);e2=e+math.log10(W/2/f);inkb=ss(24.35,24.7,e);wi=(1,1,1) if inkb<.5 else (.10,.08,.05);sh_=.5 if inkb<.5 else 0;nk=1-4*inkb*(1-inkb)*.6;o+=[("distance to the edge of the picture",96,96,30,'i',a3*nk,DIM if inkb<.5 else wi,'l',sh_),(num(e2)+" light-years",96,152,56,'ib',a3*nk,wi,'l',sh_),("our bubble",W/2,H/2+56,28,'i',a3*ss(11.2,11.8,e)*(1-ss(24.3,24.8,e)),(.6,.82,1),'c'),("out here, most lines of sight have finally met a star",96,214,30,'i',ss(24.8,25.0,e),wi,'l',0)]
    return fin(im,t,1.1,.20,.10),o
# ------------------------------------------------ S8 one step into the forest: straight up, looking down
NEP=30.07*1.496e11
WALL=.75*LAM/AGE   # metres
_st={}
def earth():
    if 'e' not in _st:
        from PIL import Image as I;_st['e']=(np.asarray(I.open(_ROOT+'/arch/cmb-afterglow/web0/tex/earth-blue-marble.jpg').convert('RGB').resize((2048,1024),3),np.float32)/255)**2.2
        gr=np.array([.075,.105,.030],np.float32);r=np.random.default_rng(5);n0=fbm2(1024,70,1.0);n1=fbm2(1024,75,.55);_st['g']=(np.array([.070,.098,.030])*(1+.30*n0+.30*n1)[...,None]*(1+.10*fbm2(1024,71,1.5)[...,None]*np.array([1,.1,-.4]))).astype(np.float32).clip(.006,1)
    return _st
def s_step(t):
    a=q('f4',2)-.3;S=earth();u=ss(0,1,(t-a-2.2)/(q('f4',2,1)-.5-a-2.2));lh=lerp(math.log10(4.2),math.log10(WALL*2.5),(clamp((t-a-2.0)/(q('f4',2,1)-1.0-a-2.0)))**1.0);hw=10**lh  # half width of view, metres
    px=W/2/hw;im=np.zeros((H,W,3),np.float32);yy,xx=np.mgrid[0:H,0:W].astype(np.float32);X=(xx-W/2);Y=(yy-H/2);o=[];RE=6.371e6
    r_=np.random.default_rng(3);n=1500;sv=ss(7.2,8.2,lh);
    if sv>0:splat(im,r_.random(n)*W,r_.random(n)*H,.45*r_.random(n)**-.6*sv,np.ones((n,3),np.float32)*np.array([.7,.85,1.1],np.float32),np.full(n,.7))
    if lh<9.6:
        Rp=RE*px;d=np.sqrt(X*X+Y*Y)/Rp;ins=d<1
        g=np.zeros_like(im)
        if lh<6.6:
            # ground: fractal grass texture, blended between octaves so it never shows a scale of its own
            for k in range(-2,8):
                sc=10.**k;w_=max(0,1-abs(lh-.6-k));
                if w_>0:m=1024/(sc*6.);g+=w_*np.stack([cv2.remap(S['g'][...,c],((X/px*m)%1024).astype(np.float32),((Y/px*m)%1024).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP) for c in range(3)],-1)
        ew=ss(4.6,6.3,lh);
        if ew>0:
            la0,lo0=math.radians(46),math.radians(8);rr=np.minimum(d,1);cc=np.arcsin(rr);sc_,cc_=np.sin(cc),np.cos(cc);rho=np.maximum(d,1e-6);lat=np.arcsin(np.clip(cc_*math.sin(la0)-Y/Rp*sc_*math.cos(la0)/rho,-1,1));lon=lo0+np.arctan2(X/Rp*sc_,rho*math.cos(la0)*cc_+Y/Rp*math.sin(la0)*sc_);tu=((lon/(2*math.pi)+.5)%1*2048).astype(np.float32);tv=((.5-lat/math.pi)*1023).astype(np.float32);E=cv2.remap(S['e'],tu,tv,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)*(.35+.75*np.clip(cc_+.25*X/Rp,0,1))[...,None]*1.5;g=g*(1-ew)+E*ew
        cv=np.clip((1-d)*Rp+.5,0,1)[...,None];im=im*(1-cv)+g*cv;im+=(np.exp(-np.clip(d-1,0,9)*60)*(d>=1)*.35)[...,None]*np.array([.3,.6,1.2],np.float32)*ss(5.5,6.8,lh)
    y=fin(im,t,1.25,.10,.05);OR=[("Neptune\u2019s orbit",NEP,(.45,.65,1.)),("Earth\u2019s orbit",1.496e11,(.65,.82,1.))]
    for nm,R,c in OR:
        rp=R*px;al=ss(6,30,rp)*(1-ss(1500,4000,rp))
        if al>0:
            th=np.linspace(0,2*math.pi,240);line(y,np.stack([W/2+rp*np.cos(th),H/2+rp*np.sin(th)],1),c,al,2,True);o.append((nm,W/2,H/2-rp-28,28,'i',al*ss(40,90,rp)*(1-ss(430,520,rp)),c,'c'))
    if lh>11.2:
        yb=np.zeros((H,W,3),np.float32);splat(yb,np.array([W/2.]),np.array([H/2.]),np.array([90.]),SUNC[None],np.array([2.2]));y=np.clip(y+tone(bloom(yb,.4,.2),1.),0,1)
    # the step
    al=1-ss(1.0,1.8,lh)
    if al>0:
        L=.75*px;x0=W/2-L/2;line(y,[(x0,H/2),(x0+L,H/2)],(1,.9,.6),al,5);[line(y,[(x,H/2-16),(x,H/2+16)],(1,.9,.6),al,5) for x in(x0,x0+L)];o.append(("one step",W/2,H/2-48,36,'ib',al*ss(a+.2,a+.7,t),(1,.93,.7),'c'));o.append(("= 13.8 billion light-years",W/2,H/2+56,30,'i',al*ss(a+.6,a+1.1,t),SOFT,'c'))
    # wall of trees, drawn from above as a ring of crowns
    rp=WALL*px;al=ss(14.0,14.5,lh)
    if al>0:
        if 'ty' not in _st:r=np.random.default_rng(6);n=5200;_st['th']=r.random(n)*2*math.pi;_st['ty']=r.exponential(.22,n);_st['tr']=r.uniform(.010,.022,n);_st['tc']=r.uniform(.6,1.35,n)
        rr=rp*(1+_st['ty']);x=W/2+rr*np.cos(_st['th']);yy_=H/2+rr*np.sin(_st['th'])
        for i in np.argsort(-_st['ty']):
            if -40<x[i]<W+40 and -40<yy_[i]<H+40:
                r=max(2,_st['tr'][i]*rp);c=_st['tc'][i];p=(int(x[i]*16),int(yy_[i]*16));v=np.array([.20,.36,.13])*c;v=tuple(float(k)*al for k in v);cv2.circle(y,p,int(r*16),tuple(k*.45 for k in v),-1,cv2.LINE_AA,4);cv2.circle(y,(p[0]-int(r*3),p[1]-int(r*4)),int(r*11),v,-1,cv2.LINE_AA,4)
        o.append(("the wall of trees",W/2,H/2-rp*.62,36,'ib',al,(.72,.95,.58),'c'));o.append(("Neptune\u2019s orbit is this dot",W/2,H/2+52,28,'i',ss(14.2,14.6,lh),(.6,.78,1),'c'))
    return y,o
# ------------------------------------------------ S9 stars burn out
def s_burn(t):
    L=lake('w');a=q('f5')-.3;b=q('f5',1,1)+.6;e=lin(t,[a+.4,b-.6],[9.0,14.6]);M,k=L.view(1.46-.012*(t-a),.5,.355)
    if 'o' not in L.__dict__:r=np.random.default_rng(4);L.o=r.random(len(L.sx))
    # more stars end early (massive ones), the last red dwarfs near ten trillion years
    life=8.6+4.6*L.o**.8;X=M[0,0]*L.sx+M[0,2];Y=M[1,1]*L.sy+M[1,2];dim=1-np.clip((e-life)/.25,0,1)
    red=ss(10.5,12.5,e);v=10**e;al=ss(a+.3,a+.8,t);tx=("%d billion"%round(10**(e-9)) if e<10 else "%d billion"%round(10**(e-9),-1) if e<11 else "%d billion"%round(10**(e-9),-2) if e<12 else "%d trillion"%round(10**(e-12)) if e<13 else "%d trillion"%round(10**(e-12),-1))
    return fin(L(M,k,sky=NIGHT*(1-.5*ss(11,13,e)),skyc=NC,t=t,dim=dim,redden=.75*red,mw=1-ss(10,12.8,e),lan=0),t,1.25),[(tx+" years from now",96,120,56,'ib',al*(e<14.4 and 1 or 1),(1,1,1),'l'),("needed to fill the sky: about 10 trillion trillion years",96,178,30,'i',ss(q('f5',1),q('f5',1)+.6,t),DIM,'l')]
# ------------------------------------------------ S10 looking back
_ga={}
def gals():
    if not _ga:
        r=np.random.default_rng(15);N=200;S=[];g=np.linspace(-1,1,N).astype(np.float32);X,Y=np.meshgrid(g,g);ns=[fbm2(512,90+i,1.3) for i in range(4)]
        for k in range(26):
            R=np.sqrt(X*X+Y*Y)+1e-4;th=np.arctan2(Y,X);n=ns[k%4][k*9:k*9+N,k*7:k*7+N];w=np.clip((1-R)/.25,0,1)
            if k%4!=3:
                pit=r.uniform(2.2,4.2);m=2 if r.random()<.75 else 3;arm=.5+.5*np.cos(m*(th-pit*np.log(R*6+.3))+.55*n);arm=arm**2.2;disk=np.exp(-R/.24)*(0.30+1.5*arm*np.clip(R*5,0,1))*np.clip(1+.40*n,.1,3);bul=np.exp(-(R/.085)**1.3)*2.2
                kn=np.clip(n*arm-1.0,0,3)*np.exp(-R/.3)*.55;im=disk[...,None]*np.array([.62,.80,1.15])+bul[...,None]*np.array([1.15,.86,.55])+kn[...,None]*np.array([1.0,.5,.75])
            else:b=np.exp(-(R/.14)**.62*1.2)*4.;im=b[...,None]*np.array([1.1,.82,.55])
            S.append((im*w[...,None]).astype(np.float32))
        _ga['C']=[]
        for k in range(8):
            R=np.sqrt(X*X+Y*Y);im=np.zeros((N,N));
            for _ in range(r.integers(3,8)):a_,b_=r.normal(0,.17,2);im+=r.uniform(.4,1.6)*np.exp(-((X-a_)**2+(Y-b_)**2)/(2*r.uniform(.035,.10)**2))
            im=(im+.5*np.exp(-R/.2))*np.clip((1-R)/.3,0,1);_ga['C'].append((im[...,None]*np.array([.85,.92,1.1])).astype(np.float32))
        _ga['S']=S;n=2700;_ga['z']=np.sort(46*r.random(n)**(1/3)+.6)[::-1];_ga['x']=r.uniform(-1.3,1.3,n);_ga['y']=r.uniform(-.8,.8,n);_ga['k']=r.integers(0,26,n);_ga['i']=r.uniform(.25,1,n);_ga['a']=r.uniform(0,6.28,n);_ga['s']=r.uniform(.5,1.35,n)
        n=5200;_ga['sz']=r.uniform(.05,9,n);_ga['sx']=r.uniform(-1.3,1.3,n);_ga['sy']=r.uniform(-.8,.8,n);T=np.clip(r.normal(5600,1500,n),3200,12000);c=bbv(T);_ga['sc']=(c/c.max(1,keepdims=True)).astype(np.float32);_ga['sf']=np.minimum(r.random(n)**-.7,22)
    return _ga
FOGC=bb(2970);FOGC=FOGC/FOGC.max()*np.array([1,.80,.50])
def fog(t,lvl,zoom=1.):
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32);p=t*22;s=lambda sd,sc,dx,pw:cv2.remap(fbm2(1024,sd,pw),((xx-W/2)*sc/zoom+512+dx)%1024,((yy-H/2)*sc/zoom+512+dx*.4)%1024,cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP)
    n=.55*s(81,.30,p*.4,2.0)+.35*s(82,.62,-p*.5,1.8)+.12*s(83,1.3,p*.3,1.5);return np.clip(1+.16*n,.4,1.7)[...,None]*np.array(FOGC,np.float32)*lvl
def look(t):
    "position along the look-back trip; returns camera depth and years"
    return lin(t,[q('g1',1)-.2,q('g1',2),q('g1',3),q('g1',3,1),q('g1',4),q('g1',4,1),q('g1',5)+1.4],[0,3.,13.,31.,40,46.5,52.])
def s_back(t):
    G=gals();a=q('g1')-.4;zc=look(t);im=np.zeros((H,W,3),np.float32);f=1150.
    # nearby stars of our own galaxy stream past first
    z=G['sz']-zc*3.0;k=z>.04
    if k.any():
        x=W/2+f*(G['sx']*G['sz'])[k]/z[k]*1.0;y=H/2+f*(G['sy']*G['sz'])[k]/z[k];m=(abs(x-W/2)<1100)&(abs(y-H/2)<700)&(np.hypot(x-W/2,y-H/2)>60*ss(q('g1',1)+2,q('g1',1),t)*0+0);fl=np.minimum(G['sf'][k]*1.5/np.maximum(z[k],.35)**.7,60);splat(im,x[m],y[m],fl[m].astype(np.float64)*(1+0*a),G['sc'][k][m],np.clip(.62+.18/np.sqrt(z[k][m]),.6,1.6))
    gz=G['z']+3.2;ap=ss(q('g1',1)+.1,q('g1',2)+.3,t)
    for i in range(len(gz)):
        z=gz[i]-zc
        if z<.35 or z>26:continue
        den=1-ss(36,48,gz[i])     # galaxies thin out toward the first few hundred million years
        if (i*.618)%1>den:continue
        x=W/2+f*G['x'][i]*gz[i]/z;y=H/2+f*G['y'][i]*gz[i]/z;R=f*.30*G['s'][i]/z*(1-.55*ss(12,42,gz[i]))
        if x<-R or x>W+R or y<-R or y>H+R or R<.5:continue
        b=1.0*ap*(1-ss(15,26,z))*ss(.35,1.1,z);rd=ss(8,42,gz[i]);tint=np.array([1+.1*rd,1-.36*rd,1-.68*rd],np.float32)
        if R<3:splat(im,np.array([x]),np.array([y]),np.array([b*R*R*3.]),tint[None],np.array([max(.7,R*.5)]));continue
        s=G['S'][G['k'][i]] if gz[i]<27+(i%7) else G['C'][i%8];ca,sa=math.cos(G['a'][i]),math.sin(G['a'][i]);q_=R/100.;M=np.array([[ca*q_,-sa*G['i'][i]*q_,0],[sa*q_,ca*G['i'][i]*q_,0]]);M[:,2]=[R*1.02,R*1.02]-M[:,:2]@[100,100];n=int(2.04*R)+1
        if n>1400:continue
        # shift so that the sprite lands on sub-pixel position
        x0,y0=int(math.floor(x-R*1.02)),int(math.floor(y-R*1.02));M[0,2]+=x-R*1.02-x0;M[1,2]+=y-R*1.02-y0;P=cv2.warpAffine(s,M.astype(np.float32),(n+1,n+1),flags=cv2.INTER_LINEAR if q_>.6 else cv2.INTER_AREA);a0,b0,a1,b1=max(0,x0),max(0,y0),min(W,x0+n+1),min(H,y0+n+1);im[b0:b1,a0:a1]+=P[b0-y0:b1-y0,a0-x0:a1-x0]*b*tint
    # the first stars: a few hot blue-white sparks, alone in the dark
    fs=ss(q('g1',4)-.5,q('g1',4)+.5,t)*(1-ss(q('g1',5)+.2,q('g1',5)+1.4,t))
    if fs>0:
        r=np.random.default_rng(2);n=46;z=r.uniform(4,20,n)-(t-q('g1',4))*2.2;k=z>.5;x=W/2+f*r.uniform(-1,1,n)*9/z;y=H/2+f*r.uniform(-.6,.6,n)*9/z;splat(im,x[k],y[k],(fs*420/z[k])*1.,np.tile(np.array([[.72,.86,1.3]],np.float32),(k.sum(),1)),np.clip(9/z[k],1.,3.4))
    fg=ss(q('g1',5)+.2,q('g1',5)+3.2,t)
    if fg>0:im+=fog(t,.80*fg**1.6,.7+.5*fg)
    yrs=[(q('g1',2),0),(q('g1',3),6e9),(q('g1',3,1),13.4e9),(q('g1',4),13.55e9),(q('g1',4,1),13.65e9),(q('g1',5)+1.2,13.7e9),(q('g1',5)+3.,13.8e9)]
    al=ss(q('g1',2),q('g1',2)+.5,t)*(1-ss(q('g1',5,1)+.3,q('g1',5,1)+.8,t));v=lin(t,[a_ for a_,_ in yrs],[b_ for _,b_ in yrs])/1e9;tx=f"{v:.1f} billion years ago" if v>=.05 else "now"
    fo=ss(q('g1',5)+2.4,q('g1',5)+3.,t)*(1-ss(q('g1',5,1)+.3,q('g1',5,1)+.8,t));ink=(1,1,1) if fg<.75 else (.16,.05,.01);sh=.55 if fg<.75 else .0
    return fin(im,t,1.05,.17,.10),[(tx,96,120,56,'ib',al,ink,'l',sh),("light that set out then is arriving now",96,178,30,'i',al,DIM if fg<.75 else ink,'l',sh),("glowing fog of the young universe, about 3,000 kelvin",96,H-70,34,'i',fo,ink,'l',sh)]
def s_orange(t):
    a=q('g2')-.4;L=lake('w');M,k=L.view(1.04+.006*(t-a),.5,.5);u=ss(a,q('g2',0,1)+.2,t);lv=lerp(NIGHT,1.0,u**2.2);c=np.array(FOGC,np.float32)*u+np.array(NC,np.float32)*(1-u)
    ex=None
    al=ss(q('g2',1),q('g2',1)+.5,t);return fin(L(M,k,sky=lv,skyc=c,stars=1,lan=1-.8*u,t=t),t,1.1,.08,.04),[("if that light had arrived unchanged",96,112,36,'ib',al,(1,1,1),'l'),("It would carry 3,000 times the heat of sunlight.",96,166,32,'i',al,(1,1,1),'l')]
# ------------------------------------------------ S12 stretching
def s_wave(t):
    a=q('g3')-.4;b0=q('g3',0)+1.6;b1=q('g3',1)+2.6;u=ss(b0,b1,t);s=1090**u;T=2970/s;lamp=2.898e-3/T*1e3 # mm, peak wavelength
    im=np.zeros((H,W,3),np.float32);yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
    im+=fog(t,.16*(1-ss(0,.14,u)))
    lamv=96*s**.36;am=120;ph=2*math.pi*((xx-W/2)/lamv)-(t-a)*2.2;yw=H/2-20+am*np.sin(ph)*np.exp(-((xx-W/2)/820)**4);sl=np.sqrt(1+(am*2*math.pi/lamv*np.cos(ph))**2);d=np.abs(yy-yw)/sl
    rd=ss(0,math.log(2.4),math.log(s));c=np.array(FOGC,np.float32)*(1-rd)+np.array([.95,.10,.02],np.float32)*rd;vis=1-ss(math.log(1.5),math.log(3.6),math.log(s));gh=np.array([.42,.50,.66],np.float32);col=c*vis+gh*(1-vis)*.55
    I=np.exp(-(d/3.6)**2)*1.5+np.exp(-(d/20)**1.3)*.10*(vis+.2);im+=I[...,None]*col.astype(np.float32)
    # space itself: a row of faint markers that spread apart
    r=np.random.default_rng(9);n=420;gx=r.uniform(-60,60,n);gy=r.uniform(-34,34,n);g=16*s**.36;x=W/2+gx*g;y=H/2+gy*g;k=(x>0)&(x<W)&(y>0)&(y<H);splat(im,x[k],y[k],np.full(k.sum(),5.),np.tile(np.array([[.45,.6,1.]],np.float32),(k.sum(),1)),np.full(k.sum(),1.1))
    nm="orange glow" if s<1.45 else "fading to deep red" if s<3 else "infrared, invisible" if lamp<1.0 else "microwaves, invisible";w_=f"{lamp:.3f} mm" if lamp<.1 else f"{lamp:.2f} mm" if lamp<1 else f"{lamp:.1f} mm"
    al=ss(a+.3,a+.9,t);return fin(im,t,1.1,.20,.10),[(f"stretched × {s:,.0f}" if s>=1.05 else "stretched × 1",96,120,56,'ib',al,(1,1,1),'l'),(nm,W/2,H/2+230,44,'ib',al,(1,.72,.42) if s<3 else (.72,.80,.95),'c'),("strongest at "+w_,W/2,H/2+292,32,'i',al,SOFT,'c'),("the wave is not drawn to scale",W-96,H-60,24,'i',al,DIM,'r')]
def s_micro(t):
    a=q('g4')-.4;L=lake('w');M,k=L.view(1.12-.008*(t-a),.5,.47);u=ss(a+.5,a+2.2,t);c=np.array([.50,.36,1.0],np.float32);lv=lerp(NIGHT,.62,u**1.6);al=ss(a+.5,a+1.0,t)
    return fin(L(M,k,sky=lv,skyc=c*u+np.array(NC,np.float32)*(1-u),stars=1-.9*u,lan=1-.75*u,mw=1-u,t=t),t,1.2,.08,.04),[("the Big Bang’s glow alone, in invented colour",96,112,36,'ib',al,(1,1,1),'l'),("Seen in microwaves, warm land and air would shine far brighter.",96,166,32,'i',al,(1,1,1),'l')]
def s_h1(t):
    a=q('h1')-.4;L=lake('c');M,k=L.view(1.05+.012*(t-a),.5,.47);return fin(L(M,k,sky=NIGHT,skyc=NC,t=t),t,1.25),[]
def s_end(t):
    a=q('h2')-.4;L=lake('w');u=ss(a,DUR-1,t);M,k=L.view(lerp(1.14,1.02,u),.5,lerp(.53,.50,u));f=1-ss(DUR-1.6,DUR-.2,t);y,o=fin(L(M,k,sky=NIGHT,skyc=NC,t=t)*f,t,1.25),[]
    al=ss(q('h2',1,1)+.5,q('h2',1,1)+1.3,t)*f;return y,[("Olbers\u2019 Paradox",W/2,300,92,'s',al,(1,.96,.88),'c')]
# ------------------------------------------------ edit: (name, fn, start, fade-in)
E=[("open",s_open,0,0),("close",s_close,q('a2')-.3,.7),("fly",s_fly,q('a2',1)-.1,.7),("blaze",s_blaze,q('a2',3)-.2,.6),("title",s_title,q('a3')-.25,.5),("forest",s_for,q('b1')-.7,.7),("wall",s_wall,q('b3')-.1,1.3),("win",s_win,q('c1')-.35,.6),("diag",s_diag,q('c2')-.25,.6),("win2",s_win2,q('c2',2)-.2,.5),("fill",s_fill,q('d1')-.45,.8),("real",s_real,q('e1')-.5,.9),("dust",s_dust,q('e2')-.3,.7),("poe",s_poe,q('f1')-.45,.8),("bub",s_bub,q('f2')-.4,.8),("step",s_step,q('f4',2)-.25,.5),("burn",s_burn,q('f5')-.35,.7),("back",s_back,q('g1')-.45,.9),("orange",s_orange,q('g2')-.45,.8),("wave",s_wave,q('g3')-.4,.7),("micro",s_micro,q('g4')-.4,.7),("h1",s_h1,q('h1')-.5,.9),("end",s_end,q('h2')-.45,.9)]
def shot(fn,t):
    y,o=fn(t);y=np.clip(y,0,1).astype(np.float32)
    for s in o:y=text(y,s[0],s[1],s[2],s[3],s[4],s[5],s[6],s[7],s[8] if len(s)>8 else .5)
    return y
def frame(t):
    i=max(k for k,e in enumerate(E) if t>=e[2]);y=shot(E[i][1],t);u=ss(0,E[i][3],t-E[i][2]) if E[i][3] else 1
    if u<1:y=y*u+(1-u)*shot(E[i-1][1],t)
    y*=ss(0,1.0,t);return (np.clip(y,0,1)*255+np.random.default_rng(int(t*24)).random((H,W,1))-.5).clip(0,255).astype(np.uint8)
if __name__=='__main__':
    out=sys.argv[1];os.makedirs(out,exist_ok=True)
    import time
    for s in sys.argv[2:]:
        t0=time.time()
        try:cv2.imwrite(f'{out}/{float(s):07.2f}.jpg',frame(float(s))[...,::-1],[1,88]);print(s,round(time.time()-t0,2),flush=True)
        except Exception as ex:
            import traceback;print('FAIL',s,traceback.format_exc()[-500:])
