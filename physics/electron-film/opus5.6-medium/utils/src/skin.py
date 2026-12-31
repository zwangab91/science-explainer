from core import *
@njit(fastmath=True,cache=True,inline='always')
def hsh(i,j,k):
    n=(i*374761393+j*668265263+k*974711)&0x7fffffff
    n=((n^(n>>13))*1274126177)&0x7fffffff
    return ((n^(n>>16))&0xffffff)/16777216.
@njit(fastmath=True,cache=True,inline='always')
def vn(x,y,k):
    i=math.floor(x);j=math.floor(y);f=x-i;g=y-j;i=int(i);j=int(j)
    f=f*f*f*(f*(f*6-15)+10);g=g*g*g*(g*(g*6-15)+10)
    a=hsh(i,j,k);b=hsh(i+1,j,k);c=hsh(i,j+1,k);d=hsh(i+1,j+1,k)
    return a+(b-a)*f+(c-a)*g+(a-b-c+d)*f*g
@njit(fastmath=True,cache=True)
def fbm(x,y,k,o):
    s=0.;a=.5
    for q in range(o): s+=a*vn(x,y,k+q);x*=2.03;y*=2.03;a*=.5
    return s
@njit(fastmath=True,cache=True)
def voro(x,y,k):
    i=int(math.floor(x));j=int(math.floor(y));d1=9.;d2=9.;idd=0.
    for a in range(-1,2):
        for b in range(-1,2):
            px=i+a+.1+.8*hsh(i+a,j+b,k);py=j+b+.1+.8*hsh(i+a,j+b,k+7)
            d=(px-x)**2+(py-y)**2
            if d<d1: d2=d1;d1=d;idd=hsh(i+a,j+b,k+13)
            elif d<d2: d2=d
    return math.sqrt(d1),math.sqrt(d2),idd
@njit(fastmath=True,cache=True,inline='always')
def sst(a,b,x):
    u=(x-a)/(b-a);u=min(1.,max(0.,u));return u*u*(3-2*u)
CX,CY0=.00021,-.00094   # zoom target (metres)
@njit(fastmath=True,cache=True)
def ridge(X,Y):
    x=X*1e3;y=Y*1e3   # mm
    wx=x+.9*(vn(x*.28,y*.28,1)-.5)*2;wy=y+.9*(vn(x*.28,y*.28,2)-.5)*2
    r=math.sqrt(wx*wx*1.25+(wy+1.2)**2*(.62 if wy>-1.2 else .95))
    ph=2*math.pi*r/.50
    ph+=math.atan2(wy+1.2,wx)
    ph+=math.atan2(wy-3.1,wx-2.2)-math.atan2(wy-3.9,wx+2.9)+math.atan2(wy+4.4,wx-3.3)-math.atan2(wy+5.2,wx+1.7)+math.atan2(wy-1.0,wx+4.1)
    c=.5+.5*math.cos(ph)
    return c
@njit(fastmath=True,cache=True)
def feats(X,Y,px,out):
    """returns height contributions in units of pixel*slope; X,Y relative to target in m"""
    gx=X+0.00021;gy=Y-0.00094
    h=0.;w_ridge=1-sst(1e-3,2e-2,0.);
    vis=lambda s: 0.
    # ridges 500um
    c=0.5
    if px>2e-8:
        c=ridge(gx,gy); wr=sst(3e-8,4e-7,px)
        h+=wr*1.5e-4*(c**.7)
        # pores
        if px<4e-5:
            d1,d2,q=voro(gx/6e-4,gy/6e-4,31)
            h-=wr*8e-5*math.exp(-(d1/.075)**2)*sst(.45,.8,c)*sst(4e-5,1.2e-5,px)
    out[0]=c
    cell=0.;edge=0.
    if 3e-10<px<8e-6:
        w=sst(8e-6,2e-6,px)*sst(3e-10,4e-9,px)
        wx=gx/4.2e-5+.25*(vn(gx/5e-5,gy/5e-5,51)-.5);wy=gy/4.2e-5+.25*(vn(gx/5e-5,gy/5e-5,52)-.5)
        d1,d2,q=voro(wx,wy,5)
        edge=d2-d1;cell=q
        h+=w*(6e-6*sst(0.,.12,edge)+9e-6*(q-.5)*sst(0.,.05,edge))
        h+=w*3.5e-6*fbm(gx/1.1e-5,gy/1.1e-5,60,5)
    out[1]=cell;out[2]=edge
    # fibre hierarchy, warped
    fib=0.
    for n in range(4):
        L=(2.2e-6,2.6e-7,4.5e-8,9e-9)[n]
        if px*2.2<L and L<px*1920*3.5:
            w=sst(L/2.2,L/7,px)*sst(L/(1920*3.5),L/(1920*1.2),px)
            a=.5+n*.75
            ca=math.cos(a);sa=math.sin(a)
            u=(X*ca+Y*sa)/L;v=(-X*sa+Y*ca)/L
            u+=1.5*(vn(v*.22,u*.12,70+n)-.5)*2
            f=u-math.floor(u);id0=hsh(int(math.floor(u)),3,80+n)
            hh=math.sqrt(max(0.,1-(2*f-1)**2))
            tw=.5+.5*math.sin(2*math.pi*(v*.42+u*.8+id0*3))
            h+=w*L*.42*(hh*.9+.22*tw*hh+.35*(id0-.5))
            fib+=w*(hh*.65+.35*tw*hh)
    out[3]=fib
    return h
@njit(fastmath=True,cache=True)
def atoms(X,Y,px,t):
    L=2.6e-10
    x=X/L;y=Y/L
    j=math.floor(y/.86);s=0.;v=0.;col=0.
    for b in range(-3,4):
        for a in range(-3,4):
            jj=j+b; ii=math.floor(x-.5*(jj%2))+a
            q=hsh(int(ii),int(jj),91);
            if ii==0 and jj==0: q=.1
            jx=.09*math.sin(t*2.1+q*40);jy=.09*math.cos(t*2.6+q*70)
            if ii==0 and jj==0: jx=0;jy=0
            cx=ii+.5*(jj%2)+jx;cy=jj*.86+jy
            d=math.sqrt((x-cx)**2+(y-cy)**2)
            sz=.20+.10*q
            g=math.exp(-d/sz*1.1)
            s+=g;col+=g*q;v+=math.exp(-(d/.035)**2)
    return s,col/(s+1e-6),v
@njit(fastmath=True,cache=True)
def skin(w,h,width,rot,t,press,lift,printglow,x0,y0):
    out=np.zeros((h,w,3),np.float32);px=width/w
    f=np.zeros(4);ff=np.zeros(4)
    ca=math.cos(rot);sa=math.sin(rot)
    fc=sst(1.2e-6,2.5e-7,width)       # 0 real colour -> 1 false colour
    at=sst(3.2e-8,7e-9,width)
    fade=1-sst(6e-10,2.4e-10,width)
    for j in range(h):
        for i in range(w):
            u=(i+.5-w/2)*px;v=(j+.5-h/2)*px
            X=u*ca-v*sa+x0;Y=u*sa+v*ca+y0
            r=g=b=0.
            if at<1:
                e=px*1.0
                h0=feats(X,Y,px,f);hx=feats(X+e,Y,px,ff);hy=feats(X,Y+e,px,ff)
                nx=-(hx-h0)/e*1.;ny=-(hy-h0)/e*1.
                n=1/math.sqrt(nx*nx+ny*ny+1);nx*=n;ny*=n;nz=n
                # rotate normal to screen
                sx=nx*ca+ny*sa;sy=-nx*sa+ny*ca
                key=max(0.,-.62*sx-.50*sy+.60*nz);rim=max(0.,.85*sx+.2*sy+.12*nz)
                hv=max(0.,-.33*sx-.27*sy+.905*nz)**38
                if fc<1:
                    gx=X+.00021;gy=Y-.00094;c=f[0]
                    # finger pad outline & contact with glass
                    ex=gx*1e3/8.3;ey=(gy*1e3+.6)/11.2
                    rr=math.sqrt(ex*ex+ey*ey)
                    pad=max(0.,rr)**2
                    gap=max(-.20,pad*2.2-press*1.15)+lift*2.2+(1-c)*.55     # mm-ish distance to glass
                    con=sst(.05,-.06,gap)*sst(3e-6,3e-5,px)
                    dk=math.exp(-max(0.,gap)*1.05)*sst(1.28,.86,rr)
                    ao=.35+.65*sst(0.,.75,c)
                    if px<3e-6: ao=lerpf(ao,1.,sst(3e-6,3e-7,px)*.6)
                    if px<8e-6: ao*=lerpf(1.,.30+.70*sst(0.,.11,f[2]),sst(8e-6,2e-6,px)*sst(3e-10,4e-9,px)); 
                    tint=.9+.2*f[1]
                    R=(.92*key+.42*rim+.07)*tint;G=(.43*key+.13*rim+.022)*tint;B=(.27*key+.12*rim+.02)*tint
                    R*=ao;G*=ao*(.82+.18*ao);B*=ao*(.75+.25*ao)
                    sp=hv*.35*(1-con)
                    R+=sp;G+=sp*.85;B+=sp*.75
                    # flattened contact: paler, even
                    R=R*(1-con)+con*(.98+.06*nz);G=G*(1-con)+con*.60;B=B*(1-con)+con*.46
                    pr=sst(.42,.8,c)*sst(1.02,.72,rr)*printglow
                    r=R*dk*.92+pr*.10;g=G*dk*.92+pr*.55;b=B*dk*.92+pr*.9
                if fc>0:
                    q=min(1.6,f[3])
                    edge=1-nz
                    R=.015+.05*key*q+.22*edge*q+hv*.25*q;G=.03+.22*key*q+.20*edge*q+hv*.5*q;B=.06+.42*key*q+.55*edge*q+hv*.7*q
                    r+=(R-r)*fc;g+=(G-g)*fc;b+=(B-b)*fc
            if at>0:
                s,cc,v0=atoms(X,Y,px,t)
                e=s**1.25
                R=e*(.10+.50*cc)+v0*1.3;G=e*(.42-.12*cc)+v0*.62;B=e*.95+v0*.18
                r=r*(1-at)+R*at*fade;g=g*(1-at)+G*at*fade;b=b*(1-at)+B*at*fade
            out[j,i,0]=r;out[j,i,1]=g;out[j,i,2]=b
    return out
@njit(inline='always')
def lerpf(a,b,u): return a+(b-a)*u
UNITS=[(1e-2,'1 centimeter'),(1e-3,'1 millimeter'),(1e-4,'100 micrometers'),(1e-5,'10 micrometers'),(1e-6,'1 micrometer'),(1e-7,'100 nanometers'),(1e-8,'10 nanometers'),(1e-9,'1 nanometer'),(1e-10,'0.1 nanometer')]
def scalebar(img,width,a):
    if a<=0: return
    for L,n in UNITS:
        p=L/width*W
        if 60<=p<600:
            k=a*ss(60,110,p)*(1-ss(480,600,p)); x0=110;y=H-96
            for (xa,xb,ya,yb) in((x0,x0+p,y,y+3),(x0,x0+3,y-9,y+12),(x0+p-3,x0+p,y-9,y+12)):
                r=img[int(ya):int(yb),int(xa):int(xb)]; r*=1-k; r+=k*.95
            text(img,n,x0,y-34,'sans',29,(1,1,1),k,'lm')
def skinframe(width,rot,t,press=1.,lift=0.,pg=0.,x0=0.,y0=0.,hi=True):
    r=(1440,810) if hi else (960,540)
    return up(skin(r[0],r[1],width,rot,t,press,lift,pg,x0,y0))
