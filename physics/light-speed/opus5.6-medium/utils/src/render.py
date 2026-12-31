import os;ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import sys;sys.path.insert(0,ROOT+'/src')
from lib import *
from PIL import Image,ImageDraw,ImageFont
from functools import lru_cache
import math,subprocess
cv2.setNumThreads(1)
W,H=1920,1080;FPS=30
J=json.load(open(O+'cues.json'));C={c['id']:c for c in J['cues']};TOT=J['total']
S=lambda i:C[i]['start'];N_=lambda i:C[i]['end']
def ss(a,b,x):
    u=min(max((x-a)/(b-a),0),1);return u*u*(3-2*u)
def kf(t,ks):
    if t<=ks[0][0]:return ks[0][1]
    for (a,u),(b,v) in zip(ks,ks[1:]):
        if t<b:return u+(v-u)*ss(a,b,t)
    return ks[-1][1]
eta=lambda b:math.atanh(b);etag=lambda g:math.acosh(g)
omb=lambda e:2/(math.exp(2*e)+1)
def word(i,frac):return S(i)+frac*(N_(i)-S(i))
FD=ROOT+'/fonts/'
@lru_cache(None)
def font(n,s):return ImageFont.truetype(FD+n,s)
@lru_cache(400)
def tmask(txt,size,fn,track):
    f=font(fn,size);w=int(sum(f.getlength(c)+track for c in txt)+40) if track else int(f.getlength(txt)+40)
    im=Image.new('L',(w,int(size*1.5)));d=ImageDraw.Draw(im)
    if track:
        x=20
        for c in txt:d.text((x,size*.15),c,font=f,fill=255);x+=f.getlength(c)+track
    else:d.text((20,size*.15),txt,font=f,fill=255)
    return np.asarray(im,np.float32)/255
L_='InterDisplay-Light.otf';M_='InterDisplay-Medium.otf';T_='InterDisplay-Thin.otf'
def text(im,txt,x,y,size,a=1.,col=(1,1,1),fn=M_,al='c',track=0,shadow=.55):
    if a<=.003:return
    m=tmask(txt,size,fn,track);h,w=m.shape;x0=int(x-(w/2 if al=='c' else 20 if al=='l' else w-20));y0=int(y-h/2)
    X0,Y0,X1,Y1=max(0,x0),max(0,y0),min(W,x0+w),min(H,y0+h)
    if X1<=X0 or Y1<=Y0:return
    mm=m[Y0-y0:Y1-y0,X0-x0:X1-x0,None]*a
    if shadow:
        sh=cv2.GaussianBlur(np.pad(m,24),(0,0),9);a0,b0=max(0,x0-24),max(0,y0-24);a1,b1=min(W,x0+w+24),min(H,y0+h+24)
        im[b0:b1,a0:a1]*=1-shadow*a*np.minimum(1,1.3*sh[b0-y0+24:b1-y0+24,a0-x0+24:a1-x0+24,None])
    im[Y0:Y1,X0:X1]=im[Y0:Y1,X0:X1]*(1-mm)+np.array(col,np.float32)*mm
def disp(x):return tosrgb(aces(x)).astype(np.float32)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32);R0=np.hypot((xx-W/2)/(W/2),(yy-H/2)/(H/2));VIG=(1-.28*np.clip(R0-.35,0,2)**1.6)[...,None]
CY=(.45,.80,1.);OR=(1.,.62,.25);GR=(.72,.77,.84)
# ---- cockpit
cp=None
def loadcp():
    global cp
    if cp is None:
        import bpy
        def ex(n):
            im=bpy.data.images.load(O+f'cp_{n}.exr');a=np.empty(im.size[0]*im.size[1]*4,np.float32);im.pixels.foreach_get(a);return a.reshape(im.size[1],im.size[0],4)[::-1].copy()
        a=[ex(n) for n in('in','soft','hard')];q=a[0][...,:3];q*=np.minimum(1,.42/np.maximum(q.max(2,keepdims=True),1e-6))**.8;h,w=q.shape[:2];y0,y1,x0,x1=[int(v) for v in(h*.775,h*.948,w*.458,w*.542)];pt=q[y0:y1,x0:x1];L_=pt.max(2);bg=np.percentile(pt.reshape(-1,3),25,axis=0);mk=cv2.GaussianBlur(cv2.dilate((L_>.035).astype(np.float32),np.ones((9,9))),(0,0),3)[...,None];pt[:]=pt*(1-mk)+bg*mk;cp=[a[0][...,3],a[0][...,:3],a[1][...,:3],a[2][...,:3]]
        cp=[cv2.resize(c,(2112,1188),interpolation=cv2.INTER_AREA) if c.shape[1]!=2112 else c for c in cp]
def cockpit(sk,t,rum=0.,sun=(0,0,0),inn=1.,push=0.):
    loadcp();dx=7*math.sin(t*.43)+4*math.sin(t*.91+1)+rum*(3.2*math.sin(t*71)+2*math.sin(t*113));dy=5*math.sin(t*.57+2)+rum*(3*math.sin(t*83+1)+2*math.sin(t*127));z=1+push
    M=np.float32([[z,0,W/2-1056*z+dx],[0,z,H/2-594*z+dy]]);w=lambda a:cv2.warpAffine(a,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    a=w(cp[0])[...,None];m=cv2.resize(np.minimum(sk,3),(16,9),interpolation=cv2.INTER_AREA).mean((0,1))
    return sk*(1-a)+w(cp[1])*2.2*inn+w(cp[2])*(m*2.2+.03)+w(cp[3])*np.array(sun,np.float32)
BR=rolled(BS,-math.radians(36))
def fmt(b1):
    n=-math.log10(b1)
    if b1>.0995:s=f'{100*(1-b1):.0f}'
    else:
        d=max(0,math.ceil(n-1e-6)-2);s=f'{math.floor((100*(1-b1)+1e-10)*10**d)/10**d:.{d}f}'
        if abs(b1-5e-7)<3e-9:s='99.99995'
    return s+'%'
def hud(im,e,a=1.,y=946,x=W/2):
    s=fmt(omb(e)) if e>.005 else '0%';text(im,s,x,y,74,a,fn=L_);text(im,'OF LIGHT SPEED',x,y+66,20,a*.8,GR,M_,track=5)
def bsky(e,k=1,E=2.2,gain=.10,fov=90,basis=None,mv=None,pw=.72,w=W,h=H,sat=1.35):
    return bloom(sky(w,h,omb(e),basis or BR,FW if mv is None else mv,fov=fov,k=k,E=E,gain=gain,pw=pw,sat=sat))
CON={'Orion':['Alp Gam','Gam Del','Alp Zet','Del Eps','Eps Zet','Del Bet','Zet Kap','Bet Kap','Alp Lam','Lam Gam'],'Big Dipper':['Eta Zet','Zet Eps','Eps Del','Del Gam','Gam Bet','Bet Alp','Alp Del'],'Scorpion':['Bet-1 Del','Del Pi','Del Sig','Sig Alp','Alp Tau','Tau Eps','Eps Mu-1','Mu-1 Zet-2','Zet-2 Eta','Eta The','The Iot-1','Iot-1 Kap','Kap Lam','Lam Ups']}
AB={'Orion':'Ori ','Big Dipper':'UMa ','Scorpion':'Sco '};CC={'Orion':(.55,.82,1),'Big Dipper':(.65,1,.75),'Scorpion':(1,.62,.35)}
def con(im,nm,e,a,basis=BR,fov=90,lab=1,mv=FW):
    if a<=.01:return
    f=W/2/math.tan(math.radians(fov/2));ov=np.zeros((H,W),np.float32);pts=[]
    for s in CON[nm]:
        p,q=[nz(NM[AB[nm]+z]) for z in s.split()];u=np.linspace(.08,.92,9)[:,None];d=p*(1-u)+q*u;d/=np.linalg.norm(d,axis=1)[:,None];o=aberr(d,omb(e),mv)
        z=o@basis[0]
        if z.min()<.15:continue
        P_=np.stack([W/2+f*(o@basis[1])/z,H/2-f*(o@basis[2])/z],1);pts.append(P_)
        if np.abs(P_).max()<9000:cv2.polylines(ov,[np.int32(P_*16)],False,1.,2,cv2.LINE_AA,4)
    if not pts:return
    c=np.array(CC[nm],np.float32);im+=(ov*.75+cv2.GaussianBlur(ov,(0,0),6)*.9)[...,None]*c*a*.75
    p=np.concatenate(pts);x,y=p.mean(0)
    if lab:return (nm,x-(70 if nm=='Big Dipper' and e>2 else 0),p[:,1].max()+36 if nm=='Scorpion' else p[:,1].min()-34,a,c)
def labels(im,ls,t):
    lim=H if 2070<=round(t*FPS)<2250 else 712 # in the finished film the Scorpion label may sit lower from this frame on
    for l in ls:
        if l and -50<l[1]<W+50 and 30<l[2]<lim:text(im,l[0],l[1],l[2],30,l[3],tuple(l[4]),M_)
# ---- forward glow: dust + far-infrared background + CMB, physical radiance
LY=np.array([.2126,.7152,.0722],np.float32)
def cmb(im,g,fov,amp=1.,x=W/2,y=H/2,glare=1.,parts=7):
    if g<18:return (0,0,0)
    o_=1/(g*g*(1+math.sqrt(1-1/g**2)));f=W/2/math.tan(math.radians(fov/2))
    n=192;hw=min(9/g,.4);fp=n/2/hw;pt=glow(n,n,o_,BR,fp,parts);Ev=pt.sum((0,1))/fp**2 # lux (rgb)
    m=-2.5*math.log10(float(Ev@LY)/2.54e-6+1e-30);v=min(max((-m-4.)/17.3,0),1)
    if v<=0:return (0,0,0)
    c=np.power(np.maximum(Ev/Ev.max(),0),1.5);px=g/f;rs=1-ss(.05,.5,px)
    if rs>0:
        L=glow(W,H,o_,BR,f,parts);Y=(L@LY)[...,None];pk=float(np.percentile(pt@LY,99.8));hue=L/np.maximum(L.max(2,keepdims=True),1e-20)
        im+=2.6*rs*amp*np.power(Y/pk,.42)*np.power(np.maximum(hue,0),1.2)
    if rs<1:
        q=5;r=40;a=glow(2*r*q,2*r*q,o_,BR,f*q,parts).reshape(2*r,q,2*r,q,3).mean((1,3));Y=(a@LY)[...,None];hue=a/np.maximum(a.max(2,keepdims=True),1e-20)
        im[H//2-r:H//2+r,W//2-r:W//2+r]+=3.2*(1-rs)*amp*v*np.power(Y/Y.max(),.6)*np.power(np.maximum(hue,0),1.2)
    r2=(xx+.5-x)**2+(yy+.5-y)**2;rr=np.sqrt(r2)
    gl=v**1.7*amp*glare*(1-.85*rs)*(6*np.exp(-r2/(2*(1.5+3.7*v)**2))+.55*np.exp(-rr/(10+32*v))+.075*np.exp(-rr/(50+130*v))+.004*np.exp(-rr/420))
    im+=(gl[...,None]*c).astype(np.float32);return tuple(float(z) for z in c*v**3*amp)
# ---- scenes: return display-referred float
def holly(t):
    rng=np.random.default_rng(1);n=700;an=rng.uniform(0,2*np.pi,n);r=rng.uniform(.03,1,n);sp=rng.uniform(.5,1.3,n);t0=min(t,S('h2'));v=.25+1.15*ss(0,1.6,t0)
    im=np.zeros((H,W,3),np.float32);z=1-((r+sp*(.35*t0+.5*max(0,t0-.8)))%1)
    for i in range(n):
        q=40+1300*(.045/(z[i]+.045)-.043)*1.0*3;l=q*(.06+.26*v)*sp[i];c,s=math.cos(an[i]),math.sin(an[i]);p=lambda q:(int((W/2+c*q)*16),int((H/2+s*q)*16))
        b=min(1,(1-z[i])*1.5)*2.2;cv2.line(im,p(q-l*.7),p(q),(b*.75,b*.88,b),1 if q<350 else 2,cv2.LINE_AA,4)
    im=cockpit(bloom(im,.2),t0,rum=.6);o=disp(im)
    if t>=S('h2')-.02:
        g=o.mean(2,keepdims=True);o=(o*.15+g*.85)*np.array([.62,.36,.34],np.float32);o*=1-ss(N_('h2')+.35,N_('h2')+.5,t)
    text(o,'THE MOVIE VERSION',W/2,985,24,.85*ss(.6,1.4,t)*(t<S('h2')),GR,track=6)
    text(o,'WRONG',W/2,985,34,float(t>=S('h2'))*(1-ss(N_('h2')+.35,N_('h2')+.5,t)),(1,.45,.38),track=10)
    return o
def tease(t):
    a,b,c=S('h4'),N_('h4'),S('h5');sw=word('h5',.45)
    e=kf(t,[(a-.3,0),(b,eta(.99)),(c+.2,eta(.99)),(sw-.2,etag(150)),(sw+1.2,etag(1000))]);x=1-ss(c+.2,sw-.3,t)
    im=bsky(e,E=2.4*x**2*(1+1.3*math.exp(-1.2*e)),gain=x*(.035+.16*math.exp(-1.8*e)));g=math.cosh(e);su=cmb(im,g,90)
    im=cockpit(im,t,rum=.8*ss(a,a+1,t)*(1-ss(b,b+.5,t)),sun=su);o=disp(im);return o*(ss(S('h3')-.6,S('h3')+.3,t)*(1-ss(N_('h5')+1.0,N_('h5')+1.7,t)))
def title(t):
    a=N_('h5')+1.6;o=disp(bsky(0,E=1.2,gain=.10,basis=rolled(BS,.6+.01*(t-a))))*.55;q=ss(a+.2,a+1.1,t)*(1-ss(S('s1')-.7,S('s1')-.1,t))
    text(o,'What would you see',W/2,470,92,q,fn=L_);text(o,'at the speed of light?',W/2,585,92,ss(a+.6,a+1.5,t)*q,CY,L_);return o
ships=None
def sprite(im,p,x,y,w,a=1.,rot=0.,gain=.8):
    q=sprload(p);z=w/q.shape[1];M=cv2.getRotationMatrix2D((q.shape[1]/2,q.shape[0]/2),rot,z);M[0,2]+=x-q.shape[1]/2;M[1,2]+=y-q.shape[0]/2
    if z<.6:
        q2=cv2.resize(q,None,fx=z,fy=z,interpolation=cv2.INTER_AREA);M=cv2.getRotationMatrix2D((q2.shape[1]/2,q2.shape[0]/2),rot,1);M[0,2]+=x-q2.shape[1]/2;M[1,2]+=y-q2.shape[0]/2;q=q2
    r=cv2.warpAffine(q,M,(W,H),flags=cv2.INTER_LINEAR);al=r[...,3:]*a;return im*(1-al)+r[...,:3]*gain*a
@lru_cache(None)
def sprload(p):
    a=cv2.imread(O+p,-1).astype(np.float32)/255;a=a[...,[2,1,0,3]];a[...,:3]*=a[...,3:];return a
def ext(t):
    a=S('s1')-.4;u=t-a;im=bsky(0,E=2.0,gain=.075,basis=mkbasis(nz(rd(17.2+.035*u,-24)),N),fov=70);o=disp(im)
    x=820+22*u;y=560-3*u;gl=np.exp(-np.hypot((xx-(x-455))/1.8,(yy-y))/60)[...,None]*np.array([.25,.55,1],np.float32)*(.55+.05*math.sin(t*40));fl=np.exp(-np.abs(yy-y)/12)*np.exp(-np.maximum(0,(x-450)-xx)/170)*(xx<x-440);o=1-(1-np.clip(o,0,1))*(1-np.clip(gl+fl[...,None]*np.array([.3,.65,1],np.float32),0,1))
    o=sprite(o,'ship.png',x,y,1150,rot=2,gain=.72)
    k=word('s2',.70);
    for i,s in enumerate(['90%','99%','99.9%','99.99%','99.999%']):text(o,s,330+315*i,950,54,ss(k+i*.42,k+.35+i*.42,t),CY if i==4 else (1,1,1),L_)
    q=ss(word('s2',.13),word('s2',.2),t)*(1-ss(k-.5,k,t));text(o,'100% is off limits',W/2,950,54,q,(1,.6,.45),L_);return o
def ab(t): # park .. n999 cockpit
    e=kf(t,[(S('a1')+.3,0),(S('a1')+3.4,eta(.5)),(S('a3')-.3,eta(.5)),(S('a3')+3.0,eta(.9)),(S('a4')-.4,eta(.9)),(S('a4')+3.0,eta(.999))])
    im=bsky(e,k=0,E=5.5-3.*min(1,e/3.8),gain=.24-.205*min(1,e/3.8))
    ls=[con(im,'Orion',e,ss(word('s3',.66),word('s3',.85),t)*(1-.999*ss(S('a4')-.6,S('a4')+.4,t))),con(im,'Big Dipper',e,ss(S('a3')-.2,S('a3')+1,t)),con(im,'Scorpion',e,ss(S('a4')-.2,S('a4')+1,t))]
    r=sum(ss(a,a+.7,t)*(1-ss(b,b+.6,t)) for a,b in((S('a1')+.3,S('a1')+3),(S('a3')-.3,S('a3')+2.6),(S('a4')-.4,S('a4')+2.6)))
    o=disp(cockpit(im,t,rum=.7*r));labels(o,ls,t);hud(o,e);text(o,'color effects switched off for now',W-70,H-40,20,.55*ss(S('a1'),S('a1')+1,t),GR,al='r');return o
def rain(t):
    t0=S('r1')-.4;ta=S('r3')-.1;V=1.15*870
    ramp=.9;u=max(0,t-ta);X=V*(u*u/(2*ramp) if u<ramp else u-ramp/2);v=V*min(1,u/ramp)
    g=np.exp(-((yy-880)/330)**2);o=np.stack([.018+.05*g,.028+.065*g,.055+.10*g],2).astype(np.float32)
    rng=np.random.default_rng(5)
    for lay,(pf,cc) in enumerate(((.12,.020),(.28,.012))):
        for i in range(34):
            w=rng.integers(90,220);h=rng.integers(140,430);x=(i*170+rng.integers(0,60)-X*pf)%(34*170)-400
            col=(cc*1.1+.012,cc*1.5+.016,cc*2.5+.026) if lay==0 else (cc,cc*1.3,cc*2.1);cv2.rectangle(o,(int(x),880-int(h*(1 if lay else 1.3))),(int(x+w),880),col,-1)
            for k in range(7):
                a_,b_=rng.integers(10,w-16),rng.integers(16,h-20);
                if rng.random()<.6:cv2.rectangle(o,(int(x+a_),int(880-b_)),(int(x+a_)+7,int(880-b_)+10),(.30,.21,.10) if lay else (.13,.11,.09),-1)
    o[880:]=np.array([.016,.022,.036],np.float32)
    lx=[(i*1250+1330-X)%(4*1250)-900 for i in range(4)];lit=np.zeros((H,W),np.float32)
    for x in lx:
        if -900<x<W+900:
            cv2.rectangle(o,(int(x)-5,250),(int(x)+5,900),(.012,.014,.02),-1);cv2.line(o,(int(x),252),(int(x)-90,240),(.012,.014,.02),9,cv2.LINE_AA)
            r=np.hypot(xx-(x-95),yy-255);lit+=np.exp(-r/260)*.55+.9*np.exp(-r/26)+.35*np.exp(-np.hypot((xx-x+95)/3.2,(yy-900)*1.3)/120)*(yy>880)
    o+=lit[...,None]*np.array([1,.70,.38],np.float32)*.62
    # astronaut
    if u<=0:nm='stand'
    else:
        f=u*32;i=int(f);nm=f'tr{i:02d}' if i<12 else f'run{i%24:02d}'
    ax=790;q=sprload(f'astro_{nm}.png');sz=640;y0=900-int(sz*(.5+1/2.3))+4
    q=cv2.resize(q,(sz,sz),interpolation=cv2.INTER_AREA);dk=np.array([.66,.68,.76],np.float32)
    fl=cv2.GaussianBlur(q[::-1],(0,0),sigmaX=3,sigmaY=14);yb=2*900-y0-sz;h=min(H-yb,sz);s0=max(0,900-yb);reg=o[yb+s0:yb+h,ax-sz//2:ax+sz//2];al=fl[s0:h,:,3:]*.35;reg[:]=reg*(1-al)+fl[s0:h,:,:3]*.35*dk
    def drops(n,d,seed,wd,br):
        r=np.random.default_rng(seed);x=((r.uniform(0,2600,n)-X*d)%2600)-340;y=((r.uniform(0,1300,n)+870*d*t)%1300)-150;m=np.zeros((H,W),np.float32);L=.052*d
        for a_,b_ in zip(x,y):cv2.line(m,(int((a_+v*L)*16),int((b_-870*L)*16)),(int(a_*16),int(b_*16)),1.,wd,cv2.LINE_AA,4)
        if d>=1:m[905:]*=.35
        return m[...,None]*np.array([.55,.72,1],np.float32)*(br+lit[...,None]*.9)
    o+=drops(520,.62,1,1,.16)
    reg=o[y0:y0+sz,ax-sz//2:ax+sz//2];al=q[...,3:];reg[:]=reg*(1-al)+q[...,:3]*dk
    o+=drops(330,1.05,2,2,.24);o+=drops(26,1.9,3,3,.10)
    hx,hy=(ax+4,y0+90) if u<=0 else (ax+70,y0+125)
    r=np.random.default_rng(int(t*30));fx,fy=(hx,hy-62) if v<200 else (hx+62,hy-16)
    for _ in range(16):
        an=r.uniform(-2.9,-.2) if v<200 else r.uniform(-1.9,.8);l=r.uniform(8,40);cv2.circle(o,(int(fx+l*math.cos(an)),int(fy+l*math.sin(an))),2,(.6,.75,.95),-1,cv2.LINE_AA)
    # direction arrow
    q=ss(S('r2')+.6,S('r2')+1.2,t);an=math.atan2(870,-v) ;dx,dy=math.cos(an),math.sin(an);ov=np.zeros((H,W),np.float32);e_=(fx-dx*46,fy-dy*46);s_=(e_[0]-dx*150,e_[1]-dy*150);I=lambda p:(int(p[0]*16),int(p[1]*16))
    cv2.line(ov,I(s_),I((e_[0]-dx*20,e_[1]-dy*20)),1.,7,cv2.LINE_AA,4);nx,ny=-dy,dx;cv2.fillConvexPoly(ov,np.array([I(e_),I((e_[0]-dx*34+nx*19,e_[1]-dy*34+ny*19)),I((e_[0]-dx*34-nx*19,e_[1]-dy*34-ny*19))]),1.,cv2.LINE_AA,4)
    ov=(ov+.5*cv2.GaussianBlur(ov,(0,0),10))[...,None]*q;o=o*(1-np.clip(ov,0,1))+np.array(CY,np.float32)*ov
    o*=VIG;text(o,'STANDING STILL',W/2,1010,26,ss(S('r2')-.2,S('r2')+.3,t)*(1-ss(ta-.2,ta,t)),GR,track=6);text(o,'RUNNING',W/2,1010,26,ss(ta+.2,ta+.6,t),CY,track=6);return o
def diag(t):
    t0=S('r5')-.3;e=kf(t,[(word('r5',.38),0),(N_('r5')-.3,eta(.95))]);b=math.tanh(e);im=np.zeros((H,W,3),np.float32)
    rng=np.random.default_rng(2);n=150;cx,cy=W/2,H/2
    for i in range(n):
        th=2*math.pi*(i+rng.uniform(-.3,.3))/n;c=(math.cos(th)+b)/(1+b*math.cos(th));tp=math.copysign(math.acos(max(-1,min(1,c))),math.sin(th));dx,dy=math.cos(tp),-math.sin(tp)
        back=ss(.12,-.12,-math.cos(th)) if 0 else (1/(1+math.exp(-14*math.cos(th))));col=np.array([.18,.55,1.3])*back+np.array([1.3,.50,.10])*(1-back)
        for k in range(4):
            r=((rng.uniform(0,1)+k)*330-(t-t0)*420)%1320;r1=max(r,205);r2=r+95
            if r2<=r1:continue
            w=min(1,(r2-205)/120)*(1-.45*r/1320);cv2.line(im,(int((cx+dx*r1)*16),int((cy+dy*r1)*16)),(int((cx+dx*r2)*16),int((cy+dy*r2)*16)),tuple(float(x) for x in col*w*.85),2,cv2.LINE_AA,4)
    im=bloom(im,.45);o=disp(im);o+=np.array([.008,.012,.024],np.float32);sm=np.exp(-((xx-cx)/300)**2-((yy-cy)/170)**2)[...,None];o*=1-.5*sm;o=sprite(o,'ship.png',cx+4*math.sin(t),cy+3*math.sin(t*1.3),400,gain=.85)
    hud(o,e);q=ss(t0+.5,t0+1.2,t)
    text(o,'light from ahead',W-70,70,30,q,CY,al='r');text(o,'light from behind',70,70,30,q,OR,al='l');return o*VIG
def cityf(t):
    t0=S('c1')-.4;ta=S('c3')+.15;tb=ta+3.6
    b=.9*ss(ta,tb,t);sp=lambda x:3+34*ss(ta,tb,x)
    z=lambda t:sum(sp(t0+(k+.5)*(t-t0)/60) for k in range(60))*(t-t0)/60
    z1=z(t);dz=sp(t)*.5/FPS;sh=.12*(ss(ta,ta+.5,t)*(1-ss(tb,tb+.8,t)))
    im=city(W,H,b,.0+.02*math.sin(t*1.1),2.0+.01*math.sin(t*2.3)+sh*.12*math.sin(t*60),z1,z1+dz,fov=90,pitch=math.radians(5),spp=8,seed=int(t*FPS)%7)
    o=disp(bloom(im*1.05,.10,.3))*VIG;hud(o,math.atanh(b),ss(S('c3')-.6,S('c3'),t),y=960)
    text(o,'slow-light simulation',70,H-40,20,.5*ss(t0+1,t0+2,t),GR,al='l')
    q=ss(S('c2')+.3,S('c2')+1,t)*(1-ss(ta,ta+.6,t));text(o,'blue = the side facing you',W/2,865,30,q*(1-ss(word('c2',.6),word('c2',.65),t)),CY);text(o,'orange = the far side, hidden for now',W/2,865,30,q*ss(word('c2',.65),word('c2',.7),t),OR)
    q=ss(word('c4',.42),word('c4',.55),t);text(o,'already behind you',300,840,28,q,OR);text(o,'already behind you',W-300,840,28,q,OR);return o
def wl(nm):
    ks=[(400,(.42,.10,1)),(440,(.16,.22,1.)),(475,(.08,.55,1.)),(510,(.1,.95,.55)),(550,(.45,1,.25)),(585,(1,.85,.15)),(620,(1,.40,.1)),(680,(1,.10,.06)),(740,(.5,.02,.02))]
    for (a,u),(b,v) in zip(ks,ks[1:]):
        if nm<=b:f=max(0,(nm-a)/(b-a));return np.array(u)*(1-f)+np.array(v)*f
    return np.array(ks[-1][1])
WT=None
def wave(t):
    global WT
    t0=S('d1')-.3;ta=word('d1',.42);be=lambda x:.24*ss(ta,ta+2.2,x)
    if WT is None:
        ts=np.arange(t0-1,S('d3')+2,1/240);b=np.array([be(x) for x in ts]);D_=np.sqrt((1+b)/(1-b));WT=(ts,np.cumsum(D_)/240,np.cumsum(1/D_)/240)
    b=be(t);D_=math.sqrt((1+b)/(1-b));im=np.zeros((H,W,3),np.float32);cx,cy=W/2,H/2;c=230.;lam=165.
    foc2=ss(S('d2')-.2,S('d2')+.4,t)
    for side,Dd,ph,x0,x1,fo in((1,D_,np.interp(t,WT[0],WT[1]),cx+250,W-120,1-.55*foc2),(-1,1/D_,np.interp(t,WT[0],WT[2]),cx-265,120,.45+.55*foc2 if t>ta else 1.)):
        x=np.linspace(x0,x1,400);d=np.abs(x-x0);p=2*np.pi*(d/(lam/Dd)+c*ph/lam);env=np.clip((np.abs(x-x1))/60,0,1);y=cy-82*np.cos(p)*env;col=wl(550/Dd)*1.5*fo
        cv2.polylines(im,[np.int32(np.stack([x,y],1)*16)],False,tuple(float(q) for q in col),7,cv2.LINE_AA,4)
        k0=math.ceil(c*ph/lam);
        for k in range(k0,k0+12):
            dd=(k-c*ph/lam)*lam/Dd
            if dd<abs(x1-x0)-60:xq=x0+side*dd;cv2.line(im,(int(xq*16),int((cy-150)*16)),(int(xq*16),int((cy-104)*16)),tuple(float(q)*.55 for q in col),3,cv2.LINE_AA,4)
        fr=(c*ph/lam)%1;im+=((math.exp(-fr*5))*np.exp(-((xx-x0)**2+(yy-cy)**2)/2/14**2)*1.0)[...,None].astype(np.float32)*col.astype(np.float32)
        im+=(2.2*np.exp(-np.hypot(xx-x1,yy-cy)/11)+.10*np.exp(-np.hypot(xx-x1,yy-cy)/40))[...,None].astype(np.float32)*np.array([1,.95,.85],np.float32)
    o=disp(bloom(im,.35));rng=np.random.default_rng(8)
    st=np.zeros((H,W),np.float32)
    xs=(rng.uniform(0,W+100,260)-60*(t-ta)*b*8*(t>ta))%(W+100)-50
    for a_,b_,s in zip(xs,rng.uniform(0,H,260),rng.uniform(.05,.4,260)):cv2.circle(st,(int(a_*16),int(b_*16)),20,float(s),-1,cv2.LINE_AA,4)
    o=np.maximum(o,st[...,None])+np.array([.008,.012,.024],np.float32);o=sprite(o,'ship.png',cx,cy+2*math.sin(t*1.7),470,gain=.88)
    text(o,'you, flying this way  →',cx,cy+170,28,ss(ta,ta+.6,t),GR)
    text(o,'more crests per second',W-430,cy+190,30,ss(word('d1',.55),word('d1',.65),t)*(1-.6*foc2),(1,1,1));text(o,'bluer',W-430,cy+245,56,ss(word('d1',.82),word('d1',.92),t)*(1-.6*foc2),(.4,.6,1),L_)
    text(o,'fewer crests per second',430,cy+190,30,ss(word('d2',.4),word('d2',.5),t),(1,1,1));text(o,'redder',430,cy+245,56,ss(word('d2',.75),word('d2',.85),t),(1,.36,.28),L_);return o*VIG
def split(t):
    e=kf(t,[(S('d3')+.2,0),(word('d3',.5),eta(.30)),(word('d3',.95),eta(.9))]);w=948;o=np.zeros((H,W,3),np.float32)
    bk=(-BR[0],-BR[1],BR[2]);a=bsky(e,E=2.8,gain=.18-.095*min(1,e/1.47),fov=78,w=w,h=H,sat=1.7);b=bsky(e,E=2.8,gain=.18-.095*min(1,e/1.47),fov=78,basis=bk,w=w,h=H,sat=1.7);o[:,:w]=disp(a);o[:,W-w:]=disp(b);o*=VIG
    text(o,'LOOKING AHEAD',w/2,80,26,.9,CY,track=6);text(o,'LOOKING BACK',W-w/2,80,26,.9,OR,track=6);hud(o,e);return o
def strip_u(nm):return math.log(750/nm)/math.log(750/4)
def dark(t):
    e=kf(t,[(S('n1')+.2,eta(.9)),(S('n2'),eta(.99)),(N_('n2'),etag(22.37)),(N_('n3')+.2,etag(38)),(S('n4')+.8,etag(40)),(N_('n4')+1.6,etag(80))]);x=kf(t,[(S('n2')+1,1),(word('n3',.35),.75),(N_('n3'),.45),(N_('n4')+1,.05)])
    im=bsky(e,E=2.8*x**2.2,gain=.045*x**1.5,sat=1.6);r=ss(S('n1'),S('n1')+1,t);su=cmb(im,math.cosh(e),90)
    o=disp(cockpit(im,t,rum=.55*r,sun=su,inn=1-.45*ss(S('n3'),N_('n3')+1.5,t)));hud(o,e)
    # spectrum strip: logarithmic wavelength axis; marker = 500 nm / D, D = gamma(1+beta) = exp(e) straight ahead
    q=ss(S('n2')-.2,S('n2')+.5,t)*(1-ss(word('n3',.36),word('n3',.48),t));x0=W/2-520;y=196
    if q>0:
        X=lambda nm:x0+strip_u(nm)*1040
        for s,a,b in(('visible',750,380),('ultraviolet',380,10),('X-rays',10,4)):text(o,s,(X(a)+X(b))/2,y-44,26,q,(1,1,1) if s=='visible' else GR)
        n=int(round(X(380)-x0));bar=np.zeros((14,1040,3),np.float32);bar[:]=.13;bar[:,:n]=np.stack([wl(750*(4/750)**(k/1040)) for k in range(n)])*.9
        k=int(round(X(10)-x0));bar[:,k-1:k+1]=.55
        o[y-7:y+7,int(x0):int(x0)+1040]=o[y-7:y+7,int(x0):int(x0)+1040]*(1-q)+bar*q
        for nm,am,lb in((500,.45,'starlight, at rest'),(500/math.exp(e),1.,'starlight from ahead, now')):
            mx=X(nm);g=np.exp(-((xx-mx)/11)**2-((yy-y)/17)**2)[...,None];o+=g*q*am;text(o,lb,mx,y+40,24,q*(.6 if am<1 else 1),(1,1,1))
    return o
def dust(t):
    a=S('n5')-.4;e=kf(t,[(a,etag(80)),(N_('n5')+1.5,etag(200))]);g=math.cosh(e);fv=kf(t,[(a,math.log(8)),(word('n5',.3),math.log(210/80.)),(N_('n5')+2,math.log(330/200.))]);fv=math.exp(fv)
    im=np.zeros((H,W,3),np.float32);cmb(im,g,fv,.5,glare=.6);o=disp(bloom(im,.12));text(o,f'zoom  ×{90/fv:,.0f}',W-70,H-50,26,.8,GR,al='r');q=ss(word('n5',.12),word('n5',.22),t)
    text(o,'cold dust between the stars',W/2,H-110,44,q,fn=L_);text(o,'computed from the measured dust map of our galaxy',W/2,H-56,24,q*.75,GR);return o
def cm1(t):
    e=kf(t,[(S('b1')+.3,etag(200)),(N_('b1')+1.6,etag(1000))]);im=bsky(e,E=2.8*.05**2.2,gain=0,sat=1.6);su=cmb(im,math.cosh(e),90,1.)
    o=disp(cockpit(im,t,rum=.35*(1-ss(N_('b1')+1,N_('b1')+2,t)),sun=su,inn=.55,push=.02*ss(S('b1'),S('b2'),t)));hud(o,e);return o
def cm2(t):
    a=S('b2')-.3;fv=math.exp(kf(t,[(a,math.log(60)),(word('b2',.62),math.log(.42)),(S('b3'),math.log(.36))]));im=np.zeros((H,W,3),np.float32);cmb(im,1000,fv,1.,glare=.8)
    o=disp(im);text(o,f'zoom  ×{90/fv:,.0f}',W-70,H-50,26,.8,GR,al='r');text(o,'afterglow of the Big Bang',W/2,H-95,44,ss(word('b2',.45),word('b2',.6),t),fn=L_);return o
FM=None
def cm3(t):
    global FM
    if FM is None:
        import healpy as hp
        a=hp.read_map(ROOT+'/dl/wmap/wmap_band_iqumap_r9_7yr_W_v4_udgraded32.fits');a=np.where(np.abs(a)>1e10,hp.UNSEEN,a);a=hp.smoothing(a,fwhm=np.radians(2.2))
        lo,la=np.meshgrid((np.arange(2048)+.5)/2048*2*np.pi-np.pi,np.pi/2-(np.arange(1024)+.5)/1024*np.pi);z=hp.get_interp_val(a,np.pi/2-la,lo).astype(np.float32)
        hi=np.abs(la)>np.radians(15);z=(z-np.median(z[hi]))/z[hi].std();FM=[cv2.GaussianBlur(z,(0,0),s_,borderType=cv2.BORDER_REFLECT) for s_ in(3,8,30)]
    h,w=540,960;zz=kf(t,[(S('b3')-3,1.75),(word('b3',.72),1.)]);f=w/2*zz;y,x=np.mgrid[0:h,0:w].astype(np.float64);o=np.stack([(x+.5-w/2)/f,-(y+.5-h/2)/f,np.ones_like(x)],2);o/=np.linalg.norm(o,axis=2,keepdims=True)
    e=kf(t,[(word('b3',.70),0),(N_('b3')+.6,etag(1000))]);om=omb(e);b=1-om;g=math.cosh(e);c=o[...,2];s2=1-c*c;q=om+b*s2/(1+c);D_=1/(g*q)
    cw=np.clip((c-b)/(1-b*c+1e-15),-1,1);sw=np.sqrt(1-cw*cw);sn=np.sqrt(s2)+1e-12;dx,dy=o[...,0]/sn*sw,o[...,1]/sn*sw;wd=(BR[0][None,None]*cw[...,None]+BR[1]*dx[...,None]+BR[2]*dy[...,None])@G.T.astype(float);lo=np.arctan2(wd[...,1],wd[...,0]);la=np.arcsin(np.clip(wd[...,2],-1,1));mx=((lo/(2*np.pi)+.5)*2048%2048).astype(np.float32);my=((.5-la/np.pi)*1024).astype(np.float32)
    v=[cv2.remap(m,mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP) for m in FM];lv=np.log2(np.maximum(D_*2048/6.28/f*1.0,1));v=np.where(lv<2,v[0],np.where(lv<4,v[1],v[2]))
    u=(.5+.5*np.tanh(.42*v))[...,None];A,B_,E_=[np.array(z) for z in((.02,.06,.22),(.10,.36,.50),(.95,.55,.18))];col=np.where(u<.5,A+(B_-A)*u*2,B_+(E_-B_)*(u*2-1))
    br=np.clip(D_,0,1.6)[...,None]**1.2*(1-.6*ss(word('b3',.7),N_('b3'),t));im=cv2.resize((col*br*.40).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC);im=np.maximum(im,0);cmb(im,g,90,1.)
    z=disp(im)*VIG;text(z,'the real microwave sky, mapped by NASA’s WMAP, in false color (yellow band: our own galaxy)',W/2,H-60,30,1.*(1-ss(N_('b3')-.6,N_('b3')+.2,t)));hud(z,e,ss(word('b3',.68),word('b3',.74),t)*0);return z
def cm4(t):
    im=np.zeros((H,W,3),np.float32);p=ss(S('b4')-.5,S('z1'),t);su=cmb(im,1000,90,1.12+.03*math.sin(t*2.1));o=disp(cockpit(im,t,sun=tuple(1.5*x for x in su),inn=.5,push=.02+.05*p));hud(o,etag(1000));return o
def ss2(a,b,x):
    u=np.clip((x-a)/(b-a),0,1);return u*u*(3-2*u)
def zero(t):
    t0=S('z1')-.4;o=np.zeros((H,W,3),np.float32)+np.array([.008,.012,.024],np.float32);o=np.maximum(o,disp(bsky(0,E=.5,gain=.05,basis=rolled(BS,1+.004*(t-t0))))*.45)
    q=ss(S('z1'),S('z1')+.8,t)*(1-ss(S('z2')-.5,S('z2'),t));text(o,'100%',W/2,500,190,q,fn=L_);text(o,'OF LIGHT SPEED',W/2,640,30,q*.8,GR,track=8)
    q=ss(S('z2')-.1,S('z2')+.6,t)*(1-ss(word('z3',.44),word('z3',.54),t))
    if q>0:
        runs=[(S('z2')+.4,word('z2',.60),436,'90%'),(word('z2',.655),word('z2',.795),141,'99%'),(word('z2',.84),word('z2',.945),1,'99.99995%')]
        a,b,yr,lab=[r for r in runs if t>=r[0]][-1] if t>=runs[0][0] else runs[0]
        u=min(max((t-a)/(b-a),0),1);u=u*u*(3-2*u)*.35+u*.65;lim=ss(word('z3',.10),word('z3',.24),t);mine=yr*u*(1-lim)
        if t>=word('z3',.10):lab='100%'
        x0,x1,yt=360,1560,255
        cv2.line(o,(x0+70,yt),(x1-60,yt),(.16*q,.19*q,.25*q),2,cv2.LINE_AA)
        dx,dy=(xx-x0)/46,(yy-yt)/46;r2=dx*dx+dy*dy;nz_=np.sqrt(np.maximum(0,1-r2));sh=np.clip(.75*dx-.35*dy+.55*nz_,.03,1);land=ss2(.1,.5,np.sin(dx*5+1.3+2*nz_)*np.sin(dy*6.5+.6)+.35*np.sin(dx*13+dy*9));al=np.clip((1-np.sqrt(r2))*46,0,1)*q
        col=(np.array([.10,.30,.72])*(1-land[...,None])+np.array([.18,.46,.20])*land[...,None])*sh[...,None];o=o*(1-al[...,None])+col*al[...,None];o=o+(np.exp(-np.maximum(np.sqrt(r2)-1,0)*9)*(r2>1)*.28*q)[...,None]*np.array([.3,.6,1])
        rs=np.hypot(xx-x1,yy-yt);o=o+((np.exp(-(rs/17)**2)*1.3+.4*np.exp(-rs/30))*q)[...,None]*np.array([1,.86,.6]);o=o.astype(np.float32)
        sx=x0+130+(x1-x0-235)*u;o=sprite(o,'ship.png',sx,yt,150,a=q*(1-lim),gain=.9)
        text(o,'Earth',x0,yt+78,24,q,GR);text(o,'a distant star',x1,yt+78,24,q,GR)
        op=lambda y,w,c:cv2.rectangle(o,(x0,y-13),(int(x0+w),y+13),tuple(float(z*q) for z in c),-1,cv2.LINE_AA) if w>.8 else None
        for y in(500,690):cv2.rectangle(o,(x0,y-13),(x1,y+13),(.035,.045,.07),-1)
        text(o,"Earth's clocks",x0,440,34,q,GR,al='l');op(500,(x1-x0)*u,(.50,.55,.62));text(o,f'{1000*u:,.0f} years',x1,436,54,q,fn=L_,al='r')
        n=round(mine);text(o,'your watch',x0,630,34,q,CY,al='l');op(690,(x1-x0)*mine/1000 if n else 0,(.35,.75,1));text(o,f'{n:,} year'+('' if n==1 else 's'),x1,626,54,q,CY,L_,'r')
        text(o,lab,W/2,865,84,q,fn=L_);text(o,'OF LIGHT SPEED',W/2,932,22,q*.8,GR,track=6)
    q=ss(word('z3',.64),word('z3',.78),t);text(o,'no moment, no view',W/2,H/2,80,q,fn=L_);return o*(1-ss(N_('z3')+1.0,N_('z3')+1.8,t))
def end(t):
    a,b=S('e2'),N_('e2');sw=S('e3')+1.2;e=kf(t,[(a-.1,0),(word('e2',.42),eta(.9)),(word('e2',.72),eta(.995)),(b+.3,etag(60)),(sw,etag(100)),(sw+2,etag(1000))]);x=1-.55*ss(word('e2',.68),b+.4,t)-.42*ss(b+.3,sw+.5,t)
    im=bsky(e,k=1,E=2.6*x**2*(1+1.1*math.exp(-1.2*e)),gain=x*(.04+.16*math.exp(-1.8*e)),sat=1.6);su=cmb(im,math.cosh(e),90,1.);fo=ss(S('e1')-.6,S('e1')+.3,t)*(1-ss(N_('e3')+2.2,N_('e3')+3.6,t));o=disp(cockpit(im,t,rum=.6*ss(a,a+.5,t)*(1-ss(b,b+.5,t)),sun=tuple(1.4*z for z in su),inn=1-.45*(1-x),push=.05*ss(sw,TOT,t)))*fo
    q=ss(N_('e3')+3.6,N_('e3')+4.4,t)*(1-ss(TOT-.9,TOT-.1,t))
    text(o,'Positions and colors computed from special relativity.  Stars: HYG Database (CC BY-SA 4.0).',W/2,505,28,q,GR);text(o,'Dust: Schlegel, Finkbeiner & Davis 1998.  Microwaves: NASA WMAP.  Brightness adjusted, as a camera would.',W/2,560,28,q,GR);return o
B=[(0,holly),(N_('h2')+.5,tease),(N_('h5')+1.6,title),(S('s1')-.4,ext),(S('s3')-.4,ab),(S('r1')-.4,rain),(S('r5')-.4,diag),(S('c1')-.4,cityf),(S('d1')-.4,wave),(S('d3')-.4,split),(S('n1')-.4,dark),(S('n5')-.4,dust),(S('b1')-.4,cm1),(S('b2')-.3,cm2),(S('b3')-.4,cm3),(S('b4')-.3,cm4),(S('z1')-.4,zero),(S('e1')-.6,end)]
XF=.5
def frame(t):
    i=max(k for k,(s,_) in enumerate(B) if s<=t);o=B[i][1](t)
    if i>0 and t-B[i][0]<XF and i not in(1,2):
        u=ss(0,XF,t-B[i][0]);o=o*u+B[i-1][1](t)*(1-u)
    o=np.clip(o,0,1);g=np.random.default_rng(int(t*FPS)).standard_normal((H//2,W//2)).astype(np.float32);g=cv2.resize(g,(W,H))
    return (np.clip(o+g[...,None]*.007,0,1)*255+.5).astype(np.uint8)
if __name__=='__main__':
    if sys.argv[1]=='still':
        fr=[cv2.resize(frame(float(x)),(960,540),interpolation=cv2.INTER_AREA) for x in sys.argv[3:]]
        while len(fr)%2:fr.append(fr[-1]*0)
        cv2.imwrite(sys.argv[2],np.vstack([np.hstack(fr[i:i+2]) for i in range(0,len(fr),2)])[...,::-1])
    else:
        a,b,out=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
        p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','14','-threads','1','-pix_fmt','yuv420p',out+'.part.mp4'],stdin=subprocess.PIPE)
        for i in range(a,b):p.stdin.write(frame(i/FPS).tobytes())
        p.stdin.close();p.wait();os.rename(out+'.part.mp4',out)
