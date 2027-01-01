from scene import *
import lab
D53=float(np.arcsin(.8));B8=.8;G8=1/.6;INK=(.95,.95,.97)
SUN2=np.array([.080,.030,-1.])/1.0037;TAIL=np.array([1.,.52,.10]);NEAR=np.array([.12,.70,1.]);tT=(1.,.76,.40);tN=(.52,.86,1.);RED=np.array([1.,.10,.08])
IQ=[]
IP=ctx.program(vertex_shader='#version 330\nin vec2 p;in vec2 t;out vec2 u;void main(){u=t;gl_Position=vec4(p.x/960.-1.,1.-p.y/540.,0,1);}',fragment_shader='#version 330\nin vec2 u;out vec4 o;uniform sampler2D s;uniform float a;uniform int solid;uniform vec3 c;void main(){o=vec4((solid==1?c:texture(s,u).rgb)*a,a);}')
ib=ctx.buffer(reserve=96,dynamic=True);ia=ctx.vertex_array(IP,[(ib,'2f 2f','p','t')]);_im={}
def img(name,x,y,w,h,a=1.,crop=(0,0,1,1)):
    if a>.003: IQ.append((name,x,y,w,h,a,crop,None))
def plate(x,y,w,h,col,a=1.):
    if a>.003: IQ.append((None,x,y,w,h,a,(0,0,1,1),col))
def itex(n):
    if n not in _im:
        im=Image.open('../img/'+n).convert('RGB');t=ctx.texture(im.size,3,im.tobytes(),alignment=1);t.build_mipmaps();t.filter=(moderngl.LINEAR_MIPMAP_LINEAR,moderngl.LINEAR);_im[n]=t
    return _im[n]
def imgs():
    out.use();add()
    for n,x,y,w,h,a,c,col in IQ:
        ib.write(np.array([x,y,c[0],c[1],x+w,y,c[2],c[1],x,y+h,c[0],c[3],x+w,y+h,c[2],c[3]],'f4').tobytes())
        if col is None:
            t=itex(n) if isinstance(n,str) else n;t.use(0);IP['s']=0;IP['solid']=0
        else: IP['solid']=1;IP['c']=tuple(col)
        IP['a']=float(a);ia.render(moderngl.TRIANGLE_STRIP,4)
    IQ.clear()
def two(): fb.use();ctx.scissor=None;add()
def clear(c=(0,0,0)): fb.use();ctx.scissor=None;fb.clear(*c,1)
def border(r,w=12,a=1.,col=(.92,.90,.86)):
    x,y,W_,H_=r
    for q in((x-w,y-w,W_+2*w,w),(x-w,y+H_,W_+2*w,w),(x-w,y,w,H_),(x+W_,y,w,H_)): plate(*q,col,a)
def seg(p,q,col,wd=2.,a=1.): line(np.linspace(p,q,8),np.asarray(col)*a,wd,a)
def brak(p,q,col,a=1.,tk=11,wd=2.2):
    p=np.array(p,float);q=np.array(q,float);u=(q-p)/(np.linalg.norm(q-p)+1e-6);n=np.array([-u[1],u[0]])*tk;seg(p,q,col,wd,a);seg(p-n,p+n,col,wd,a);seg(q-n,q+n,col,wd,a)
def chip(s,t,a,b,y=1010,sz=30,x=960,col=tW,anc='m',f='i'): text(s,x,y,sz,f,col,win(t,a,b,.5,.5),anc)
def tele(h=1.,y=1.3,x=0,D=42.): # long lens, h metres tall in the picture
    return cam((x,y,D),(x,y,0),2*np.degrees(np.arctan(h/2/D)))
DY=.86
def die(x=0,b=B8,k=1.,g=None,tau=0.,y=DY,kind=1): return (kind,x,y,0,.5,b,gam(b) if g is None else g,k,tau)
def snap(r,h=1.75,alpha=1.,dusk=.55,y=None,**k):
    """a framed photograph (long lens, 42 m away) in screen rectangle r"""
    c=tele(h,DY+.02 if y is None else y);c['f']*=r[3]/c['h'];shoot(c,tuple(int(v) for v in r),dusk=dusk,alpha=alpha,**k);return c
A=lambda i,j=0,e=0:q(i,j,e)
# ============================================================ shots
def s_beauty(t):
    u=ss(0,7.2,t);a=-.62+.34*u;d=5.6-.7*u;shoot(cam((np.sin(a)*d,1.5-.25*u,np.cos(a)*d),(0,1.02,0),30),mov=die(b=0.,g=1.,y=1.05),dusk=.55*float(ss(0,1.2,t)),t=t)
    chip('A die, one meter wide',t,2.0,6.6)
def s_squash(t):
    z=ss(A('a2')-.4,A('a2',1,1),t);c=tele(3.4-.5*z,1.2);m=ss(A('a2')+1.5,A('a2')+3.0,t);g=1+(G8-1)*m;shoot(c,mov=die(k=0.,g=g),dusk=.55,t=t);two()
    w=.5/g;P=proj(c,[[-w,1.52,.5],[w,1.52,.5]]);a=win(t,A('a2')+.5,A('a3')-.4);brak(P[0],P[1],tW,a);text(f'{100/g:.0f} cm',P.mean(0)[0],P[0,1]-26,44,'ib',tW,a,'m')
    chip('its length, measured at one moment: 60% at 0.8 of light speed',t,A('a2',1)-.2,A('a3')-.5)
FL=A('a3',1,1)+1.75
def s_shot(t):
    c=tele(5.6,1.9);tf=min(t,FL);x=5.0*(tf-FL);shoot(c,mov=die(tau=x/B8),dusk=.55,t=tf);two()
    a=win(t,A('a3',1)+.3,FL-.12,.4,.1);P=proj(c,[[-.3,DY-.5,0],[.3,DY-.5,0],[.3,DY+.5,0],[-.3,DY+.5,0],[-.3,DY-.5,0]])
    for i in range(4):
        n=7 if i%2==0 else 11
        for j in range(n): seg(P[i]+(P[i+1]-P[i])*(j+.1)/n,P[i]+(P[i+1]-P[i])*(j+.6)/n,tW,2.4,a)
    text('expected',P[:4].mean(0)[0],P[2,1]-26,32,'im',tW,a,'m')
    chip('slowed down about 50 million times',t,A('a3')+.3,FL+.1)
    return 1.
def flashw(t): return float(np.exp(-((t-FL)/.05)**2) if t<FL else np.exp(-(t-FL)/.16))
def s_photo(t):
    clear((.006,.008,.014));u=ss(A('a5')-.7,A('a5')+.4,t);z=ss(FL+.4,FL+1.0,t)
    w=1180-240*u;h=800-120*u;x=960-w/2+330*u;y=120+50*u;r=(x,y,w,h);snap(r,h=1.95-.12*ss(FL,A('a6'),t),mov=die(),t=FL);border(r)
    if u>0:
        r2=(960-790-(1-u)*300,y+60,440,h-120);snap(r2,h=1.95*(h-120)/h,mov=die(k=0.),t=FL,alpha=float(u));border(r2,10,u)
        text('expected',r2[0]+220,r2[1]+r2[3]+58,34,'im',tG,u,'m');text('photographed',x+w/2,y+h+58,34,'im',tW,u,'m')
    c=tele(1.95,DY+.02);k=ss(A('a5',2)+.8,A('a5',2)+1.4,t)*(1-ss(A('a6')-.6,A('a6')-.2,t))
    if k>0: text('the tail',x+w*.36,y+74,38,'ib',tT,k,'m');two();arrow((x+w*.36,y+90),(0,62),TAIL*1.2,3,18)
    chip('Exact calculation. Changes in color and brightness are left out.',t,A('a5')+.5,A('a6')-.3,1030,24)
TT0=A('a6',1,1)+.45;TT1=A('b1')-.35
def s_fly(t):
    a0=A('a6')-.35;x=-2.6+.95*(t-a0);k=ss(TT0-.4,TT0+1.2,t);c=tele(5.0+1.2*k,1.75+.25*k,x=.25*x);shoot(c,mov=die(tau=x/B8),dusk=.55*(1-.25*k),t=t,sun=np.array([.078,.030,-1.])/1.0035);two()
    P=proj(c,[[x+.95,DY,0],[x+1.75,DY,0]]);a=win(t,a0+.4,TT0-.3);
    if a>0: arrow(P[0],(P[1]-P[0]),np.array(tW)*a,3,20,0)
    chip('It flew straight. No spin.',t,a0+.5,TT0-.2,1000,32,col=tW)
    b=win(t,TT0,TT1+.2,.8,.5);text('Why Fast Objects',960,330,118,'cb',INK,b,'m');text('Look Rotated',960,455,118,'cb',INK,b,'m');text('T H E   P E N R O S E – T E R R E L L   E F F E C T',960,540,25,'im',tT,b*ss(TT0+.7,TT0+1.4,t),'m')
def bg(t,k=1.): # quiet dark slate
    shoot(cam((0,60,1.2),(0,0,1.2),4.2,up=(0,0,-1)),env=1,aa=1,dusk=1.)
LAMPS=[(1160,350,(1.,.55,.15)),(760,560,(.2,.75,1.)),(360,760,(1.,.25,.35))]
def s_what(t):
    bg(t);two();C0=np.array([1610,555.]);V=215.;arr=[A('b1',2,1)-.5,A('b2',0,1)+.1]
    for x,y,cn in LAMPS:
        cn=np.array(cn);p=np.array([x,y],float);d=C0-p;L=np.linalg.norm(d);u=d/L;gl=.35
        seg(p,C0-u*112,cn*.05,1.5,0.)
        for n,T1 in enumerate(arr):
            s=t-(T1-L/V)
            if s>0: gl+=1.8*np.exp(-s*2.2)
            if 0<s<L/V-.5:
                q_=p+u*s*V
                for j in range(14): dots(q_-u*j*9,20*(1-j/16),cn*.35*(1-j/14)**2)
                dots(q_,34,cn*.8);dots(q_,17,cn*2.4);dots(q_,8,np.ones(3)*2.4)
        dots(p,120,cn*.10*gl);dots(p,60,cn*.45*gl);dots(p,24,cn*1.8*gl,3,0.);dots(p,12,np.ones(3)*.9*gl,2)
    tag=[('leaves last',0),('',1),('leaves first',2)]
    k=win(t,A('b2')+.1,A('b3')-.4)
    for s,i in tag:
        if s: text(s,LAMPS[i][0],LAMPS[i][1]-58,34,'im',tW,k,'m')
    # camera
    camicon(C0,2.0,-1);a=max(0.,*[float(ss(T1-.1,T1+.1,t)*np.exp(-max(t-T1,0)*.9)) for T1 in arr]);dots(C0+(-100,0),150,np.array([1.,.85,.6])*a*.8)
    chip('one photo = light arriving at one moment',t,A('b1',2),A('b3')-.4,960,34,col=tW)
def camicon(p,s=1.,dr=-1,rot=False):
    """small camera, lens pointing left (dr=-1) or up (rot)"""
    def T(x,y): return np.array([p[0]+y*s,p[1]+x*s]) if rot else np.array([p[0]-dr*x*s*-1*-1,p[1]+y*s])
    def box(x0,y0,x1,y1,c):
        a,b,c_,d=T(x0,y0),T(x1,y0),T(x0,y1),T(x1,y1);fill(np.array([a,b]),np.array([c_,d]),c,1.)
    box(-20,-40,48,40,(.085,.095,.12));box(-20,-40,48,-34,(.30,.33,.40));box(-48,-26,-20,26,(.05,.055,.07));box(-54,-30,-46,30,(.32,.35,.42))
# ---- seen from above. true map: x = 270 px per metre, light goes straight down (far camera), tau in metres of light travel
PX=262.;X0=880.;YN=412.;STR=905.
def scr(x,z): return np.array([X0+x*PX,YN+z*PX])
def topcam():
    c=cam((0,60,0),(0,0,0),4.,up=(0,0,-1));c['f']=PX*(60-1.);return c # scale holds for the die's top face
def tau_of(t):
    a=A
    return float(kf(t,(A('b3')-.6,-3.6),(A('b3',3)-.2,-1.),(A('b4')+.4,-1.),(A('b4',0,1)-.3,0.),(A('b5')+.3,0.),(A('b5',0,1)+1.0,(STR-YN)/PX+.02),(A('c1')-.35,(STR-YN)/PX+1.2)))
def top(t,tau,mode):
    c=topcam();cx=(960-X0)/PX;cz=(540-YN)/PX;c['pos']=np.array([cx,60.,cz]);x=B8*tau+.3
    shoot(c,mov=(1,x,.5,-.5,.5,0.,G8,0.,0.),env=1,t=t);two()
    camicon((X0-.1*PX,1016),.62,rot=True);return x
def photons(tau,which='tn',size=1.,hide=None,upto=99):
    """light that will arrive together: tail points leave at tau=-depth, near side at 0"""
    if 't' in which:
        for i,q_ in enumerate(np.linspace(1,.06,11)):
            s=tau+q_
            if s>=0:
                z=-q_+s;p=scr(-B8*q_,min(z,(STR-YN)/PX));tr=min(s,.42);hd=z<(STR-YN)/PX
                if hd:
                    big=1.5 if i==0 else 1.;ys=np.linspace(0,tr*PX,10);line(np.stack([np.full(10,p[0]),p[1]-ys],-1),TAIL*1.1*np.linspace(1,0,10)[:,None],2.2*big*size);dots(p,17*big*size,TAIL*.9);dots(p,5.5*big*size,np.array([1.,.9,.7])*1.7)
    if 'n' in which:
        for x in np.linspace(.03,.57,7):
            if tau>=0:
                z=tau;
                if z<(STR-YN)/PX:
                    p=scr(x,z);ys=np.linspace(0,min(tau,.42)*PX,10);line(np.stack([np.full(10,p[0]),p[1]-ys],-1),NEAR*1.0*np.linspace(1,0,10)[:,None],2.2*size);dots(p,17*size,NEAR*.9);dots(p,5.5*size,np.array([.8,.95,1.])*1.7)
def s_top(t):
    tau=tau_of(t);x=top(t,tau,0);a1=win(t,A('b3',0)+.2,A('b3',2)-.1);text('seen from above',120,110,34,'im',tG,win(t,A('b3')-.2,A('b4')-.3))
    c_=scr(x,-1.)
    text('your camera, far away',X0-.1*PX+62,1030,28,'im',tG,ss(A('b3',2),A('b3',2)+.5,t))
    # one metre more
    k=win(t,A('b3',3)+.3,A('b4')+1.2);L=scr(x-.3,-1.);N_=scr(x-.3,0.)
    if k>0:
        seg(L,(L[0],960),TAIL*.55*k,1.8,0.);seg(N_+(0,0),(N_[0],960),TAIL*.3*k,1.5,0.);brak(L-(34,0),N_-(34,0),tT,k);text('1 meter more',L[0]-56,(L[1]+N_[1])/2+12,36,'ib',tT,k,'r');dots(L,15,TAIL*1.2*k);dots(N_,15,NEAR*1.0*k)
        text('far corner',L[0]-40,L[1]-22,28,'im',tT,k,'r');text('near corner',N_[0]-40,N_[1]+42,28,'im',tN,k,'r')
    photons(tau)
    # how far the die moved meanwhile
    k=win(t,A('b4',0)+3.6,A('b5')+1.6);p0=scr(-B8,-1.13);p1=scr(B8*tau,-1.13)
    if k>0 and tau>-.98: brak(p0,(max(p1[0],p0[0]+4),p1[1]),tW,k);text('80 cm' if tau>-.02 else f'{80*(tau+1):.0f} cm',(p0[0]+p1[0])/2,p0[1]-24,42,'ib',tW,k,'m')
    if -1<=tau: # where the far corner was
        k=win(t,A('b4')+.5,A('c1')-.5);g0,g1=scr(-.8,-1),scr(-.2,0)
        for a,b in((g0,(g1[0],g0[1])),((g1[0],g0[1]),g1),(g1,(g0[0],g1[1])),((g0[0],g1[1]),g0)):
            for j in range(12): seg(np.array(a)+(np.array(b)-a)*(j+.1)/12,np.array(a)+(np.array(b)-a)*(j+.55)/12,TAIL*.55*k,1.5,.3*k)
    strip(t,ss((STR-YN)/PX-.03,(STR-YN)/PX+.02,tau)*(1-ss(A('c1')-.5,A('c1')-.2,t)),lab=t)
    k=float(ss(A('b6')+.2,A('b6')+1.0,t)) # what those 1.4 m of light look like as a picture
    if k>0: r=(1330,560,500,360);snap(r,h=1.75,mov=die(),t=5.,alpha=k);border(r,9,k);text('what the photo shows',1580,968,30,'im',tW,k,'m')
def strip(t,a,lab=None,al=1.):
    y=STR;w0=scr(-1.5,0)[0];w1=scr(1.3,0)[0]
    fill(np.array([[w0,y-5],[w1,y-5]]),np.array([[w0,y+17],[w1,y+17]]),(.05,.06,.075),.9)
    text('the photo',w0-24,y+17,30,'im',tG,.9*al,'r')
    if a>0:
        l,m,r=scr(-.8,0)[0],scr(0,0)[0],scr(.6,0)[0];fill(np.array([[l,y-5],[m,y-5]]),np.array([[l,y+17],[m,y+17]]),TAIL*1.2*a,a);fill(np.array([[m,y-5],[r,y-5]]),np.array([[m,y+17],[r,y+17]]),NEAR*1.0*a,a)
        if lab is not None:
            k=a*ss(A('b6',1),A('b6',1)+.6,lab);brak((l,y-34),(m-3,y-34),tT,k);text('80 cm',(l+m)/2,y-54,36,'ib',tT,k,'m');text('tail',(l+m)/2,y+58,30,'im',tT,a*ss(A('b6',2),A('b6',2)+.5,lab),'m');text('near side',(m+r)/2+0,y+58,30,'im',tN,a*ss(A('b6',2),A('b6',2)+.5,lab)*0+0,'m')
def s_way(t):
    if t<A('c2')-.25:
        tau=float(kf(t,(A('c1')-.4,-1.35),(A('c1',2)-.1,-1.),(A('c1',3,1)-.2,.95),(A('c2')-.2,1.7)));top(t,tau,1);photons(tau,'t',1.15);text('light from the tail',130,250,36,'im',tT,win(t,A('c1',2),A('c2')-.3));strip(t,0);text('slides away in time',X0+(B8*tau+.85)*PX,YN-120,34,'im',tW,win(t,A('c1',2)+.2,A('c2')-.6))
    else:
        tau=float(kf(t,(A('c2')-.25,-1.5),(A('d1')-.3,1.0)));tau=-1.5+2.3*(t-A('c2')+.25)/(A('d1')-A('c2'));x=top(t,tau,2)
        two()
        for i,(e,q_) in enumerate([(e,q_) for e in np.arange(-1.2,.9,.3) for q_ in(.85,.5,.15)]):
            s=tau-e
            if 0<=s<.45:
                x0=.6+B8*e;p=scr(x0,-q_+s);a=1-ss(.06,.42,s);ys=np.linspace(0,min(s,.3)*PX,8)
                dots(p,22*(1+s),RED*1.6*a);dots(p,6,np.array([1.,.8,.7])*2*a)
                if s<.3: dots(scr(.6+B8*tau,-q_),34*(1+3*s),RED*.8*a)
        text('light from the front is run over',X0+(B8*tau+.95)*PX,YN-120,34,'im',(1.,.62,.56),win(t,A('c2',1)-.3,A('d1')-.4));strip(t,0)
# ---- two photographs
def s_pair(t):
    clear((.006,.008,.014));u=ss(A('d2')-.7,A('d2')+.3,t);j=ss(A('d3',2)-.1,A('d3',2)+1.0,t);w,h=820,620;y=170
    x1=550+(-10-550+80)*u;x1=float(x1+(550-70)*j);r=(x1,y,w,h);hh=1.75;S=h/hh
    snap(r,h=hh,mov=die(),t=5.);border(r)
    x2=float(1920+(1920-70-w-1920)*u-(550-0)*0*j);x2=x2+(550-x2)*j;r2=(x2,y,w,h);ya=D53*float(ss(A('d2',3)-.2,A('d2',3,1)+.3,t))
    if u>0: snap(r2,h=hh,rest=(1,0,DY,0,.5,ya),t=5.,alpha=float(1-.5*j));border(r2,12,1-.0*j)
    def meas(cx,k1,k2,yy=y+h+42):
        l,m,e=cx-.7*S,cx+.1*S,cx+.7*S
        for a,b,c,cc,s,k in((l,m,TAIL,tT,'80 cm',k2),(m,e,NEAR,tN,'60 cm',k1)):
            if k>0: LQ.append((a+4,b-4,yy,cc,k));text(s,(a+b)/2,yy+50,38,'ib',cc,k,'m')
    LQ=[]
    meas(x1+w/2,ss(A('d1',1)+.6,A('d1',1)+1.1,t)*(1-j),ss(A('d1',2),A('d1',2)+.5,t)*(1-j));meas(x2+w/2,ss(A('d3')+.3,A('d3')+.8,t)*(1-j),ss(A('d3',1),A('d3',1)+.5,t)*(1-j));meas(960,j,j)
    for a,b,yy,cc,k in LQ:
        for q_ in((a,yy-2,b-a,4),(a-2,yy-11,4,22),(b-2,yy-11,4,22)): plate(*q_,cc,k)
    text('flying at 0.8 of light speed',x1+w/2,y-44,36,'im',tW,(1-j)*ss(A('d1')-.1,A('d1')+.4,t),'m');text(f'an ordinary die, not moving, turned {np.degrees(ya):.0f}°',x2+w/2,y-44,36,'im',tW,u*(1-j),'m')
    text('one on top of the other: the same picture',960,y-44,40,'im',tW,j,'m')
    chip('photographed from far away, compared with the size of the die',t,A('d1')+.4,A('d4')-.6,1040,24)
def s_pyth(t):
    bg(t);two();a0=A('d4')
    # turned square from above; the camera is below
    S=360.;c0=np.array([560.,360.]);an=D53
    e1=np.array([np.cos(an),-np.sin(an)])*S # near side edge
    e2=np.array([-np.sin(an),-np.cos(an)])*S # tail edge
    cor=np.array([c0[0]-.0,c0[1]+250.]);P=[cor,cor+e1,cor+e1+e2,cor+e2]
    k=ss(a0-.2,a0+.5,t)
    fill(np.array([P[0],P[3]]),np.array([P[1],P[2]]),np.array([.16,.012,.016])*k,k)
    seg(P[0],P[1],NEAR*1.2,6,1);seg(P[0],P[3],TAIL*1.3,6,1);seg(P[1],P[2],(.4,.1,.1),2,0);seg(P[3],P[2],(.4,.1,.1),2,0)
    y=790;
    for p,cc in((P[3],TAIL),(P[0],(.6,.6,.6)),(P[1],NEAR)): seg(p,(p[0],y),np.array(cc)*.25*k,1.5,0)
    fill(np.array([[P[3][0],y],[P[0][0],y]]),np.array([[P[3][0],y+20],[P[0][0],y+20]]),TAIL*1.1*k,k);fill(np.array([[P[0][0],y],[P[1][0],y]]),np.array([[P[0][0],y+20],[P[1][0],y+20]]),NEAR*k,k)
    text('0.8',(P[3][0]+P[0][0])/2,y+66,42,'ib',tT,k,'m');text('0.6',(P[0][0]+P[1][0])/2,y+66,42,'ib',tN,k,'m');text('width in the picture (meters)',(P[3][0]+P[1][0])/2,y+118,28,'i',tG,k,'m')
    text('ordinary die from above, turned 53°',(P[3][0]+P[1][0])/2,96,30,'im',tG,k,'m')
    # triangle on the near side
    q_=ss(A('d4',2)-.2,A('d4',2)+.6,t)
    if q_>0:
        R=np.array([P[1][0],P[0][1]]);fill(np.array([P[0],P[0]]),np.array([P[1],R]),NEAR*.16*q_,.35*q_);seg(P[0],R,NEAR*.8*q_,3,0);seg(R,P[1],np.array(tW)*.8*q_,3,0);m=(P[0]+P[1])/2;text('1',m[0]-26,m[1]-10,44,'ib',tW,q_,'m');text('0.8',R[0]+20,(R[1]+P[1][1])/2+14,36,'ib',tW,q_);text('0.6',(P[0][0]+R[0])/2,R[1]+40,36,'ib',tN,q_,'m')
    x=1030;k1=ss(A('d4',1)+.2,A('d4',1)+.8,t)
    text('0.6² + 0.8²',x,330,64,'ib',tW,k1);text('= 0.36 + 0.64 = 1',x,410,64,'ib',tW,ss(A('d4',1)+1.3,A('d4',1)+1.9,t))
    k2=ss(A('d4',2),A('d4',2)+.6,t);text('Pythagoras: width² + depth² = side²',x,480,34,'im',tG,k2)
    k3=ss(A('d4',4),A('d4',4)+.6,t);text('Tail = the speed',x,610,40,'im',tT,k3);text('Near side = Einstein’s squash',x,670,40,'im',tN,k3);text('squash² = 1 − speed²',x,752,52,'ib',tW,ss(A('d4',4)+1.0,A('d4',4)+1.6,t));text('so  speed² + squash² = 1,  always',x,824,40,'ib',tT,ss(A('d4',4)+2.4,A('d4',4)+3.0,t));text('speed as a share of light speed',x,880,26,'i',tG,k3)
def dial(b,x,y,a=1.,anc='m'):
    s=f'{b*100:.1f}%' if b>.985 else f'{b*100:.0f}%';text(s+' of light speed',x,y,52,'ib',tW,a,anc);text(f'looks turned by {np.degrees(np.arcsin(b)):.0f}°',x,y+58,38,'im',tW,a,anc)
def s_faster(t):
    b=float(kf(t,(A('d5')-.1,.0),(A('d5')+1.2,.5),(A('d5')+1.6,.5),(A('d5')+2.4,.8),(A('d5')+2.8,.8),(A('d5')+3.6,.9),(A('d5')+4.0,.9),(A('d6')-.2,.99)));c=tele(3.1,1.05);shoot(c,mov=die(b=b),dusk=.55,t=t);dial(b,960,120)
    chip('each picture: a die at that steady speed',t,A('d5')+.1,A('d6')-.3,1020,26)
def s_nearc(t):
    a0=A('d6')-.25;x=-2.9+.55*(t-a0);b=.999;c=tele(4.4,1.45,x=.35*x);shoot(c,mov=die(b=b,tau=x/b),dusk=.55,t=t);two();dial(b,960,120,win(t,a0-.3,A('d6',1)+.6))
    a=win(t,A('d6',1)-.1,A('e1')-.5);P=proj(c,[[x+.72,DY,0],[x+1.6,DY,0]])
    if a>0: arrow(P[0],P[1]-P[0],np.array(tW)*a,3.5,22);text('really moving this way',P[0,0]+4,P[0,1]-34,32,'im',tW,a)
def s_ball(t):
    a0=A('e1')-.3;c=tele(3.0,1.0);b=.8;g=1+(G8-1)*float(ss(A('e1',1)-.1,A('e1',1)+.8,t));k=float(ss(A('e1',1)+1.1,A('e1',1)+2.6,t))
    shoot(c,mov=die(kind=2,g=g,k=k),dusk=.55,t=t);two();r=.5;C0=proj(c,[[0,DY,0]])[0];R=.5*c['f']/42*1.0;q_=win(t,A('e1',1)+2.8,A('e2')-.3,.8,.5);th=np.linspace(-np.pi/2,-np.pi/2+2*np.pi*max(q_,.01),160)
    if q_>0: line(C0+np.stack([np.cos(th),np.sin(th)],-1)*(R+7),np.array(tW)*q_,2.5,q_)
    chip('squash',t,A('e1',1)-.1,A('e1',1)+.95,130,52,col=tW,f='ib');chip('+ delay of light',t,A('e1',1)+1.0,A('e1',1)+2.5,130,52,col=tW,f='ib');chip('= a perfect circle',t,A('e1',1)+2.6,A('e1',2)-.1,130,52,col=tW,f='ib');chip('the orange pole faced you. It seems to have rolled aside.',t,A('e1',2),A('e2')-.4,130,38,col=tW)
    chip('0.8 of light speed, exact calculation',t,A('e1')+.2,A('e2')-.3,1020,26)
def s_hist(t):
    clear((.006,.008,.014));w,h=700,560;y=190;r1=(200,y,w,h);r2=(1020,y,w,h);x=.10*(t-A('e2')-4)
    k=ss(A('e2')+.1,A('e2')+.7,t);m=ss(A('e2',1)-.1,A('e2',1)+.5,t)
    snap(r1,h=1.75,mov=die(kind=2,k=0.),t=t,alpha=float(k));border(r1,12,k);text('what most expected to see',550,y+h+64,36,'im',tG,k,'m')
    if m>0: snap(r2,h=1.75,mov=die(kind=2),t=t,alpha=float(m));border(r2,12,m);text('what you would see',1370,y+h+64,36,'im',tW,m,'m')
    text('1905: Einstein’s relativity',550,120,38,'im',tG,k,'m');text('1959: Roger Penrose, James Terrell',1370,120,38,'im',tT,m,'m')
    text('In 1924 Anton Lampa had already worked it out for a moving rod. Few noticed.',960,1010,26,'i',tG,ss(A('e2',1)+2.5,A('e2',1)+3.2,t),'m')
def s_energy(t):
    a0=A('f1')-.3;x=-3.4+.72*(t-a0);b=float(ss(A('f1',1)+2.8,A('f1',1)+4.6,t));c=tele(4.6,1.6,x=.3*x);fl=float(np.exp(-((t-(A('f1',1)+4.2))/.9)**2))
    shoot(c,mov=die(tau=x/B8),dusk=.24+.42*fl,t=t,sun=SUN2);k=ss(A('f1',1)+.6,A('f1',1)+1.2,t);text('1 kg at 0.8 of light speed',960,150,40,'im',tW,k,'m');text('14 million tons of TNT',960,232,64,'ib',tW,ss(A('f1',1)+3.0,A('f1',1)+3.6,t),'m')
SL=None
def S():
    global SL
    if SL is None: SL=lab.slices().astype('f4')
    return SL
_st=ctx.texture((lab.SW,lab.SH),3);_st.filter=(moderngl.LINEAR,)*2
_tt={}
_gd={}
def sl(j,i):
    a=S()[j,i];return a/max(a.max(),.25)
def guide(j):
    if j not in _gd: _gd[j]=S()[j].max(0)
    return _gd[j]
def pic(a,key,gd=None):
    if key not in _tt:
        if len(_tt)>90: _tt.pop(next(iter(_tt))).release()
        t=ctx.texture((lab.SW,lab.SH),3,np.clip((lab.hot(a)**(1/2.0)+(0 if gd is None else np.clip(gd,0,1)[...,None]*np.array([.26,.30,.40])))*255,0,255).astype('u1').tobytes(),alignment=1);t.build_mipmaps();t.filter=(moderngl.LINEAR_MIPMAP_LINEAR,moderngl.LINEAR);_tt[key]=t
    return _tt[key]
def s_lab1(t): # nothing moved fast
    a0=A('f2')-.3;u=ss(a0,A('f3')+3.,t);c=cam((-1.75+.35*u,1.80-.08*u,7.0-1.5*u),(.22-.12*u,1.08,0),37);room_(c,0,99,3.6-1.6*ss(A('f3')-.2,A('f3')+1.2,t),0)
    chip('Vienna, 2025. Our model of the experiment.',t,a0+.4,A('f3')-.2,1010,30,col=tW)
    chip('60 cm × 1 m × 1 m: already squashed',t,A('f3',0)+.6,A('f3',1)-.1,1010,32,col=tN)
def room_(c,cx,L,warm,shell): lab.room(c,cx,L,warm,shell)
def pulse(t,t0,sp,L0=.3): return L0+sp*(t-t0)
def s_lab2(t): # flash runs through
    t0=A('f3',1)-.3;c=cam((-2.55,1.95,3.5),(.12,1.12,.35),42);p=(t-t0)%2.4;L=.3+3.4*p if t<A('f3',2)+1.2 else .3+3.4*p
    room_(c,0,L,.75,1.6);chip('a flash of laser light, slowed down',t,t0+.1,A('f3',2)-.2,1010,30,col=tW);chip('open for 0.3 billionths of a second',t,A('f3',2)+.3,A('f3',3)-.3,1010,32,col=tT)
def panel(tex,x,y,w,cap=None,a=1.): h=w*.75;img(tex,x,y,w,h,a);[plate(*q_,(.30,.33,.40),a) for q_ in((x-2,y-2,w+4,2),(x-2,y+h,w+4,2),(x-2,y,2,h),(x+w,y,2,h))]
def s_slices(t):
    t0=A('f3',3)-.3;t1=A('f4',0,1)+.1;i=int(np.clip((t-t0-.3)/(t1-t0-.6),0,.999)*22)+4;j=16
    c=cam((-2.55,1.95,3.5),(.12,1.12,.35),42);r=4.15+i*lab.DZ;clear();lab.room(c,0,r-.02,.75,1.4,rect=(0,130,930,820));acc=np.zeros((lab.SH,lab.SW),'f4')
    panel(pic(sl(j,i),('s',j,i),guide(j)),1000,160,860);text('from the side',465,100,32,'im',tG,1,'m');text('what the camera gets',1430,100,32,'im',tG,1,'m')
    text(f'slice at {r:.2f} m',1430,870,44,'ib',tT,1,'m');text('each about 4.5 cm deep (faint outline: the whole cube, as a guide)',1430,925,25,'i',tG,1,'m')
G0,GW,GH=(250,150),104,78
def cell(a,b): return G0[0]+b*(GW+14),G0[1]+a*(GH+14) # a: cube position (row), b: slice (column)
JS=[2,6,10,14,18,22,26,30];IS=[5,7,10,12,14,17,19,21]
# rows run in time; slices shown near (right) to far (left)? kept near -> far, left to right
def s_grid(t):
    clear((.006,.008,.014));t0=A('f4',1)-.2;u=ss(A('f5')-.3,A('f5')+.4,t)
    n=(t-t0)/(A('f4',3)-t0)*8 
    I=np.array([5,6,7,11,15,19,22,23]);J=29-I[::-1]
    f=ss(A('f5',1)-.1,A('f5',1)+.8,t);g=ss(A('f5',2)-.1,A('f5',2)+.8,t);mv=ss(A('f5',3)-.4,A('f5',3)+1.2,t)
    big=(1190,200,640)
    for a in range(8):
        for b in range(8):
            v=float(ss(a+b*.11,a+b*.11+.12,n))
            if v<=0: continue
            x,y=cell(a,b);d=(a==7-b);hi=max(f if b>=4 else 0,g if b<4 else 0) if d else 0
            panel(pic(sl(J[a],I[b]),('s',J[a],I[b]),guide(J[a])),x,y,GW,a=v*(1-.72*u*(1-hi)))
            if d and hi>0:
                for q_ in((x-4,y-4,GW+8,4),(x-4,y+GH,GW+8,4),(x-4,y,4,GH),(x+GW,y,4,GH)): plate(*q_,tT if b>=4 else tN,hi)
    k=1.;text('slices: near              far',G0[0]+4*(GW+14)-7,G0[1]-36,30,'im',tG,k,'m');text('cube',G0[0]-30,G0[1]+330,30,'im',tG,k,'r');text('moves ↓'.replace(' ↓',''),G0[0]-30,G0[1]+366,30,'im',tG,k,'r')
    two();arrow((150,560),(0,150),np.array(tG)*.8,3,18);arrow((G0[0]+4*(GW+14)+18,G0[1]-46),(64,0),np.array(tG)*.8,2.5,14)
    pos=ss(t0,A('f4',3,1),t)
    # composite, growing far slices first
    acc=np.zeros((lab.SH,lab.SW),'f4');N=lab.N;nn=29;ni=0
    F=ss(A('f5',1)+.4,A('f5',1,1)+.2,t);Gq=ss(A('f5',2)+.4,A('f5',2,1)+.2,t);lo=25-F*10.5-Gq*10.5
    for i in range(4,26):
        if i>=lo-.01 and F>0: acc=np.maximum(acc,sl(np.clip(nn-i,0,N-1),i));ni+=1
    if u>0: panel(pic(acc,('c',ni)),*big,a=u);text('one picture, 0.8 of light speed',big[0]+320,big[1]+540,34,'im',tW,u,'m');text('our calculation of the same steps',big[0]+320,big[1]+590,26,'i',tG,u,'m')
    else:
        c=cam((-1.6,1.9,4.2),(.0,1.0,0),36);c['f']*=480/1080;jj=min(int(n*4),31);lab.room(c,(jj-15.5)*.8*lab.DZ,99,3.2,0,rect=(1190,200,640,480));text(f'position {jj+1} of 32',1510,740,36,'ib',tW,1,'m');text('5 cm at a time',1510,788,30,'im',tG,1,'m')
    text('8 of the 32 positions and 8 of the slices shown',G0[0]+4*(GW+14)-7,G0[1]+8*(GH+14)+36,26,'i',tG,k,'m')
def s_movie(t):
    clear((.004,.005,.008));t0=A('f6')-.3;n=int(np.clip((t-t0)*15+8,0,62));w=1080;panel(pic(lab.stitched(S(),n),('m',n)),420,110,w);text('at 30 pictures a second, light would cross about 2 meters a second (shown at half speed)',960,985,30,'im',tW,1,'m');text('our calculation',960,1030,26,'i',tG,1,'m')
CR='Real data: Hornof et al., Communications Physics 8, 161 (2025), CC BY 4.0'
tL=(.84,.87,.92)
def credit(y,k,c=tL):
    text('Pictures: Hornof et al., Communications Physics 8, 161 (2025), doi.org/10.1038/s42005-025-02003-6',960,y,26,'im',c,k,'m')
    text('CC BY 4.0, creativecommons.org/licenses/by/4.0. Photo cropped.',960,y+38,26,'im',c,k,'m')
def s_real(t):
    clear((.004,.003,.003));t0=A('f6',1)-.3;z=1+.05*ss(t0,A('g1'),t);k=ss(t0,t0+.5,t);v=ss(A('f7',0,1)+.3,A('f7',0,1)+.9,t)*0
    h=800*z;w=h*771/583;img('cube.png',960-w/2,480-h/2,w,h,k);text('the real picture',960,948,42,'ib',tW,k,'m');text('Doubled edges: the cube was moved in steps. White lines: the shape the team calculated.',960,998,29,'im',tW,k,'m');text(CR,960,1046,25,'i',tL,k,'m')
def s_real2(t):
    clear((.004,.003,.003));t0=A('f8')-.3;k=ss(t0,t0+.5,t);h=640;w=h*527/740
    img('frame.png',150,170,w,h,k);text('their cube: 60 cm wide, 1 m tall and deep',150+w/2,170+h+54,30,'im',tW,k,'m')
    m=ss(A('f8',1)-.3,A('f8',1)+.3,t);h2=h;w2=h2*682/515;img('sphere.png',900,170,w2,h2,m);text('their ball, at 0.999 of light speed: round, but 11% too wide',900+w2/2,170+h+54,30,'im',tW,m,'m');text('because the model had to be tilted',900+w2/2,170+h+94,30,'im',tW,m,'m');credit(990,k)
def s_close(t):
    a0=A('f8',2)-.3;x=-1.7+.62*(t-a0);c=cam((0,1.15,2.3),(0,1.0,0),62);shoot(c,mov=die(tau=x/B8,y=1.05),dusk=.55,t=t);k=win(t,A('f8',2)+.2,A('f8',3)-.1);text('up close, the edges bend',960,120,44,'im',tW,k,'m');chip('0.8 of light speed, about 2 meters away',t,a0+.3,A('f8',3),1020,26)
def s_dist(t):
    a0=A('f8',3)-.3;x=-1.1+.62*(t-a0);c=tele(4.0,1.35);shoot(c,mov=die(tau=x/B8),dusk=.55,t=t,sun=SUN2);text('from far away, a perfect turn',960,120,44,'im',tW,win(t,a0+.3,A('g1')-.4),'m')
def s_recap(t):
    g=1+(G8-1)*0;k=0.;a=A('g1',2)+.2;kk=float(ss(a,a+2.0,t));sq=float(ss(A('g1',3)+.1,A('g1',3)+1.1,t));g=1+(G8-1)*sq
    c=tele(3.3,1.12);shoot(c,mov=die(g=g,k=kk,x=.25),dusk=.55,t=t);w=.5/g
    chip('light that left at different times',t,A('g1',1)+.2,A('g1',2)-.1,130,44,col=tW);chip('the far parts show up where they used to be',t,A('g1',2)+.1,A('g1',3)-.1,130,44,col=tW);chip('+ squash',t,A('g1',3)+.0,A('g1',3)+1.1,130,52,col=tW,f='ib');chip('= looks like a turn',t,A('g1',3)+1.2,A('g2')-.3,130,52,col=tW,f='ib')
E0=A('g2',2,1)+.5
def s_end(t):
    a0=A('g2')-.3;x=-3.6+.60*(t-a0);z=ss(E0,DUR,t);c=tele(5.2+1.2*z,1.8+.25*z,x=.3*x);shoot(c,mov=die(tau=x/B8),dusk=.55*(1-ss(DUR-1.6,DUR-.1,t)),t=t,sun=SUN2)
    f=1-ss(DUR-1.2,DUR-.2,t);chip('The squash is real, but you don’t see it.',t,a0+.4,A('g2',1)-.1,150,46,col=tW);chip('The turn is what you see. It never happened.',t,A('g2',1),E0+.2,150,46,col=tW)
    k=ss(E0+.5,E0+1.2,t)*f;text('Why Fast Objects Look Rotated',960,300,80,'cb',INK,k,'m');text('Lampa 1924 · Penrose 1959 · Terrell 1959 · Hornof, Helm et al. 2025',960,370,28,'im',tW,k,'m');credit(438,k,tW)
SH_=[(0,s_beauty),(A('a2')-.35,s_squash),(A('a3')-.35,s_shot),(FL+.45,s_photo),(A('a6')-.35,s_fly),(TT1+.1,s_what),(A('b3')-.35,s_top),(A('c1')-.35,s_way),(A('d1')-.3,s_pair),(A('d4')-.4,s_pyth),(A('d5')-.3,s_faster),(A('d6')-.25,s_nearc),(A('e1')-.35,s_ball),(A('e2')-.3,s_hist),(A('f1')-.3,s_energy),(A('f2')-.3,s_lab1),(A('f3',1)-.3,s_lab2),(A('f3',3)-.3,s_slices),(A('f4',1)-.25,s_grid),(A('f6')-.3,s_movie),(A('f6',1)-.3,s_real),(A('f8')-.3,s_real2),(A('f8',2)-.3,s_close),(A('f8',3)-.3,s_dist),(A('g1')-.35,s_recap),(A('g2')-.35,s_end)]
HARD={2,3,19,20}
def frame(t):
    i=max(j for j,(a,_) in enumerate(SH_) if t>=a);a=SH_[i][0];b=SH_[i+1][0] if i+1<len(SH_) else 1e9
    f=1.
    if i not in HARD and i>0: f*=float(ss(a-.02,a+.22,t))
    if i+1 not in HARD: f*=float(1-ss(b-.2,b,t))
    QT.clear();IQ.clear();clear();SH_[i][1](t);fl=flashw(t) if i in(2,3) else 0.
    finish(int(t*24),1.,f*(1 if i else float(ss(0,1,t))));
    global QT_
    if fl>.01: plate(0,0,W,H,(1,1,.98),min(fl,1))
    for l in(QT,):
        for n,v in enumerate(l): l[n]=v[:6]+(v[6],)+(v[7]*f,)+v[8:] if False else (v[0],v[1],v[2],v[3],v[4],v[5],v[6]*f,v[7],v[8])
    for n,v in enumerate(IQ): IQ[n]=v[:5]+(v[5]*f,)+v[6:]
    imgs();flush()
