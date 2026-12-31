import numpy as np,cv2,json,os,sys,functools
from PIL import Image,ImageDraw,ImageFont,ImageFilter
cv2.setNumThreads(1)
sys.path.insert(0,'bl')
W,H=1920,1080;FPS=24
O=os.environ.get('PLATES','o')+'/'
_C=json.load(open('cues.json'));DUR=_C['dur'];C={(c['id'],c['i']):(c['t0'],c['t1']) for c in _C['cues']}
def q(id,i=0,e=0):return C[(id,i)][e]
def ss(a,b,x):u=np.clip((x-a)/(b-a),0,1);return u*u*(3-2*u)
def win(t,a,b,i=.5,o=.5):return float(ss(a,a+i,t)*(1-ss(b-o,b,t)))
GOLD=(255,196,92);ICE=(140,205,255);RED=(255,110,90);WHT=(240,243,248);GRY=(170,180,195)
# ---------------- plates
@functools.lru_cache(24)
def img(p):
    a=cv2.imread(O+p,cv2.IMREAD_UNCHANGED)
    if a is None:raise FileNotFoundError(p)
    if a.shape[1]!=W:a=cv2.resize(a,(W,H),interpolation=cv2.INTER_LANCZOS4)
    if a.shape[2]==4:a=cv2.cvtColor(a,cv2.COLOR_BGRA2RGBA)
    else:a=a[...,::-1]
    return a.astype(np.float32)
def zoom(im,s,cx=.5,cy=.5,flags=cv2.INTER_LINEAR):
    """zoom by s keeping the point (cx,cy) of the frame fixed"""
    if abs(s-1)<1e-4:return im.copy()
    M=np.float32([[s,0,(1-s)*cx*W],[0,s,(1-s)*cy*H]]);return cv2.warpAffine(im,M,(W,H),flags=flags,borderMode=cv2.BORDER_REPLICATE)
def Z(s,cx=.5,cy=.5):return lambda p:(np.asarray(p,float)*s+np.array([(1-s)*cx*W,(1-s)*cy*H]))
def over(b,l,M=None,a=1.):
    if M is not None:l=cv2.warpAffine(l,M,(W,H),flags=cv2.INTER_LINEAR,borderValue=(0,0,0,0))
    k=l[...,3:]*(a/255.);b*=1-k;b+=l[...,:3]*k      # png alpha is straight
    return b
@functools.lru_cache(6)
def rgba(p):
    # dilate colour under straight alpha so warps don't fringe
    return img(p).copy()
class Cam:
    def __init__(s,p,to,lens):
        s.p=np.array(p,float);f=np.array(to,float)-s.p;f/=np.linalg.norm(f);r=np.cross(f,(0,0,1));r/=np.linalg.norm(r);s.R=np.array([r,np.cross(r,f),f]);s.f=lens/36*W
    def __call__(s,P):
        d=(np.atleast_2d(np.asarray(P,float))-s.p)@s.R.T;return np.stack([W/2+d[:,0]/d[:,2]*s.f,H/2-d[:,1]/d[:,2]*s.f],-1)
# ---------------- overlay: drawn on its own layer, with a soft glow
class Ov:
    def __init__(s):s.L=np.zeros((H,W,3),np.uint8);s.A=np.zeros((H,W),np.uint8);s.used=False;s.txt=[]
    def _p(s,P):return np.round(np.asarray(P,float)*16).astype(np.int32)
    def line(s,P,c,w=3,a=1.,closed=False):
        if a<=.01:return
        s.used=True;P=s._p(P).reshape(-1,1,2);k=tuple(int(v*a) for v in c);cv2.polylines(s.L,[P],closed,k,int(w),cv2.LINE_AA,4);cv2.polylines(s.A,[P],closed,int(255*a),int(w),cv2.LINE_AA,4)
    def fill(s,P,c,a=1.):
        if a<=.01:return
        s.used=True;P=s._p(P).reshape(-1,1,2);cv2.fillPoly(s.L,[P],tuple(int(v*a) for v in c),cv2.LINE_AA,4);cv2.fillPoly(s.A,[P],int(255*a),cv2.LINE_AA,4)
    def dot(s,p,r,c,a=1.):
        if a<=.01:return
        s.used=True;p=tuple(int(v) for v in s._p(p));cv2.circle(s.L,p,int(r*16),tuple(int(v*a) for v in c),-1,cv2.LINE_AA,4);cv2.circle(s.A,p,int(r*16),int(255*a),-1,cv2.LINE_AA,4)
    def arrow(s,p,d,c,w=9,a=1.):
        p=np.asarray(p,float);d=np.asarray(d,float);L=np.linalg.norm(d)
        if L<3 or a<.01:return
        u=d/L;n=np.array([-u[1],u[0]]);h=min(w*3.2,L*.6);b=p+u*(L-h);s.fill([p+n*w/2,b+n*w/2,b+n*h*.55,p+d,b-n*h*.55,b-n*w/2,p-n*w/2],c,a)
    def text(s,x,y,t,sz=34,f='im',c=WHT,a=1.,anc='l',tr=0,sh=1.):
        if a>.01:s.txt.append((x,y,t,sz,f,c,a,anc,tr,sh))
    def put(s,b,glow=.55):
        if s.used:
            L=s.L.astype(np.float32);A=s.A.astype(np.float32)[...,None]/255
            g=cv2.resize(cv2.GaussianBlur(cv2.resize(s.L,(W//4,H//4),interpolation=cv2.INTER_AREA),(0,0),7),(W,H)).astype(np.float32)
            b=b*(1-A)+L+g*glow
        for x,y,t,sz,f,c,a,anc,tr,sh in s.txt:
            m,shd,ox,oy,w=glyph(t,sz,f,tr);x0=int(round(x-ox-(0 if anc=='l' else w/2 if anc=='m' else w)));y0=int(round(y-oy));h_,w_=m.shape
            X0,Y0,X1,Y1=max(0,x0),max(0,y0),min(W,x0+w_),min(H,y0+h_)
            if X1<=X0 or Y1<=Y0:continue
            r=b[Y0:Y1,X0:X1];mm=m[Y0-y0:Y1-y0,X0-x0:X1-x0,None];ss_=shd[Y0-y0:Y1-y0,X0-x0:X1-x0,None];r*=1-ss_*.72*a*sh;r*=1-mm*a;r+=mm*a*np.float32(c)
        return b
FN=dict(i='inter-latin-400-normal',im='inter-latin-500-normal',ib='inter-latin-600-normal',c='cormorant-garamond-latin-500-normal',cb='cormorant-garamond-latin-600-normal',ci='cormorant-garamond-latin-500-italic',x='inter-ext')
@functools.lru_cache(400)
def glyph(t,sz,f,tr):
    F=ImageFont.truetype(f'fonts/{FN[f]}.ttf',sz);w=sum(F.getlength(c)+tr for c in t)-tr if tr else F.getlength(t);m=int(sz*.8)+10
    I=Image.new('L',(int(w)+2*m,int(sz*1.5)+2*m));d=ImageDraw.Draw(I);y=m+sz
    if tr:
        x=m
        for c in t:d.text((x,y),c,font=F,fill=255,anchor='ls');x+=F.getlength(c)+tr
    else:d.text((m,y),t,font=F,fill=255,anchor='ls')
    s=np.clip(np.asarray(I.filter(ImageFilter.GaussianBlur(sz*.22+3))).astype(np.float32)/255*1.7,0,1);return np.asarray(I).astype(np.float32)/255,s,m,y,w
yy,xx=np.mgrid[0:H,0:W].astype(np.float32);VIG=(1-.42*(((xx/W-.5)**2+(yy/H-.5)**2)))[...,None]
_r=np.random.default_rng(1);GR=[_r.normal(0,1.6,(H,W,1)).astype(np.float32) for _ in range(6)]
def grade(b,k,v=1.):
    if v:b=b*VIG
    return b+GR[k%6]
# ---------------- physics of the swing (nonlinear pendulum, drag 5% a swing, steady push of 8 N for 0.8 s on 25 kg)
Lc=2.4;g=9.81;T0=2*np.pi*np.sqrt(Lc/g);ZT=.05/T0;ACC=8/25;DT=1/960
def swing(T,mode,start=0.,skip=(),pre=0,period=None,speed=1.,nmax=999):
    """returns per film frame: angle, push level 0/1, number of pushes so far, sign of the work the push does, amplitude estimate"""
    th=om=0.;t=-0.;out=[];n=0;pe=-1.;cyc=-1;tb=0.;lo=0.;A=0.;k=0;last=0.;j=0;tt=0.
    # `pre` pushes are simulated before the clip starts
    warm=pre>0;clip0=None
    while True:
        beg=False
        if period is None:
            if (n==0 and cyc<0 and (warm or tt>=start)) or (cyc>=0 and last<=0 and om>0 and t>tb+.8):
                cyc+=1;tb=t
                if cyc not in skip and n<nmax:beg=True
        elif tt>=start+j*period:j+=1;beg=True
        last=om
        if beg:
            n+=1;pe=t+.8
            if warm and n==pre and clip0 is None:clip0=t-.35;
        P=1. if t<pe else 0.
        om+=(-g/Lc*np.sin(th)-2*ZT*om+P*ACC/Lc)*DT;th+=om*DT;t+=DT
        if clip0 is not None or not warm:
            c=(t-clip0) if warm else t;tt=t
            while k<int(T*FPS)+2 and c>=k/FPS*speed:out.append((th,P,n,np.sign(om)*P,0));k+=1
            if k>=int(T*FPS)+2:break
        elif t>900:break
    return np.array(out)
S1=swing(21,'r',start=22.6-20.1,skip=(1,2))            # b1,b2 from 20.1 s
S2=swing(13.5,'r',pre=20)                               # 'after twenty'
S3=swing(8.8,'w',start=.5,period=T0*.72,speed=2.)       # wrong rhythm, 2x speed
S4=swing(8.6,'r',pre=26)
S5=swing(17.6,'r',pre=60)
S6=swing(13,'r',pre=24)
MC=Cam((0.05,-7.6,1.5),(0.05,0,1.45),40);PIV=MC([(0,0,2.95)])[0]
ANG=np.linspace(-41,41,42)
def swing_shot(S,t,dad=True,z=1.,cx=.5,cy=.6,dadA=None):
    k=min(int(round(t*FPS)),len(S)-1);th=S[k,0];Tz=Z(z,cx,cy);b=zoom(img('sw/bg.jpg'),z,cx,cy)
    Mz=np.float32([[z,0,(1-z)*cx*W],[0,z,(1-z)*cy*H],[0,0,1]])
    if dad:
        # amplitude over the last swing sets how far back the parent stands
        w=S[max(0,k-90):k+90,0];Am=max(.09,-w.min()*1.93);X0=-.78;X=-.54-(Am-.09)*1.0 if dadA is None else dadA
        bx=lambda j:np.sin(S[min(max(j,0),len(S)-1),0])*1.93-.20
        on=S[k,1]
        # reach follows her back while pushing, draws back afterwards, comes forward just before she arrives
        nx=next((j for j in range(k,min(k+12,len(S))) if S[j,1]>0),None);pv=next((j for j in range(k,max(k-14,-1),-1) if S[j,1]>0),None)
        rest=.24;R=rest
        rr=lambda j:np.clip(bx(j)-X+.15,.22,.74)
        if on:R=rr(k)
        elif nx is not None:u=1-(nx-k)/12;R=rest+(rr(nx)-rest)*ss(0,1,u)
        elif pv is not None:u=(k-pv)/14;R=rr(pv)+(rest-rr(pv))*ss(0,1,u)
        i=int(np.clip(round((R-.22)/.52*13),0,13));dx=(MC([(X,0,0)])-MC([(X0,0,0)]))[0,0];M=Mz@np.float32([[1,0,dx],[0,1,0],[0,0,1]]);over(b,rgba(f'sw/dad{i:03d}.png'),M[:2])
    d=np.degrees(th);i=int(np.argmin(abs(ANG-d)));r=d-ANG[i]
    M=np.vstack([cv2.getRotationMatrix2D((float(PIV[0]),float(PIV[1])),r,1.),[0,0,1]]);over(b,rgba(f'sw/girl{i:03d}.png'),(Mz@M.astype(np.float32))[:2])
    return b,k,th,Tz
def along(th,r,off=0):return MC([(np.sin(th)*r+off*np.cos(th),-.3,2.95-np.cos(th)*r+off*np.sin(th))])[0]
def push_arrow(o,S,k,Tz,signed=False):
    if S[k,1]>0:
        j=k
        while j>0 and S[j-1,1]>0:j-=1
        a=ss(-1,3,k-j)*1.;good=S[k,3]>=0 or not signed
        th=S[k,0];p=Tz(along(th,1.30,-.32));e=Tz(along(th,1.30,.38));o.arrow(p,e-p,GOLD if good else RED,16,a)
        if signed:o.text(*(Tz(along(th,1.12,-.25))),'helps' if good else 'undoes',32,'ib',GOLD if good else RED,a)
# ---------------- wine glass
GC=Cam((0,-46,74),(-.6,0,18.3),150)
def rimcurve(a,n=160):
    T=np.linspace(0,2*np.pi,n,endpoint=False);r=2.97+a*np.cos(2*T);v=-a/2*np.sin(2*T);return np.stack([r*np.cos(T)-v*np.sin(T),r*np.sin(T)+v*np.cos(T),np.full(n,20.05)],-1)
def glass_top(a):
    i=int(np.clip(round((a/.5+1)/2*30),0,30));return img(f'top/{i:03d}.jpg').copy()
@functools.lru_cache(2)
def ringing():
    # what the eye sees at full swing: the average over one vibration, sin-weighted
    n=len([f for f in os.listdir(O+'hero') if f.endswith('.jpg')]);A=np.linspace(-1,1,n);ph=np.sin(np.linspace(0,2*np.pi,400,endpoint=False));w=np.array([np.maximum(0,1-abs(ph-a)*(n-1)/2).sum() for a in A]);w/=w.sum()
    return sum(w[i]*(img(f'hero/{i:03d}.jpg')/255)**2.2 for i in range(n))**(1/2.2)*255
def hero(m):return img('hero0.jpg')*(1-m)+ringing()*m if m>0 else img('hero0.jpg').copy()
SPK=(395,640)
def waves(o,t,a):
    for i in range(9):
        r=150+((t*230+i*110)%990);al=a*.34*np.sin(np.pi*(r-150)/990)
        T=np.linspace(-.62,.62,50);o.line(np.stack([SPK[0]+r*np.cos(T),SPK[1]-90+r*np.sin(T)*.9],-1),ICE,3,al)
# ---------------- bridge growth: x''+2 z w (1-N/160) x'+w^2 x = gentle random forcing
def growth():
    w=2*np.pi*.5;z=.007;r=np.random.default_rng(5);dt=.05;N=int(1300/dt);x=v=0.;X=np.zeros(N);n=np.zeros(N)
    for i in range(N):
        t=i*dt;n[i]=min(100+t*.0846,210);v+=(-2*z*w*(1-n[i]/160)*v-w*w*x)*dt+r.normal(0,1)*np.sqrt(dt)*.0011;x+=v*dt;X[i]=x
    X=np.where(abs(X)>.07,np.sign(X)*(.07),X);return np.arange(N)*dt,n,X*1000
_g=None
CN=6
def crowd(k):return img(f'br/crowd/{int(np.clip(k,0,247)):04d}.jpg')
from walk import cycle
FSL=cycle(.045);FST=cycle(0.)
BC=Cam((0,-5.2,1.35),(0,0,.83),36)
# ================= the film
A2=q('a2',0,1);SHAT=A2+.12;TITLE=q('a3',0,1)+.25
E3=q('e3',3)+2.2;E4=q('e4')-.05;NS=74
def cap(o,t,a,b,s,x=960,y=1010,sz=32,c=WHT,anc='m',f='im'):o.text(x,y,s,sz,f,c,win(t,a,b),anc)
def frame(k):
    t=k/FPS;o=Ov();fade=1.;b=None;gl=.55
    if t<SHAT:                                               # opening glass
        m=ss(q('a1',2,0)+.2,SHAT-.6,t);b=zoom(hero(m*.95),1+.05*ss(0,SHAT,t),.62,.45);waves(o,t,win(t,q('a1',2),SHAT+.3,.8,.3));fade=ss(0,1.,t)
    elif t<q('b1')-.35:
        i=min(int((t-SHAT)*FPS),NS-1);b=zoom(img(f'shat/{i:03d}.jpg'),1.05,.62,.45);d=ss(TITLE-1.2,TITLE+.2,t);b=b*(1-.86*d)+np.float32([6,9,18])*.86*d*.5
        a=ss(TITLE-.1,TITLE+.9,t);o.text(960,575,'Resonance',190,'cb',(250,240,222),a,'m',int(6+10*ss(TITLE,q('b1'),t)));fade=1-ss(q('b1')-.95,q('b1')-.4,t)
    elif t<q('b3',1)-.2:                                     # first pushes
        s=t-20.1;z=1.42+.06*ss(20,40,t);b,i,th,Tz=swing_shot(S1,max(s,0),True,z,.36,.93);fade=ss(q('b1')-.35,q('b1')+.5,t);push_arrow(o,S1,i,Tz)
        n=int(S1[i,2]);
        if t>q('b2',1):o.text(1690,190,str(n),120,'cb',GOLD,ss(q('b2',1),q('b2',1)+.5,t),'m');o.text(1690,262,'push' if n==1 else 'pushes',32,'im',WHT,ss(q('b2',1),q('b2',1)+.5,t),'m')
        else:
            a=win(t,q('b1',1)+2.6,q('b1',2)+1.4)
            if a>0:
                y=.14;P=Tz(MC([(0,-.3,y),(.11,-.3,y)]));o.line([P[0]-[0,16],P[0]+[0,16]],GOLD,4,a);o.line([P[1]-[0,16],P[1]+[0,16]],GOLD,4,a);o.line(P,GOLD,4,a);o.text(P[1][0]+18,P[1][1]+12,'about 10 cm',34,'ib',GOLD,a)
    elif t<q('b5')-.05:                                      # twenty pushes, own rhythm
        t0=q('b3',1)-.2;s=t-t0;b,i,th,Tz=swing_shot(S2,s,True,1.,.5,.6);push_arrow(o,S2,i,Tz);n=int(S2[i,2]);a=win(t,t0,q('b4')+.4,.3)
        o.text(330,190,str(n),120,'cb',GOLD,a,'m');o.text(330,262,'pushes',32,'im',WHT,a,'m')
        a=win(t,t0+.4,q('b4')+.4)
        if a>0:
            P=MC([(-1,-.3,.10),(0,-.3,.10),(1,-.3,.10)])
            for p in P:o.line([p-[0,18],p+[0,18]],GOLD,4,a)
            o.line([P[0],P[2]],GOLD,4,a);o.text((P[1][0]+P[2][0])/2,P[1][1]+48,'1 metre',34,'ib',GOLD,a,'m');o.text((P[1][0]+P[0][0])/2,P[1][1]+48,'1 metre',34,'ib',GOLD,a,'m')
        a=win(t,q('b4',1)+1.6,q('b5')-.1)                      # rope length
        if a>0:o.line([along(th,.10,.10),along(th,2.40,.10)],ICE,4,a);p=along(th,1.0,.22);o.text(p[0]+14,p[1],'length sets the rhythm',36,'ib',WHT,a)
        a=win(t,q('b4',2),q('b5')-.05,.3,.3)
        if a>0:
            # clock runs one full turn per swing, starting from the moment she turns to come forward
            j=i
            while j>0 and not(S2[j,1]>0 and S2[j-1,1]==0):j-=1
            el=(i-j)/FPS;c=np.array([330,190]);u=np.linspace(-np.pi/2,-np.pi/2+2*np.pi*min(1,el/T0),60);o.line(np.stack([c[0]+70*np.cos(np.linspace(0,6.283,80)),c[1]+70*np.sin(np.linspace(0,6.283,80))],-1),GRY,3,a*.6);o.line(np.stack([c[0]+70*np.cos(u),c[1]+70*np.sin(u)],-1),GOLD,8,a);o.text(330,204,f'{min(el,9):.1f} s',40,'ib',WHT,a,'m')
    elif t<q('c1')-.35:                                      # wrong rhythm
        s=t-q('b5')+.05;b,i,th,Tz=swing_shot(S3,s,False,1.12,.5,.93);push_arrow(o,S3,i,Tz,True);a=win(t,q('b5'),q('c1')-.4);o.text(330,150,'wrong rhythm',46,'ib',WHT,a,'m');o.text(330,200,'pushes every 2.2 s, swing takes 3.1 s',30,'im',WHT,a,'m');o.text(1800,1030,'2× speed',28,'im',GRY,a,'r')
    elif t<q('c2')-.15:
        s=t-q('c1')+.35;b,i,th,Tz=swing_shot(S4,s,True);push_arrow(o,S4,i,Tz);o.text(330,190,str(int(S4[i,2])),120,'cb',GOLD,win(t,q('c1')-.3,q('c2')-.1),'m');o.text(330,262,'pushes',32,'im',WHT,win(t,q('c1')-.3,q('c2')-.1),'m')
        cap(o,t,q('c1',3)-.1,q('c2')-.1,'each swing loses 5%',1000,230,44,WHT)
    elif t<q('d1')-.45:                                      # the pushes she still carries
        t0=q('c2')-.15;s=t-t0;b,i,th,Tz=swing_shot(S5,s,True);push_arrow(o,S5,i,Tz);n=int(S5[i,2]);a=win(t,t0+.2,q('d1')-.6)
        j=i
        while j>0 and S5[j,2]==S5[i,2]:j-=1
        age=(i-j)/FPS/T0 if j>0 else .5;newp=ss(0,.8/T0,age)
        reach=max(np.sin(S5[max(0,i-80):i+80,0]).max()*2.4,.5)
        c_=.95**(np.arange(60)+min(age,1.));c_[0]*=newp;c_=c_/((.95**np.arange(60)).sum())*reach
        x=0.;m=ss(t0+.5,t0+2.2,t)*62
        for r_,w_ in enumerate(c_):
            if r_>m:break
            P=MC([(x+.004,-.35,.03),(x+w_-.004,-.35,.03),(x+w_-.004,-.35,.15),(x+.004,-.35,.15)]);f_=.95**r_;o.fill(P,tuple(np.array(GOLD)*(.35+.65*f_)+np.array([60,80,120])*(1-f_)*.5),a*(.35+.65*f_));x+=w_
        P=MC([(0,-.35,.03),(.05,-.35,.03),(x,-.35,.15)]);o.text(P[0][0]-18,P[0][1]-6,'newest push',32,'ib',GOLD,win(t,q('c2',1)-.2,q('c3')-.1),'r');o.text(P[2][0]+18,P[0][1]-6,'older pushes, fading',32,'ib',WHT,win(t,q('c2',2)-.1,q('c3')-.1),'l')
        o.text(330,190,str(n),120,'cb',GOLD,a,'m');o.text(330,262,'pushes',32,'im',WHT,a,'m')
        o.text(520,190,'1   Pushes that arrive on time',42,'ib',WHT,win(t,q('c3',1),q('d1')-.5));o.text(520,250,'2   A swing that forgets slowly',42,'ib',WHT,win(t,q('c3',1)+1.6,q('d1')-.5))
        fade=1-ss(q('d1')-.95,q('d1')-.5,t)
    elif t<q('e1')-.35:                                      # row of pendulums
        bg=img('pendbg.jpg');i=int((t-90.)*FPS)
        if i>0:
            f=img(f'pend/{min(i,639):04d}.jpg');x0,x1,y0,y1=int(.14*W)+6,int(.80*W)-6,int(.10*H)+6,int(.88*H)-6
            b=bg.copy();m=PM*min(1,i/6);b=b*(1-m)+f*m
        else:b=bg.copy()
        z=1.0+.13*ss(q('d1'),q('d3'),t);b=zoom(b,z,.45,.42);fade=ss(q('d1')-.45,q('d1')+.4,t)*(1-ss(q('e1')-.75,q('e1')-.4,t))
        o.text(1700,250,'the bar moves',30,'im',GRY,win(t,q('d1',1),q('d2')-.1),'m');o.text(1700,305,'5 mm each way',40,'ib',GOLD,win(t,q('d1',1),q('d2')-.1),'m')
        a=win(t,q('d3',2)-.2,q('d4')+.0);o.text(1660,300,'Resonance',84,'cb',GOLD,a,'m');o.text(1660,352,'pushes in step with',30,'im',WHT,a,'m');o.text(1660,392,'a thing’s own rhythm',30,'im',WHT,a,'m')
        a=win(t,q('d5')+.2,q('e1')-.5);o.text(1660,300,'one push rhythm in,',32,'im',WHT,a,'m');o.text(1660,344,'one swing picked out',32,'ib',GOLD,a,'m')
        o.text(1800,1030,'3× speed',28,'im',GRY,win(t,90,q('e1')-.4),'r')
    elif t<q('e3',2)+3.2:                                    # rim, seen from above, slowed and enlarged
        t0=q('e1',1)+.9;P=1.6
        if t<q('e2')-.1:A_=np.exp(-(t-t0)/9)*ss(t0,t0+.08,t)*.42 if t>t0 else 0.;ph=(t-t0)/P
        else:A_=.05+.45*ss(q('e2')-.1,q('e3',2)+3.2,t)**.9;ph=(t-q('e2'))/P
        a_=A_*np.sin(2*np.pi*ph)
        b=glass_top(a_);z=1.+.06*ss(q('e1'),q('e3',2)+3,t);b=zoom(b,z,.5,.42);Tz=Z(z,.5,.42);fade=ss(q('e1')-.35,q('e1')+.4,t)
        al=win(t,q('e1',1)-.1,q('e3',2)+3.2,.5,.2);r0=Tz(GC(rimcurve(0)))
        for j in range(0,160,8):o.line(r0[j:j+5],WHT,2,al*.55)
        o.line(Tz(GC(rimcurve(a_))),GOLD,6,al,True)
        if q('e1',1)+.2<t<q('e2')-.1:
            u=ss(t0-.5,t0,t)*(1-ss(t0,t0+.7,t));p=Tz(GC([(3.3,-.2,20)]))[0];o.arrow(p+[230-60*u,-40+10*u],[-150,28],WHT,14,win(t,t0-.7,t0+.8,.3,.4));o.text(p[0]+150,p[1]-70,'tap',36,'ib',WHT,win(t,t0-.7,t0+.8,.3,.4))
        cap(o,t,q('e1',2)+3.8,q('e2')-.2,'about 600 squeezes a second',960,1000,38,GOLD)
        if t>q('e2'):
            pu=max(0,-np.cos(2*np.pi*ph))**.7;p=Tz(GC(rimcurve(a_)))[80];aa=win(t,q('e2')+.1,q('e3',2)+3.1);o.arrow(p-[250,0],[190,0],ICE,18,aa*min(1.,1.5*pu))
            for j in range(5):
                xw=((ph-.5)*210+j*210)%1050;xx_=p[0]-1050+xw;hh=250;T=np.linspace(-1,1,30);o.line(np.stack([xx_+40*(1-T*T),p[1]+hh*T],-1),ICE,3,aa*.30*np.sin(np.pi*min(1,xw/1000)))
            cap(o,t,q('e2',1)+.3,q('e3')-.05,'each push adds about 0.002 mm',960,1000,38,ICE);cap(o,t,q('e3',1),q('e3',2)-.05,'about 1,000 pushes carried at once',960,1000,38,GOLD);cap(o,t,q('e3',2)+.8,q('e3',2)+3.2,'2 mm each way',960,1000,44,GOLD)
        o.text(1880,1050,'motion slowed and enlarged',26,'im',GRY,al*.9,'r')
    elif t<E4:                                               # it breaks
        if t<E3:b=zoom(hero(1.),1.32,.62,.12);waves(o,t,.8*(1-ss(E3-.3,E3,t)))
        else:b=zoom(img(f'shat/{min(int((t-E3)*FPS),NS-1):03d}.jpg'),1.32,.62,.12)
        fade=1-ss(E4-.3,E4,t)*.9
    elif t<q('f1')-.4:                                       # one percent flat
        s=np.roll(img('hero0.jpg'),-690,1);
        s[:,W-690:]=0;ed=np.clip((xx-(W-690-260))/260,0,1)[...,None];b=s*(1-ed)+np.float32([7,10,20])*ed;fade=ss(E4,E4+.5,t)*(1-ss(q('f1')-.8,q('f1')-.45,t))
        Q=3500;x0,x1,yb,yt=930,1800,830,250;u=np.linspace(-1.5,1.5,1201);r=1+u/100;y=1/np.sqrt((1-r*r)**2+(r/Q)**2)/Q;gr=ss(E4+.2,E4+1.5,t);n=int(len(u)*gr);X=x0+(u+1.5)/3*(x1-x0);Y=yb-y*(yb-yt)
        o.line([(x0,yb),(x1,yb)],GRY,2,.8)
        if n>2:o.line(np.stack([X[:n],Y[:n]],-1),GOLD,5,1.)
        o.text((x0+x1)/2,yb+52,'pitch of the note',30,'im',GRY,gr,'m');o.text(x0-0,yt-60,'size of the rim’s swing',30,'im',GRY,gr)
        a=ss(E4+1.2,E4+1.7,t);v=-1.*ss(q('e4')+1.2,q('e4')+2.4,t);rr=1+v/100;yv=1/np.sqrt((1-rr*rr)**2+(rr/Q)**2)/Q;o.dot((x0+(v+1.5)/3*(x1-x0),yb-yv*(yb-yt)),11,WHT,a)
        a=ss(q('e4')+2.4,q('e4')+3,t);px=x0+.5/3*(x1-x0);o.text(px,yb-96,'1% too low',32,'ib',WHT,a,'m');o.text(px,yb-50,'70 times smaller',32,'ib',ICE,a,'m')
    elif t<q('f3')-.1:                                       # London
        if t<q('f2')-.15:b=crowd((t-q('f1')+.4)*FPS).copy();b=zoom(b,1.0+.03*ss(156,167,t),.5,.4);fade=ss(q('f1')-.4,q('f1')+.4,t)
        else:b=zoom(crowd(8+(t-q('f2')+.15)*FPS),1.75,.52,.93)
        cap(o,t,q('f1')+.5,q('f1',1)-.1,'London, June 2000',430,150,44,WHT)
        a=win(t,q('f1',1)+3.4,q('f2')-.1)
        if a>0:o.arrow((960,985),(-70,0),GOLD,12,a);o.arrow((960,985),(70,0),GOLD,12,a);o.text(960,1050,'up to 7 cm each way',36,'ib',GOLD,a,'m')
    elif t<q('f4')-.15:                                      # one walker
        fade=1-ss(q('f4')-.5,q('f4')-.17,t);s=t-q('f3')+.1;tc=q('f3',4)-.1;sl=t>=tc
        if sl:i=int((t-tc)*FPS)%96;b=img(f'br/slide/{i:04d}.jpg').copy();F_=FSL;D=.045*np.sin(2*np.pi*i/96);vd=np.cos(2*np.pi*i/96)
        else:
            ii=int(s*FPS);i=(ii-int((tc-q('f3')+.1)*FPS))%48;b=img(f'br/still/{i:04d}.jpg').copy();F_=FST;D=0;vd=0
        z=1.12;b=zoom(b,z,.5,.80);Tz=Z(z,.5,.80)
        i0=(i//24)*24;fm=np.mean([F_[j][2] for j in range(i0,i0+24)]);side=F_[i0+2][1];u=(i-i0)/24;aa=win(t,q('f3',1)+.2,q('f4')-.2)*np.sin(np.pi*min(1,u*1.0))**.6
        p=Tz(BC([(D+.13*np.sign(fm),0,.02)]))[0];o.arrow(p,[fm*5.2,0],GOLD if not sl or fm*vd>=0 else RED,20,aa)
        if sl:o.arrow((960,1010),(170*vd,0),ICE,12,.95);o.text(960+(-120 if vd>0 else 120),1022,'floor',30,'ib',ICE,.95,'r' if vd>0 else 'l')
        o.text(330,860,'sideways push of each step',30,'im',GOLD,win(t,q('f3',1)+.2,q('f4')-.2),'m')
        cap(o,t,q('f3',3),tc,'they cancel out',1590,860,36,WHT);cap(o,t,q('f3',5)+.6,q('f4')-.2,'with the motion, on average',1560,860,36,WHT)
        o.text(1880,60,'half speed, pushes calculated',26,'im',GRY,win(t,q('f3',1),q('f4')-.2),'r')
    elif t<q('f5')-.3:                                       # critical crowd
        global _g
        if _g is None:_g=growth()
        TT,NN,XX=_g;b=cv2.GaussianBlur(cv2.resize(crowd(20+(t-q('f4'))*12),(480,270),interpolation=cv2.INTER_AREA),(0,0),5);b=cv2.resize(b,(W,H))*.30+np.float32([5,8,16]);fade=ss(q('f4')-.15,q('f4')+.3,t)
        u=np.clip(np.interp(t,[q('f4')+.6,q('f4',1)+3.4,q('f4',2)+.2,q('f4',3)+1.3],[0,.60,.66,1.]),0,1);x0,x1,yc=260,1660,560;m=int(u*(len(TT)-1));st=6;X=x0+np.arange(0,m,st)/len(TT)*(x1-x0);Y=yc-XX[:m:st]*3.9
        ic=np.argmax(NN>=160)/len(TT);xc=x0+ic*(x1-x0);o.line([(x0,yc),(x1,yc)],GRY,2,.5)
        if len(X)>2:o.line(np.stack([X,Y],-1),GOLD,2,1.)
        a=ss(q('f4',1)+2.4,q('f4',1)+3,t);o.line([(xc,yc-290),(xc,yc+290)],ICE,3,a*.9);o.text(xc,yc-312,'about 160 people',36,'ib',ICE,a,'m')
        o.text(x0,170,str(int(NN[m])),120,'cb',WHT,1);o.text(x0+200,168,'people walking',36,'im',WHT,1);o.text(x0,yc+330,'sideways sway of the bridge, calculated',28,'im',GRY,1);fade*=1-ss(q('f5')-.6,q('f5')-.32,t)
        gl=.3
    elif t<q('f6')-.3:                                       # who times the pushes; Tacoma
        if t<q('f5',1)-.25:b=zoom(crowd(100+(t-q('f5')+.3)*FPS),1.3,.5,.45);fade=ss(q('f5')-.3,q('f5')+.1,t);cap(o,t,q('f5')+.1,q('f5',1)-.3,'engineers call it feedback',430,150,42,WHT)
        else:
            s=t-q('f5',1)+.25;ph=(s/5.0)%1;i=int(round((ph if ph<.5 else 1-ph)*2*59));b=zoom(img(f'br/tac/{i:04d}.jpg'),1+.05*s/9,.72,.5);b=np.clip((b-128)*1.16+122,0,255)
            cap(o,t,q('f5',1)+.3,q('f5',2)-.1,'Tacoma Narrows, November 1940',960,130,44);o.text(1880,1050,'reconstruction',26,'im',GRY,.9,'r');fade=1-ss(q('f6')-.6,q('f6')-.32,t)
    elif t<q('g1')-.35:                                      # the cure
        if t<q('f6',2)-.2:b=zoom(img('br/under/0000.jpg'),1.02+.10*ss(q('f6')-.3,q('f6',2),t),.45,.55);fade=ss(q('f6')-.3,q('f6')+.2,t);cap(o,t,q('f6',1)+.4,q('f6',2)-.3,'dampers soak up the sway',1420,960,38,GOLD)
        else:b=img(f'br/calm/{min(int((t-q("f6",2)+.2)*FPS),99):04d}.jpg').copy();cap(o,t,q('f6',2),q('g1')-.5,'2,000 people',430,150,44);fade=1-ss(q('g1')-.7,q('g1')-.37,t)
    else:
        s=t-q('g1')+.35;b,i,th,Tz=swing_shot(S6,s,True,1.0+.10*ss(q('g1'),DUR,t),.5,.65);fade=ss(q('g1')-.35,q('g1')+.4,t)*(1-ss(DUR-1.8,DUR-.4,t));push_arrow(o,S6,i,Tz)
        o.text(520,150,'1   Pushes that arrive on time',44,'ib',WHT,win(t,q('g1',1)+1.6,DUR-1.0));o.text(520,220,'2   Little lost in between',44,'ib',WHT,win(t,q('g1',1)+3.6,DUR-1.0))
    b=grade(b,k);b=o.put(b,gl)
    return np.clip(b*float(fade),0,255).astype(np.uint8)
_m=np.zeros((H,W),np.float32);_m[int(.10*H)+20:int(.88*H)-20,int(.14*W)+20:int(.80*W)-20]=1;PM=cv2.GaussianBlur(_m,(0,0),9)[...,None]
if __name__=='__main__':
    for a in sys.argv[2:]:
        k=int(round(float(a)*FPS))
        try:cv2.imwrite(f'{sys.argv[1]}/t{float(a):06.2f}.jpg',frame(k)[...,::-1])
        except FileNotFoundError as e:print(a,'missing',e)
