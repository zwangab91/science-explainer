from gfx import *
import gfx
from vo import C,END
import math
A=lambda k:C[k][0]
Z_=lambda k:C[k][1]
WHITE=(1,1,1);AMB=(1.,.72,.36);CY=(.42,.80,1.);DIM=(.62,.70,.82);RED=(1.,.42,.38)
def fade(t,a,b,f=.5): return float(smooth(a,a+f,t)*(1-smooth(b-f,b,t)))
def ease(t,a,b): return float(smooth(a,b,t))
# ------------------------------------------------ ring
FL=Z_('h3')+1.35            # the instant the rule goes off
TT=Z_('h4')+.75             # title
def ringcam(p): return p
def s_ring(t,W,H,spp):
    if t<FL+.0:
        u=t/FL;a=math.radians(-128+34*u);d=np.interp(t,[0,7,13,FL],[40,36,42,58]);d=40-6*ease(t,0,7)+26*ease(t,7,FL-1);h=11+13*ease(t,4,FL-1)
        cam=(d*math.cos(a),d*math.sin(a),h);tg=(0,0,1.6)
        c=max(0,(t-(FL-.95))/.95);S=1-.985*c**3.2;g=90*c**4
        em=np.array([7,3.2,1.1])*c**3*1.4
        im=ring(W,H,cam,tg,31,None,.55*(1-.5*u),S,1,g,(1,.72,.42),em,spp,int(t*24))
        im=im*float(smooth(0,1.4,t));fl=float(smooth(FL-.10,FL,t));return im*(1-fl)+fl*np.array([9,8.6,8.],np.float32),None
    # after the flash
    e=t-FL;cam0=np.array([58*math.cos(math.radians(-94)),58*math.sin(math.radians(-94)),24.]);cam=cam0*(1+.12*ease(t,FL,TT))
    g=60*math.exp(-e*1.1)+5.0
    im=ring(W,H,cam,(0,0,1.),31,None,.4,.012,0,g,(1.,.80,.58),(0,0,0),max(4,spp//2),int(t*24))*float(.35+.65*math.exp(-e))
    s=W/1920;x,y=project((0,0,.2),cam,(0,0,1.),31,W,H);k=1+7*math.exp(-e*1.3)
    splat(im,np.array([x]*3),np.array([y]*3),np.array([2.2,10*k,60*k])*s,np.array([[14,12,9],[1.6,.9,.45],[.22,.10,.045]])*float(min(1.4,k))*(.92+.08*math.sin(t*9)))
    # sparks of light thrown outward
    n=500;i=np.arange(n);an=h01(i*3+1)*2*np.pi;v=6+40*h01(i*3+2)**1.6;up=h01(i*3+3)*16;q=1-np.exp(-e*1.5);P=[project((v[j]*q*np.cos(an[j]),v[j]*q*np.sin(an[j]),up[j]*q*.8+.1),cam,(0,0,1.),31,W,H) for j in range(n)]
    P=np.array(P);am=np.exp(-e*(.6+h01(i*7)))*.9;splat(im,P[:,0],P[:,1],(1.+1.3*h01(i*11))*s,np.array([[1.8,1.0,.45]])*am[:,None])
    fl=math.exp(-e*3.2)*1.02;im=im*(1-min(1,fl))+fl*np.array([9,8.6,8.],np.float32);im=im*(1-.0*e)
    im=im*float(1-smooth(TT-.7,TT,t))
    def ov(h):
        a=fade(t,A('h4')+1.4,TT-.1);h.text("Each atom: about 100 times smaller",960,150,38,'inter500',WHITE,a)
        a=fade(t,A('h4')+4.6,TT-.1);h.text("5 grams of gold: at least 1.8 tons of TNT",960,905,46,'inter600',AMB,a);h.text("Counting each atom on its own. Packed together, far more.",960,960,30,'inter500',WHITE,a)
    return im,ov
def project(p,cam,tg,fov,W,H):
    cam,tg,p=map(lambda v:np.asarray(v,float),(cam,tg,p));f=tg-cam;f/=np.linalg.norm(f);u=np.cross(f,[0,0,1]);u/=np.linalg.norm(u);v=np.cross(u,f);d=p-cam;z=max(d@f,1e-3);k=W/2/math.tan(math.radians(fov/2))
    return W/2+d@u/z*k,H/2-d@v/z*k
def s_title(t,W,H,spp):
    T1=A('a1')-.15;im=bg(W,H,t,.9);u=(t-TT)/(T1-TT);cloud(im,t,960,540,150+14*u,79,amp=.42*fade(t,TT,T1,.8),n=2600)
    im*=1-.55*np.exp(-((np.mgrid[-1:1:H*1j,-1:1:W*1j][0]/.36)**2))[...,None].astype(np.float32)*fade(t,TT,T1,.8)
    def ov(h):
        a=fade(t,TT+.35,T1,.7);h.text("The Pauli Exclusion Principle",960,556,104+2*u,'fraunces400',(1,.97,.92),a);h.text("WHY EVERYTHING DOESN'T COLLAPSE",960,634,28,'inter600',(1,.90,.72),fade(t,TT+1.0,T1,.6),track=6)
    return im,ov
# ------------------------------------------------ into the gold
_lat=None
def lattice():
    global _lat
    if _lat is None:
        a=7.7071;g=[]
        for i in range(-9,10):
            for j in range(-6,7):
                for k in range(-3,16):
                    if (i+j+k)%2==0:g.append((i*a/2,j*a/2,k*a/2))
        _lat=np.array(g,float)
    return _lat
LG=np.array([[1,.93,.78],[1,.9,.7],[1,.84,.55],[1,.70,.30],[1.,.52,.11],[1.,.56,.12]])
def lat_img(im,camz,camxy,amp,Tz=79,hide=0.,foc=1500):
    W=im.shape[1];s=W/1920;P=lattice()-np.array([camxy[0],camxy[1],camz]);z=P[:,2];m=z>1.2;P=P[m];z=z[m];c=np.all(np.abs(lattice()[m])<.1,1)
    o=np.argsort(-z);P=P[o];z=z[o];c=c[o];K=foc*s/z;X=W/2+P[:,0]*K;Y=im.shape[0]/2+P[:,1]*K
    a=amp*np.exp(-z/15.)*smooth(1.5,9,z);a=np.where(c,amp,a*(1-hide))
    sel=(X>-K*4)&(X<W+K*4)&(Y>-K*4)&(Y<im.shape[0]+K*4)&(a>.004)
    mix=np.array([1,1,1,1,.9,.10+.9*hide])[:,None]
    sprites(im,X[sel],Y[sel],K[sel],a[sel]*.12,B0,DL,AI[Tz-1]*mix,LG*(1-hide)+LC*hide,2.85+3.6*hide)
    return K
def s_dive(t,W,H,spp):
    t0=A('a1')-.15;tc=t0+2.75;t1=A('a2')-.1;f=.55
    im=None
    if t<tc+f:
        u=ease(t,t0-1.5,tc+f+.2);v=u**2.2
        cam=lerp((-22,-44,20),(-3.2,-11.9,4.35),1-(1-u)**1.5);tg=lerp((0,0,1.5),(-2.4,-9.4,3.6),min(1,u*1.3))
        im=ring(W,H,cam,tg,30,None,.35*(1-u)+.03,1.,1,0,(1,1,1),(0,0,0),spp,int(t*24))*float(smooth(t0,t0+.5,t))
    if t>tc:
        b=bg(W,H,t,.8);w=ease(t,tc,t1+.8);z=-26+(-13.0+26)*(1-(1-w)**2.2);off=(1-w)**2*np.array([7,-4]);lat_img(b,z,off,.9*ease(t,tc-.2,tc+.5),hide=ease(t,t1-1.4,t1))
        q=ease(t,tc,tc+f);im=b if im is None else im*(1-q)+b*q
    return im,None
KG=1500/13.   # px per bohr of the gold atom after the dive
# ------------------------------------------------ the theatre of seats (a schematic energy bowl)
class Bowl:
    def __init__(s,seats,cx=960,cy=430,R0=70,dR=100,dz=70,tilt=.46):
        s.n=seats;s.cx,s.cy,s.R0,s.dR,s.dz,s.tl=cx,cy,R0,dR,dz,tilt
    def rad(s,i): return s.R0+s.dR*i
    def y(s,i): return s.cy+(len(s.n)-1-i)*s.dz   # screen height of tier i (0 = lowest)
    def seat(s,i,j,rot=0.):
        n=s.n[i]
        # upper tiers use the back and the sides, so the front never hides the tiers below
        a=(j+.5)/n*2*np.pi if i==0 else math.pi*(.95+1.10*((j+.5)/n if n>1 else .72))
        r=s.rad(i)-s.dR*.36 if i else s.R0*.55
        return s.cx+r*math.cos(a),s.y(i)+r*s.tl*math.sin(a)
    def draw(s,h,a=1.,lit=None):
        for i in range(len(s.n)-1,-1,-1):
            R=s.rad(i);y=s.y(i);c=LC[min(i,5)];li=1. if lit is None else lit[i]
            if li<=.01: continue
            base=np.array([.035,.055,.10])
            if i==len(s.n)-1: h.ell(s.cx,y-s.dz*.5,R+9,(R+9)*s.tl,tuple(base*.8),.0)
            # riser above this tier
            h.ell(s.cx,y,R,R*s.tl,tuple(base*1.5+c*.085),.97*a*li)
            h.ell(s.cx,y,R,R*s.tl,tuple(c),.9*a*li,2.4)
            if i:
                q=s.rad(i-1)+s.dR*.16;h.ell(s.cx,y,q,q*s.tl,tuple(base*.35),.97*a*li);h.ell(s.cx,y,q,q*s.tl,tuple(c),.20*a*li,1.5)
    def slots(s,h,i,a,rot=0.,r=11):
        for j in range(s.n[i]):
            x,y=s.seat(i,j,rot);h.ell(x,y+r*.45,r*1.15,r*.62,(0,0,0),.6*a);h.ell(x,y+r*.45,r*1.15,r*.62,tuple(LC[min(i,5)]),.85*a,1.6)
def order(b,occ):
    """list of (tier,seat) in filling order"""
    return [(i,j) for i in range(len(b.n)) for j in range(min(b.n[i],occ[i]))]
GOLD=[2,8,18,32,18,1]
def pile(k,cx,cy,r):
    """position of the k-th bead in a heap at the bottom"""
    rng=np.random.default_rng(100+k);l=0;q=k
    for n in (30,21,14,8,4,2):
        if q<n:break
        q-=n;l+=1
    n=(30,21,14,8,4,2)[l];rr=[74,60,46,33,20,9][l]*math.sqrt((q+.5)/n);a=q*2.39996+l
    return cx+rr*math.cos(a)*1.0,cy+rr*.46*math.sin(a)-l*r*1.05
def goldbowl(): return Bowl(GOLD,960,455,86,112,62,.44)
def s_gold(t,W,H,spp):
    im=bg(W,H,t);tb=A('a3')-.35;te=A('b1')-.35
    if t<tb+.6:
        u=ease(t,A('a2')-.1,tb);k=KG*(1+.25*u);q=1-ease(t,tb-.1,tb+.6)
        cloud(im,t,960,540,k,79,amp=q*(1-.35*fade(t,A('a2')+.5,A('a2')+4.6)),n=2600);nucleus(im,960,540,5,q*ease(t,A('a2')+.3,A('a2')+1))
        s=W/1920
        # 79 markers pulled inward again and again
        a0=ease(t,A('a2')+4.6,A('a2')+5.4)*q
    b=goldbowl();drop=A('a3')+3.6;pau=A('a4')+4.35;seated=A('a5')
    def ov(h):
        a=fade(t,A('a2')+.6,A('a2')+4.7);h.line(985,528,1130,470,1.6,WHITE,.7*a);h.text("Nucleus: 79 positive charges",1142,472,32,'inter500',(1,.78,.6),a,'l');h.text("(drawn far too big: really about 1/20,000 of the atom's width)",1142,512,22,'inter400',DIM,a,'l')
        a=fade(t,A('a2')+4.7,tb+.2);h.text("79 electrons",960,985,38,'inter600',CY,a)
        for i in range(24):
            if a<.01:break
            th=i/24*2*np.pi+.1;p=((t*.45+h01(i*5+2))%1);r=430-250*p;al=math.sin(math.pi*p)*a*.75;c,s_=math.cos(th),math.sin(th);h.arrow(960+(r+46)*c,540+(r+46)*s_*.95,960+r*c,540+r*s_*.95,3,CY,al,10)
        if t<tb: return
        v=ease(t,tb,tb+.7)*(1-ease(t,te-.4,te));b.draw(h,v)
        h.bead(b.cx,b.y(0),13,(1,.5,.25),v*(1-ease(t,pau,pau+1)*.0))
        sl=ease(t,pau+1.6,pau+2.6)
        if sl>0:
            for i in range(6):b.slots(h,i,sl*v,0,8)
        o=order(b,GOLD);L=[]
        for k,(i,j) in enumerate(o):
            sx,sy=b.seat(i,j);px,py=pile(k,b.cx,b.y(0)-6,10)
            e0=drop+.9*h01(k*3+1);f=ease(t,e0,e0+1.3);f=f*f;g=ease(t,pau+.6*h01(k*7),pau+1.2+.6*h01(k*7))
            m=f*(1-g);x=sx+(px-sx)*m;y=sy+(py-sy)*m-(60*math.sin(math.pi*g) if 0<g<1 else 0);L.append((y,x,i,k,m))
        for y,x,i,k,m in sorted(L):
            wob=1.5*math.sin(t*2.2+k);h.bead(x,y+wob*(1-m),10,CY,v)
        a=fade(t,tb+.6,drop+1.5);h.arrow(1700,300,1700,640,3,DIM,a);h.text("lower",1700,694,27,'inter500',DIM,a);h.text("energy",1700,728,27,'inter500',DIM,a)
        a=fade(t,A('a4')+.2,pau-.2);h.text("Wolfgang Pauli, 1925",960,70,40,'fraunces400',(1,.95,.88),a)
        a=fade(t,pau-.1,seated-.1);h.text("No two electrons in the same state.",960,80,52,'fraunces400',(1,.95,.88),a)
        a=fade(t,seated+.1,te);h.text("One electron per seat",960,80,48,'inter600',WHITE,a)
        # a bead tries a taken seat and is turned away
        q=t-(seated+1.7)
        if 0<q<2.6 and v>.01:
            tx,ty=b.seat(3,5);x0,y0=1560,190;d=b.seat(5,0)
            if q<.9: f=ease(q,0,.9);x,y=x0+(tx+14-x0)*f,y0+(ty-24-y0)*f
            else: f=ease(q,.9,2.1);x,y=tx+14+(1700-tx)*f,ty-24+(110-ty)*f-120*math.sin(math.pi*f)
            h.bead(x,y,10,(1.,.62,.45),v*fade(q,0,2.6,.35))
    return im,ov
# ------------------------------------------------ building atoms
NM={1:'Hydrogen',2:'Helium',3:'Lithium',4:'Beryllium',5:'Boron',6:'Carbon',7:'Nitrogen',8:'Oxygen',9:'Fluorine',10:'Neon',11:'Sodium',12:'Magnesium',13:'Aluminum',14:'Silicon',15:'Phosphorus',16:'Sulfur',17:'Chlorine',18:'Argon',26:'Iron',79:'Gold'}
TB4=A('b4')+1.5
def zt(t):
    ks=[(A('b1')-.4,1),(A('b2')-.1,2),(A('b3')-.05,3)]+[(TB4+.21*i,4+i) for i in range(6)]+[(TB4+1.3,10),(Z_('b4')-.75,11)]
    z=1;T=ks[0][0]
    for a,b in ks:
        if t>=a:z=b;T=a
    return z,T
SY="H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca Sc Ti V Cr Mn Fe Co Ni Cu Zn Ga Ge As Se Br Kr Rb Sr Y Zr Nb Mo Tc Ru Rh Pd Ag Cd In Sn Sb Te I Xe Cs Ba La Ce Pr Nd Pm Sm Eu Gd Tb Dy Ho Er Tm Yb Lu Hf Ta W Re Os Ir Pt Au Hg Tl Pb Bi Po At Rn".split()
def ptpos(z):
    if z<=2:return 1,1 if z==1 else 18
    if z<=10:return 2,(z-2 if z<=4 else z+8)
    if z<=18:return 3,(z-10 if z<=12 else z)
    if z<=36:return 4,z-18
    if z<=54:return 5,z-36
    if z<=57:return 6,z-54
    if z<=71:return 6,None
    return 6,z-68
def s_build(t,W,H,spp):
    t0=A('b1')-.4;tp=A('b5')-.7;im=bg(W,H,t);z,T=zt(t);v=ease(t,t0,t0+.6)*(1-ease(t,tp-.1,tp+.5));KA=86
    if v>.01:
        w=ease(t,T,T+(.2 if 4<=z<10 else .9));zz=max(1,z-1+w) if z>1 else 1
        if z==3: zz=2+ease(t,A('b3')+3.0,A('b3')+4.4)   # the cloud grows as the third electron finds its seat
        cloud(im,t,600,500,KA,zz,amp=v*(ease(t,A('b1')+3.0,A('b1')+4.2) if z==1 else 1),n=1500);nucleus(im,600,500,4,v)
    b=Bowl([2,8,8],1400,400,122,140,128,.44)
    def ov(h):
        if v>.01:
            h.text(NM[z],600,905,50,'fraunces400',(1,.96,.9),v);h.text(f"{z} electron"+('s' if z>1 else ''),600,955,29,'inter500',CY,v)
            lit=[1,ease(t,A('b3')+2.6,A('b3')+3.8),ease(t,Z_('b4')-1.2,Z_('b4')-.5)];b.draw(h,v,lit)
            for i in range(3):
                if lit[i]>.01:b.slots(h,i,v*lit[i],0,21)
            h.bead(b.cx,b.y(0)-2,8,(1,.5,.25),v)
            occ=[min(z,2),max(0,min(z-2,8)),max(0,z-10)];o=order(b,occ);sp=ease(t,A('b2')+1.0,A('b2')+1.8)
            for k,(i,j) in sorted(enumerate(o),key=lambda q:b.seat(*q[1])[1]):
                x,y=b.seat(i,j)
                tk={0:A('b1')+2.3,1:A('b2')+.2,2:A('b3')+.8,10:Z_('b4')-.75}.get(k,TB4+.21*(k-3));f=ease(t,tk,tk+(.35 if 3<=k<10 else 1.0));
                if t<tk-.01:continue
                y0=y-330*(1-f)
                if k==2:   # hunts for a place low down first
                    q=t-tk;bx,by=b.cx+20,b.y(0)-70
                    if q<1.1: f=ease(q,0,1.1);xx,y0=x+(bx-x)*f,120+(by-120)*f
                    else: f=ease(q,2.0,3.1);xx,y0=bx+(x-bx)*f+(7*math.sin(q*14)*(1-ease(q,1.2,1.9))),by+(y-by)*f-90*math.sin(math.pi*f)
                    h.bead(xx,y0,20,CY,v*ease(q,0,.2),1,sp);continue
                h.bead(x,y0,20,CY if j%2==0 else (.62,.66,1.),v*min(1,f*3),1 if j%2==0 else -1,sp)
            a=fade(t,A('b2')+1.2,A('b3')-.1)*v;h.text("spin up",b.cx+165,b.y(0)+14,29,'inter500',CY,a,'l');h.text("spin down",b.cx-165,b.y(0)+14,29,'inter500',(.7,.74,1),a,'r')
            for i,(k0,nm) in enumerate(((Z_('b2')-1.6,"Layer 1: full"),(TB4+1.5,"Layer 2: full"))):
                a=fade(t,k0,[A('b3')+.2,Z_('b4')-.7][i])*v;h.text(nm,1400,930,36,'inter600',tuple(LC[i]*.6+.4),a)
        a=ease(t,tp,tp+.6)*(1-ease(t,A('c1')-.6,A('c1')-.1))
        if a>.01:
            cw,chh=94,98;x0,y0=114,206
            h.text("Each new row is a new layer",960,110,46,'inter600',WHITE,a*ease(t,A('b5')+1.7,A('b5')+2.4))
            hot={'burns':((1,3,11,19,37,55),A('b5')+6.1),'rusts':((26,),A('b5')+7.2),'rest':((2,10,18,36,54,86),A('b5')+8.2)}
            for q0 in range(1,87):
                r,c=ptpos(q0)
                if c is None: continue
                k=A('b5')+(r-1)*.42+c*.035-.3;q=ease(t,k,k+.35)*a;x=x0+(c-1)*cw;y=y0+(r-1)*(chh+16);col=LC[r-1]
                e=0
                for nm,(S,tt) in hot.items():
                    if q0 in S:e=max(e,ease(t,tt,tt+.4))
                h.rrect(x+4,y+4,cw-8,chh-8,10,tuple(col*.10+.01),q*.9);h.rrect(x+4,y+4,cw-8,chh-8,10,tuple(col*.8),q*(.35+.65*e),1.5+2.5*e)
                R=TOP[q0-1]*6.6;h.circ(x+cw/2,y+chh/2,R,tuple(col*(.42+.5*e)),q*(.55+.35*e));h.text(SY[q0-1],x+cw/2,y+chh/2+9,25,'inter600',WHITE,q)
            h.text("Circle size: computed distance of the outermost electrons from the nucleus",960,975,23,'inter400',DIM,a*.9*ease(t,A('b5')+2,A('b5')+3))
            for nm,x in(('burns',x0+cw/2),('rusts',x0+7.5*cw),('rest',x0+17.5*cw)):
                S,tt=hot[nm];h.text({'burns':'burns','rusts':'rusts','rest':'just sits there'}[nm],min(x,1700),y0-34+ (0 if nm!='rusts' else 2*114+26),29,'inter600',AMB,a*ease(t,tt,tt+.4))
    return im,ov
# ------------------------------------------------ rule off
def s_off(t,W,H,spp):
    im=bg(W,H,t);t0=A('c1')-.15;ts=A('c2')+3.1;te=A('d1')-.3;v1=ease(t,t0,t0+.5)*(1-ease(t,ts-.4,ts+.1));v2=ease(t,ts,ts+.6)*(1-ease(t,te-.4,te))
    seq=[(ts-.1,1),(A('c2')+4.6,6),(A('c2')+5.7,18),(A('c2')+6.8,26),(A('c2')+7.9,79)];z0=z=1;T=0
    for a,b_ in seq:
        if t>=a:z0,z,T=z,b_,a
    w=ease(t,T,T+.5);KA=86
    if v2>.01:
        for zz,q in((z0,1-w),(z,w)):
            if q>.01:
                cloud(im,t,520,500,KA,zz,amp=v2*q,n=1500);cloud(im,t,1400,500,KA,zz,True,amp=v2*q*1.3,n=700)
    b=goldbowl();o=order(b,GOLD);dr=A('c1')+1.9
    def ov(h):
        if v1>.01:
            b.draw(h,v1);s=1-ease(t,dr,dr+.7)
            for i in range(6):
                if s>.01:b.slots(h,i,s*v1,0,8)
            L=[]
            for k,(i,j) in enumerate(o):
                sx,sy=b.seat(i,j);px,py=pile(k,b.cx,b.y(0)-6,10);e0=dr+.1+.8*h01(k*3+1)+.12*i;f=ease(t,e0,e0+1.0)**2;L.append((sy+(py-sy)*f,sx+(px-sx)*f))
            for y,x in sorted(L):h.bead(x,y,10,CY,v1)
            a=fade(t,dr-.3,ts-.1);h.text("Rule: off",960,80,50,'inter600',RED,a)
        if v2>.01:
            h.text("Rule on",520,110,44,'inter600',CY,v2);h.text("Rule off",1400,110,44,'inter600',RED,v2);h.line(960,90,960,900,1.5,DIM,.35*v2)
            for zz,q in((z0,1-w),(z,w)): h.text(f"{NM[zz]}, {zz} electron"+('s' if zz>1 else ''),960,985,38,'fraunces400',(1,.96,.9),v2*q)
            a=fade(t,A('c3')+2.6,te)*v2;h.circ(1400,500,60,RED,a*.9,2);h.text("a whole gold atom",1400,610,30,'inter500',(1,.8,.75),a)
            a=fade(t,ts+.5,te)*v2;h.text("both sides at the same scale, computed from quantum theory",960,1030,22,'inter400',DIM,a)
    return im,ov
# ------------------------------------------------ the shared wave
@njit(cache=True,fastmath=True)
def field(im,cam,f,u,v,k,cx,cy,L,ux,uy,d,sg,amp,fa):
    """height z=amp*(G(x-A)G(y-B)-G(x-B)G(y-A)) centred bumps at +-(ux,uy); raymarched"""
    H,W,_=im.shape;ig=1/(2*sg*sg)
    def hh(x,y): return amp*(np.exp(-((x-ux)**2+(y-uy)**2)*ig)-np.exp(-((x+ux)**2+(y+uy)**2)*ig))
    for j in range(H):
        for i in range(W):
            a=(i+.5-cx)/k;b=-(j+.5-cy)/k
            dx=f[0]+a*u[0]+b*v[0];dy=f[1]+a*u[1]+b*v[1];dz=f[2]+a*u[2]+b*v[2]
            t0=0.;t1=1e9
            for (o,q,m) in ((cam[0],dx,L),(cam[1],dy,L)):
                q=q if abs(q)>1e-9 else 1e-9;p=(-m-o)/q;r=(m-o)/q
                if p>r:p,r=r,p
                t0=max(t0,p);t1=min(t1,r)
            if t0>=t1: continue
            q=dz if abs(dz)>1e-9 else 1e-9;p=(1.7-cam[2])/q;r=(-1.7-cam[2])/q
            if p>r:p,r=r,p
            t0=max(t0,p);t1=min(t1,r)
            if t0>=t1: continue
            n=70;s=(t1-t0)/n;t=t0;x=cam[0]+dx*t;y=cam[1]+dy*t;z=cam[2]+dz*t;g0=z-hh(x,y);hit=False
            for m in range(n):
                t+=s;x=cam[0]+dx*t;y=cam[1]+dy*t;z=cam[2]+dz*t;g=z-hh(x,y)
                if g*g0<=0:
                    lo=t-s;hi=t
                    for _ in range(9):
                        c=.5*(lo+hi);gg=cam[2]+dz*c-hh(cam[0]+dx*c,cam[1]+dy*c)
                        if gg*g0<=0:hi=c
                        else:lo=c
                    t=.5*(lo+hi);hit=True;break
                g0=g
            if not hit: continue
            x=cam[0]+dx*t;y=cam[1]+dy*t;z=hh(x,y);e=.003
            nx=-(hh(x+e,y)-hh(x-e,y))/(2*e);ny=-(hh(x,y+e)-hh(x,y-e))/(2*e);il=1/np.sqrt(nx*nx+ny*ny+1);nx*=il;ny*=il;nz=il
            l=np.sqrt(dx*dx+dy*dy+dz*dz);vx,vy,vz=-dx/l,-dy/l,-dz/l
            if nx*vx+ny*vy+nz*vz<0:nx,ny,nz=-nx,-ny,-nz
            hx,hy,hz=vx-.45,vy+.35,vz+.82;hl=1/np.sqrt(hx*hx+hy*hy+hz*hz);sp=max(0.,(nx*hx+ny*hy+nz*hz)*hl)**140*.13
            df=.25+.75*max(0.,nx*-.75+ny*.30+nz*.59);fr=(1-max(0.,nx*vx+ny*vy+nz*vz))**3
            q=min(1.,abs(z)/.55);q=q**.7
            if z>=0: c0,c1,c2=1.,.50,.12
            else: c0,c1,c2=.10,.46,1.
            b0,b1,b2=.012,.020,.042;c0=b0+(c0*.62-b0)*q;c1=b1+(c1*.62-b1)*q;c2=b2+(c2*.62-b2)*q
            G=.25;px=t*l/k*.9
            gx=abs((x/G+.5)%1-.5)*G;gy=abs((y/G+.5)%1-.5)*G;ln=max(np.exp(-(gx/(px*.9+.0022))**2),np.exp(-(gy/(px*.9+.0022))**2))*.30
            ed=min(1.,(L-max(abs(x),abs(y)))/.35)
            w=fa*ed
            im[j,i,0]=im[j,i,0]*(1-w)+w*(c0*df+sp*.8+fr*.10+ln*(c0*.8+.10));im[j,i,1]=im[j,i,1]*(1-w)+w*(c1*df+sp*.8+fr*.14+ln*(c1*.8+.13));im[j,i,2]=im[j,i,2]*(1-w)+w*(c2*df+sp*.8+fr*.22+ln*(c2*.8+.2))
def wavecam(t):
    a=math.radians(-62+5*math.sin((t-A('d2'))*.12));e=math.radians(31);d=11.8;tg=np.array([0,0,.10]);cam=tg+d*np.array([math.cos(a)*math.cos(e),math.sin(a)*math.cos(e),math.sin(e)])
    return cam,tg
def s_wave(t,W,H,spp):
    im=bg(W,H,t);t2=A('d2')-.4;te=Z_('d6')+.55;v=ease(t,t2,t2+.8)*(1-ease(t,te-.5,te));s=W/1920
    f0=A('d3')+.2;f1=f0+2.6;m0=A('d4')+.5;m1=m0+2.2;re=A('d6')-.5
    th=math.pi*ease(t,f0,f1)
    # after the flat wave: bring the pair back and let it flip once more
    back=ease(t,re,re+1.0);sep=1-ease(t,m0,m1+3.2 if False else m1)
    near=1-.70*ease(t,m0,m1);flat=1-ease(t,A('d5')+.4,A('d5')+2.6)
    D0=.95;dd=D0*(near*flat);
    if back>0: dd=D0*back;th=math.pi*(1+ease(t,re+1.4,re+4.4))
    x0,y0=-dd,dd;ux=x0*math.cos(th)-y0*math.sin(th);uy=x0*math.sin(th)+y0*math.cos(th)
    # exact product of the two single-electron waves, not rescaled as they merge
    amp=1.02*ease(t,A('d2')+2.4,A('d2')+4.2)
    if v>.01:
        cam,tg=wavecam(t);f=tg-cam;f/=np.linalg.norm(f);u=np.cross(f,[0,0,1.]);u/=np.linalg.norm(u);vv=np.cross(u,f);k=W/2/math.tan(math.radians(17.5))
        field(im,cam,f,u,vv,k,W/2,H*.53,2.45,ux,uy,dd,.50,amp,v)
    def P(p):
        x,y=project(p,cam,tg,35,1920,1080);return x,y+1080*.03
    def ov(h):
        q=fade(t,A('d1')-.1,t2+.3,.4)
        if q>.01:
            e=t-A('d1');d=330-150*ease(e,0,2.2)+60*ease(e,2.2,4.);h.bead(960-d,520,44,CY,q);h.bead(960+d,520,44,CY,q);p=fade(e,1.9,5.0)*q
            for sg in(-1,1):h.arrow(960+sg*(d+70),520,960+sg*(d+190),520,5,DIM,p,18)
            x=ease(e,3.9,4.4)*q;h.text("electric repulsion",960,680,36,'inter500',DIM,p);tw=170;h.line(960-tw,669,960-tw+2*tw*x,669,4,RED,x*p)
        if v<=.01:return
        a=v*ease(t,A('d2')+2.6,A('d2')+3.6);L=2.45
        p0=P((-L,-L-.12,0));p1=P((L,-L-.12,0));h.arrow(*p0,*p1,2.5,DIM,.8*a);r=P((-.6,-L-.55,0));h.text("where electron 1 is",r[0]-60,r[1]+16,27,'inter500',DIM,a)
        p0=P((L+.12,-L,0));p1=P((L+.12,L,0));h.arrow(*p0,*p1,2.5,DIM,.8*a);r=P((L+.45,0,0));h.text("where",r[0]+14,r[1]+10,27,'inter500',DIM,a,'l');h.text("electron 2 is",r[0]+14,r[1]+44,27,'inter500',DIM,a,'l')
        # the two electrons and their seats, on top
        g=v*ease(t,t2+.4,t2+1.2)*(1-ease(t,re-.2,re+.4));y=128;sw=ease(t,f0,f1);mg=ease(t,m0,m1);xa,xb=960-190*(1-mg)-0,960+190*(1-mg)
        h.ell(xa,y+30,64,17,AMB,.8*g,2.5);h.ell(xb,y+30,64,17,CY,.8*g,2.5);c=(.42,.80,1.)
        X1=xa+(xb-xa)*sw;X2=xb+(xa-xb)*sw;yy=60*math.sin(math.pi*sw);of=26*mg
        for X,Y,n in((X1-of,y-yy*.9,'1'),(X2+of,y+yy*.35,'2')):
            h.bead(X,Y,24,c,g);h.text(n,X,Y+10,28,'inter700',(.02,.05,.1),g)
        h.text("state A",xa,y+82,25,'inter500',AMB,g*(1-mg));h.text("state B",xb,y+82,25,'inter500',CY,g*(1-mg));h.text("same state",960,y+82,27,'inter600',WHITE,g*mg)
        q=fade(t,f1-.2,m0+.2)*v;h.text("swapped: the wave is upside down",960,1010,36,'inter600',WHITE,q)
        q=fade(t,A('d4')+3.6,A('d5')+.2)*v;h.text("must stay the same   and   must flip",960,1010,36,'inter600',WHITE,q)
        q=fade(t,A('d5')+3.4,re)*v;h.text("No wave. No such state.",960,1010,42,'inter600',AMB,q)
    return im,ov
# ------------------------------------------------ light, and the search for a cheat
def s_light(t,W,H,spp):
    im=bg(W,H,t);s=W/1920;t0=Z_('d6')+.35;t8=A('d8')-.5;v=ease(t,t0,t0+.6)*(1-ease(t,t8-.1,t8+.5));fire=Z_('d7')-1.5
    if v>.01:
        n=int(60*ease(t,A('d7')+1.2,fire+.2));g=n/60;f=ease(t,fire,fire+.25)*v
        X,Y=np.meshgrid(np.arange(W)/s,np.arange(H)/s);
        def add(I,c):
            nonlocal im;im=im+(I[...,None]*np.array(c)).astype(np.float32)
        add(np.exp(-((X-520)**2+((Y-600)*1.0)**2)/(2*(26+30*g)**2))*g*v*1.5,(1,.10,.07))
        if f>0:
            m=(X>520)*np.minimum(1,(t-fire)*9000/np.maximum(X-520,1)>1);r=np.abs(Y-600);hz=.75+.25*np.sin(X*.013+t*1.3)*np.sin(X*.031-t*.9+Y*.02)
            add(m*(np.exp(-(r/7)**2)*7+np.exp(-(r/26)**2)*.55*hz)*f,(1,.10,.06));add(m*np.exp(-(r/3.2)**2)*4*f,(1,.8,.7))
    def ov(h):
        if v>.01:
            h.ell(520,640,120,30,(1,.35,.3),.9*v,3);h.text("one seat",520,722,28,'inter500',(1,.7,.65),v)
            for k in range(60):
                a0=A('d7')+1.0+k*(fire-A('d7')-1.0)/60;q=t-a0
                if q<0:continue
                e=ease(q,0,.8);x=520+(h01(k*3+1)-.5)*900*(1-e);y=600-(520+100*h01(k*5))*(1-e)
                a=v*(1-ease(q,.7,1.0));h.bead(x,y,12,(1,.36,.28),a)
            h.text("Particles of light: sharing allowed",960,150,46,'inter600',(1,.86,.82),v*ease(t,t0+.5,t0+1.2))
        a=ease(t,t8,t8+.6)*(1-ease(t,A('e1')-.6,A('e1')-.1))
        if a>.01:
            h.text("Gran Sasso laboratory, Italy: X-rays from copper",960,140,42,'inter600',WHITE,a);x0,x1,y0=330,1590,800;h.line(x0,y0,x1,y0,2.5,DIM,a)
            E=np.linspace(7.3,8.5,500);fx=lambda e:x0+(e-7.3)/1.2*(x1-x0);sg=.19/2.355
            # detector resolution about 190 eV; K-alpha doublet 8.048 / 8.028 keV in a 2:1 ratio
            I=(2/3*np.exp(-(E-8.048)**2/2/sg**2)+1/3*np.exp(-(E-8.028)**2/2/sg**2));gr=ease(t,t8+.6,t8+2.6);rg=np.random.default_rng(4).normal(0,1,500);cn=30+4200*I
            y=y0-470*(cn*gr+np.sqrt(cn)*rg*gr*.8)/4300;pts=list(zip(fx(E),y));h.path([(x0,y0)]+pts+[(x1,y0)],1,CY,.16*a,True,True);h.path(pts,3,CY,a)
            h.text("normal X-rays",fx(8.05),y0-505,32,'inter500',CY,a*gr);h.text("8.0 keV",fx(8.05),y0+44,26,'inter500',DIM,a);h.text("7.7 keV",fx(7.74),y0+44,26,'inter500',DIM,a)
            q=a*ease(t,A('d8')+2.6,A('d8')+3.3);h.rrect(fx(7.74)-150,y0-250,300,244,14,AMB,q*.95,2.5);h.text("a rule-breaking electron",fx(7.74),y0-318,30,'inter500',AMB,q);h.text("would glow here",fx(7.74),y0-280,30,'inter500',AMB,q)
            q=a*ease(t,Z_('d8')-1.7,Z_('d8')-1.2);h.text("none found",fx(7.74),y0-120,40,'inter700',WHITE,q);h.text("Sketch of the VIP-2 experiment's signal, not its raw data",960,960,22,'inter400',DIM,a)
    return im,ov
# ------------------------------------------------ metal: standing waves in a box
def s_metal(t,W,H,spp):
    t0=A('e1')-.15;tb=A('e1')+2.4;t3=A('e3')-.35;s=W/1920;ts=A('f1')-.35
    im=None;f=.7
    def rim():
        u=(t-t0)/(tb+f-t0) if t<tb+f else ease(t,t3,ts);a=math.radians(-112+14*u)
        D=50 if t<tb+f else 66;return ring(W,H,(D*math.cos(a),D*math.sin(a),D*.46),(0,0,1.6),31,None,.4,1.,1,0,(1,1,1),(0,0,0),spp,int(t*24)),(D*math.cos(a),D*math.sin(a),D*.46)
    cam=None
    if t<tb+f or t>=t3: im,cam=rim();im=im*float(ease(t,t0,t0+.5))*float(1-ease(t,ts-.4,ts))
    q=ease(t,tb,tb+f)*(1-ease(t,t3,t3+f))
    if q>0:
        b=bg(W,H,t);im=b if im is None else im*(1-q)+b*q
    sq=.5-.5*math.cos(math.pi*np.clip((t-A('e2')-.3)/3.4,0,1));L=1-.16*sq;wd=1060*L;cx=960;yb=905;n=7;E1=9.8
    dw=[A('e1')+4.6,A('e1')+5.9]+[A('e1')+7.0+.3*i for i in range(5)]
    def ov(h):
        if q>.01:
            a=q
            for sd in(-1,1):
                x=cx+sd*wd/2;h.rrect(x if sd>0 else x-46,170,46,yb-150,6,(.62,.40,.12),.95*a);h.rrect(x+4 if sd>0 else x-46+36,170,6,yb-150,3,(1,.82,.45),.8*a)
            for i in range(n):
                e=(i+1)**2*E1/L**2;y=yb-20-e;g=ease(t,dw[i]-.35,dw[i]+.25)*a
                if g<.01:continue
                xs=np.linspace(-.5,.5,240);A_=min(20,7+2.2*i);ys=y-A_*np.sin((i+1)*np.pi*(xs+.5));c=LC[[0,5,3,1,1,2,2][i]]
                h.line(cx-wd/2,y,cx+wd/2,y,1.2,DIM,.35*g);h.path(list(zip(cx+xs*wd,ys)),3.2,tuple(c*.75+.2),g)
                for j,sg in((0,1),(1,-1)):
                    k0=dw[i]+.18*j;f_=ease(t,k0,k0+.45);h.bead(cx+(-1)**(j+1)*30,y-13*0-150*(1-f_),14,CY if sg>0 else (.62,.66,1.),a*min(1,f_*3),sg)
            h.arrow(cx-wd/2-215,yb-20,cx-wd/2-215,230,3,DIM,a*.9);h.text("energy",cx-wd/2-235,560,28,'inter500',DIM,a,'r')
            h.text("Shared electron waves in a piece of metal",960,110,42,'inter600',WHITE,a*fade(t,tb+.4,A('e2')+.1))
            p=a*fade(t,A('e2')-.1,A('e2')+5.0)
            for sd in(-1,1):h.arrow(cx+sd*(wd/2+185),420,cx+sd*(wd/2+75),420,8,RED,p,24)
            h.text("squeeze",960,110,44,'inter600',RED,p);p=a*ease(t,A('e2')+5.2,A('e2')+6.);h.text("full below: no way down",960,110,44,'inter600',WHITE,p)
        a=ease(t,A('e3')+.5,A('e3')+1.1)*(1-ease(t,ts-.5,ts-.05))
        if a>.01 and cam is not None:
            c=project((0,0,2.4),cam,(0,0,1.6),31,1920,1080);a2=ease(t,A('e3')+4.6,A('e3')+5.3)*(1-ease(t,ts-.5,ts-.05));pu=6*math.sin(t*3)
            # arrows through the band itself: outward push, inward pull
            az=math.degrees(math.atan2(cam[1],cam[0]))
            for an in(az-90,az+90,az-45,az+45):
                r=math.radians(an);
                def pp(R):return project((R*math.cos(r+0),R*math.sin(r),2.4),cam,(0,0,1.6),31,1920,1080)
                h.arrow(*pp(11.6),*pp(15.4+pu*.05),7,CY,a,20)
                o1,o2=pp(19.6-pu*.05),pp(16.4) if False else pp(16.6);h.arrow(*o1,*o2,7,AMB,a2,20)
            h.text("Seats push out: about 200,000 atmospheres",960,118,42,'inter600',CY,a);h.text("Electric pull: just as strong",960,1000,42,'inter600',AMB,a2)
    return im,ov
# ------------------------------------------------ stars
@njit(cache=True)
def _h(i,j,k):
    n=(i*374761393+j*668265263+k*2147483647)&0xffffffff;n=((n^(n>>13))*1274126177)&0xffffffff;return ((n^(n>>16))&0xffffff)/16777215.
@njit(cache=True)
def n3(x,y,z):
    i,j,k=int(np.floor(x)),int(np.floor(y)),int(np.floor(z));a,b,c=x-i,y-j,z-k;a=a*a*(3-2*a);b=b*b*(3-2*b);c=c*c*(3-2*c);s=0.
    for p in range(2):
        for q in range(2):
            for r in range(2): s+=_h(i+p,j+q,k+r)*(a if p else 1-a)*(b if q else 1-b)*(c if r else 1-c)
    return s
@njit(cache=True)
def star(im,cx,cy,R,t,col,fa,gs,ct):
    H,W,_=im.shape
    for y in range(H):
        for x in range(W):
            a=(x+.5-cx)/R;b=(y+.5-cy)/R;r2=a*a+b*b
            if r2<1:
                im[y,x,0]+=col[0]*.27*fa;im[y,x,1]+=col[1]*.19*fa;im[y,x,2]+=col[2]*.135*fa
                z=np.sqrt(1-r2);ca,sa=np.cos(t*.05),np.sin(t*.05);X=a*ca+z*sa;Z=-a*sa+z*ca
                g=0.;am=.5;f=gs
                for o in range(4): g+=am*n3(X*f+o*9+20,b*f+20+t*.10*(o+1)*.5,Z*f+20);am*=.55;f*=2.1
                m=.42+.58*z;v=m*(1+ct*(g-.5)*2.)*fa*min(1.,(1-r2)*R*.5)
                im[y,x,0]=im[y,x,0]*(1-fa*min(1.,(1-r2)*R*.5))+col[0]*v;im[y,x,1]=im[y,x,1]*(1-fa*min(1.,(1-r2)*R*.5))+col[1]*v*(.55+.45*m);im[y,x,2]=im[y,x,2]*(1-fa*min(1.,(1-r2)*R*.5))+col[2]*v*(.3+.7*m)
            else:
                r=np.sqrt(r2);v=(np.exp(-(r-1)*7)*.22+np.exp(-(r-1)*1.8)*.05)*fa;im[y,x,0]+=col[0]*v;im[y,x,1]+=col[1]*v*.7;im[y,x,2]+=col[2]*v*.5
@njit(cache=True)
def nebula(im,cx,cy,R,t,a):
    H,W,_=im.shape
    for y in range(0,H):
        for x in range(0,W):
            u=(x+.5-cx)/R;v=(y+.5-cy)/R;r=np.sqrt(u*u+v*v)
            if r>2.4:continue
            n=n3(u*2.6+7,v*2.6+3,t*.1+2)*.6+n3(u*7+1,v*7+8,t*.15)*.28+n3(u*17+1,v*17+8,1.)*.12;r=np.sqrt((u*.92+v*.25)**2*1.0+(v*1.12-u*.2)**2);q=r*(1+.75*(n-.5))
            s=np.exp(-((q-1)/.20)**2)*(.3+1.2*n);w=np.exp(-((q-.62)/.30)**2)*(.2+n)*.8
            im[y,x,0]+=a*(s*.60+w*.05);im[y,x,1]+=a*(s*.14+w*.32);im[y,x,2]+=a*(s*.10+w*.36)
_E=None
@njit(cache=True)
def globe(im,cx,cy,R,tex,lon,fa,L):
    H,W,_=im.shape;h,w,_=tex.shape
    for y in range(max(0,int(cy-R*1.06)),min(H,int(cy+R*1.06)+1)):
        for x in range(max(0,int(cx-R*1.06)),min(W,int(cx+R*1.06)+1)):
            a=(x+.5-cx)/R;b=-(y+.5-cy)/R;r2=a*a+b*b
            if r2>=1:
                r=np.sqrt(r2);d=max(0.,a/r*L[0]+b/r*L[1]+.25);g=np.exp(-(r-1)*70)*.5*d*fa;im[y,x,0]+=.15*g;im[y,x,1]+=.4*g;im[y,x,2]+=g;continue
            z=np.sqrt(1-r2);ct,st=.92,.39;Y=b*ct+z*-st*-1*.0+z*st*0+0*a if False else b*ct+z*st;Z=z*ct-b*st
            la=np.arcsin(min(1.,max(-1.,Y)));lo=np.arctan2(a,Z)+lon;u=((lo/(2*np.pi)+.5)%1)*(w-1);v=(.5-la/np.pi)*(h-1);i,j=int(u),int(v);p,q=u-i,v-j;i2=(i+1)%w;j2=min(j+1,h-1)
            d=a*L[0]+b*L[1]+z*L[2];d=max(0.,d+.05);e=fa*min(1.,(1-r2)*R*.5);f=(1-z)**2.5
            for c in range(3):
                T=(tex[j,i,c]*(1-p)+tex[j,i2,c]*p)*(1-q)+(tex[j2,i,c]*(1-p)+tex[j2,i2,c]*p)*q
                im[y,x,c]=im[y,x,c]*(1-e)+e*(T*d*1.5+f*d*(.15,.4,.9)[c]*.8)
def stars(im,t,a=1.):
    H,W,_=im.shape;s=W/1920;i=np.arange(650);b=h01(i*5+3)**9;splat(im,h01(i*5+1)*W,h01(i*5+2)*H,(.65+.7*b)*s,(np.array([[.8,.88,1.]])*(.06+1.6*b)[:,None]*a))
def s_star(t,W,H,spp):
    global _E
    t0=A('f1')-.35;te=A('g1')-.3;im=np.zeros((H,W,3),np.float32);s=W/1920;stars(im,t);u=ease(t,A('f1')+1.6,A('f1')+4.0);n0=A('f1')+3.7;tw=A('f1')+5.7
    fa=ease(t,t0,t0+.6)*(1-ease(t,n0,n0+1.3))
    if fa>.01:
        R=(215+195*u);c=lerp((3.6,2.5,1.25),(2.7,.95,.28),u);star(im,960*s,540*s,R*s,t,c,fa,lerp(16,5,u).item(),float(lerp(.42,.75,u)))
    na=ease(t,n0,n0+1.)*(1-ease(t,tw,tw+1.0))
    if na>.01:
        nebula(im,960*s,540*s,(300+170*ease(t,n0,tw+1))*s,t,na);splat(im,np.array([960*s]*2),np.array([540*s]*2),np.array([4,18])*s,np.array([[7,8,10],[.5,.65,1.]])*na)
    w=ease(t,tw+.3,tw+1.4)*(1-ease(t,te-.45,te))
    if w>.01:
        if _E is None:
            e=cv2.imread('textures/earth-blue-marble.jpg')[...,::-1];_E=(cv2.resize(e,(2048,1024),interpolation=cv2.INTER_AREA)/255.).astype(np.float64)**2.2
        z=1+.10*ease(t,tw,te);RE=205*z;star(im,(960-330)*s,520*s,RE*1.29*s,t*.3,np.array((.95,1.2,1.7)),w,3.,.10)
        globe(im,(960+390)*s,520*s,RE*s,_E,-1.6+(t-tw)*.03,w,np.array([-.80,.12,.58]))
    def ov(h):
        a=fade(t,t0+.5,A('f1')+3.7);h.text("The Sun",960,1010,36,'inter600',(1,.88,.7),a*(1-smooth(.02,.10,u)));h.text("The Sun, swelling as its fuel runs out",960,1010,36,'inter600',(1,.8,.65),a*smooth(.10,.22,u))
        a=w*ease(t,tw+1.0,tw+1.7);h.text("The Sun's core, billions of years from now",630,905,34,'inter600',(.85,.92,1),a);h.text("about half the Sun's mass",630,948,27,'inter400',DIM,a);h.text("Earth, to scale",1350,905,34,'inter600',(.85,.92,1),a)
        a=w*ease(t,A('f2')+.3,A('f2')+1.0);h.text("Held up by one rule",960,120,48,'inter600',WHITE,a)
    return im,ov
# ------------------------------------------------ ending
def s_end(t,W,H,spp):
    t0=A('g1')-.3;t2=A('g2')-.45;t3=A('g3')-.55;s=W/1920;im=None
    if t<t2+.6:
        im=bg(W,H,t);u=ease(t,t0,t2);sh=1-ease(t,Z_('g1')-2.0,Z_('g1')-.3);P=lattice();z0=-24+3*u;Q=P-np.array([1.5*u,.8,z0]);m=Q[:,2]>4;Q=Q[m];o=np.argsort(-Q[:,2]);Q=Q[o];K=1500*s/Q[:,2]
        bl=im.copy();lat_img(im,z0,(1.5*u,.8),.95)
        if sh>.01: balls(bl,W/2+Q[:,0]*K,H/2+Q[:,1]*K,K*2.72,1.,np.exp(-Q[:,2]/22));im=im*(1-sh)+bl*sh
        im=im*float(ease(t,t0,t0+.5))
        q=ease(t,t2,t2+.6);im=im*(1-q)
    if t>t2:
        if im is None or t>t2+.6:im=bg(W,H,t)
        # fly out from the nucleus of gold, layer by layer (logarithmic zoom)
        q=ease(t,t2,t2+.6)*(1-ease(t,t3,t3+.7));w=np.clip((t-t2)/(Z_('g2')-t2+.1),0,1);w=1-(1-w)**1.25;k=math.exp(np.interp(w,[0,1],[math.log(5200),math.log(100)]))
        if q>.01: cloud(im,t,960,540,k,79,amp=q*(.42+.5*w),n=3200,dusta=.9);nucleus(im,960,540,4,q)
    if t>t3:
        u=np.clip((t-t3)/(END-t3),0,1);a=math.radians(-120+22*u);d=40+26*ease(t,t3,END);q=ease(t,t3,t3+.7)
        r=ring(W,H,(d*math.cos(a),d*math.sin(a),13+14*u),(0,0,1.4+3.2*u),31,None,.45,1.,1,0,(1,1,1),(0,0,0),spp,int(t*24));im=im*(1-q)+r*q
        im=im*float(1-ease(t,END-1.9,END-.35))
    def ov(h):
        a=fade(t,t2+.5,t3+.4);h.text("No two electrons share a seat",960,1000,40,'inter600',WHITE,a)
        a=fade(t,Z_('g3')+.5,END-.5,.6);h.text("The Pauli Exclusion Principle",960,150,60,'fraunces400',(1,.96,.9),a)
    return im,ov
@njit(cache=True)
def balls(im,X,Y,R,a,fog):
    H,W,_=im.shape
    for i in range(len(X)):
        for y in range(max(0,int(Y[i]-R[i])),min(H,int(Y[i]+R[i])+1)):
            for x in range(max(0,int(X[i]-R[i])),min(W,int(X[i]+R[i])+1)):
                p=(x+.5-X[i])/R[i];q=-(y+.5-Y[i])/R[i];r=p*p+q*q
                if r>=1:continue
                z=np.sqrt(1-r);d=max(0.,-.5*p+.62*q+.6*z);sp=max(0.,-.29*p+.36*q+.89*z)**70;e=min(1.,(1-r)*R[i]*.5)*a;f=fog[i]*2.1;v=.06+.75*d
                im[y,x,0]=im[y,x,0]*(1-e)+e*f*(v*.80+sp*.8);im[y,x,1]=im[y,x,1]*(1-e)+e*f*(v*.40+sp*.6);im[y,x,2]=im[y,x,2]*(1-e)+e*f*(v*.07+sp*.35)
CUT=[(TT,s_ring),(A('a1')-.15,s_title),(A('a2')-.1,s_dive),(A('b1')-.4+.05,s_gold),(A('c1')-.15,s_build),(A('d1')-.3,s_off),(Z_('d6')+.45,s_wave),(A('e1')-.15,s_light),(A('f1')-.35,s_metal),(A('g1')-.3,s_star),(1e9,s_end)]
LATER=set(range(10,18))|set(range(135,139))   # two-second pieces drawn with the later splat, see gfx.py
def frame(t,W=1920,H=1080,spp=5):
    gfx.EARLY=int(t*24+.5)//48 not in LATER
    for b,f in CUT:
        if t<b: im,ov=f(t,W,H,spp);break
    im=im.astype(np.float32)
    if ov: h=HUD(W,H);ov(h);im=h.over(im)
    return finish(im.astype(np.float32),int(t*24)+3)
