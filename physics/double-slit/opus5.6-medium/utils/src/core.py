import numpy as np,numba as nb,cv2,math
from PIL import Image,ImageDraw,ImageFont
nb.set_num_threads(1);cv2.setNumThreads(1)
F=np.float32
AMB=np.array([1.,.52,.16],F);AZU=np.array([.22,.55,1.],F);PALE=np.array([.80,.86,1.],F);PHOS=np.array([.55,1.,.72],F)
SX,SY0,SY1,SZ=15.,.6,11.6,34.   # screen half width, bottom, top, z
TW,TH=1500,550
DX,HW,SH,WH,WX=2.195,.5,5.0,6.2,16.  # slit centre, half width, slit height, wall height, wall half width
# ---------- ray tracer ----------
@nb.njit(fastmath=True,cache=True)
def boxhit(ox,oy,oz,ix,iy,iz,b,tm):
    a=(b[0]-ox)*ix;c=(b[1]-ox)*ix;t0=min(a,c);t1=max(a,c);ax=0
    a=(b[2]-oy)*iy;c=(b[3]-oy)*iy;l=min(a,c)
    if l>t0: t0=l;ax=1
    t1=min(t1,max(a,c))
    a=(b[4]-oz)*iz;c=(b[5]-oz)*iz;l=min(a,c)
    if l>t0: t0=l;ax=2
    t1=min(t1,max(a,c))
    if t1<t0 or t0<1e-3 or t0>tm: return 1e9,0
    return t0,ax
@nb.njit(fastmath=True,cache=True)
def bil(T,u,v,k):
    H,W=T.shape[0],T.shape[1]
    if u<0 or v<0 or u>=W-1.001 or v>=H-1.001: return 0.
    i=int(v);j=int(u);a=v-i;b=u-j
    return (T[i,j,k]*(1-b)+T[i,j+1,k]*b)*(1-a)+(T[i+1,j,k]*(1-b)+T[i+1,j+1,k]*b)*a
@nb.njit(fastmath=True,cache=True)
def bil3(T,u,v,g,o):
    H,W=T.shape[0],T.shape[1]
    if u<0 or v<0 or u>=W-1.001 or v>=H-1.001: return
    i=int(v);j=int(u);a=v-i;b=u-j;w00=(1-a)*(1-b)*g;w01=(1-a)*b*g;w10=a*(1-b)*g;w11=a*b*g
    for k in range(3): o[k]+=T[i,j,k]*w00+T[i,j+1,k]*w01+T[i+1,j,k]*w10+T[i+1,j+1,k]*w11
@nb.njit(fastmath=True,cache=True)
def wh(Wt,x,z):
    H,W=Wt.shape;u=(x+24)*16-.5;v=(z+14)*16
    if u<0 or v<0 or u>=W-1.001 or v>=H-1.001: return 0.
    i=int(v);j=int(u);a=v-i;b=u-j
    return (Wt[i,j]*(1-b)+Wt[i,j+1]*b)*(1-a)+(Wt[i+1,j]*(1-b)+Wt[i+1,j+1]*b)*a
@nb.njit(fastmath=True,cache=True)
def hit(ox,oy,oz,dx,dy,dz,B,nbx,wat,Wt):
    ix=1/dx if abs(dx)>1e-7 else 1e7;iy=1/dy if abs(dy)>1e-7 else 1e7;iz=1/dz if abs(dz)>1e-7 else 1e7
    t=1e9;m=-1;ax=0
    if dy<0:
        if wat>0:
            ta=(wat+.15-oy)*iy;tb=(wat-.15-oy)*iy
            if ta<0: ta=0.
            n=min(48,max(6,int(-.3*iy/.09)));st=(tb-ta)/n;pt=ta;pf=oy+dy*ta-wat-wh(Wt,ox+dx*ta,oz+dz*ta)
            if tb<400:
                for q in range(1,n+1):
                    tt=ta+q*st;f=oy+dy*tt-wat-wh(Wt,ox+dx*tt,oz+dz*tt)
                    if f<0:
                        for _ in range(9):
                            c=.5*(pt+tt);g=oy+dy*c-wat-wh(Wt,ox+dx*c,oz+dz*c)
                            if g<0: tt=c;f=g
                            else: pt=c;pf=g
                        t=tt;m=100;break
                    pt=tt;pf=f
            else: t=(wat-oy)*iy;m=100
        else:
            t=-oy*iy;m=99
    for k in range(nbx):
        a,x=boxhit(ox,oy,oz,ix,iy,iz,B[k],t)
        if a<t: t=a;m=k;ax=x
    return t,m,ax
@nb.njit(fastmath=True,cache=True)
def occl(ox,oy,oz,dx,dy,dz,B,nbx,L):
    ix=1/dx if abs(dx)>1e-7 else 1e7;iy=1/dy if abs(dy)>1e-7 else 1e7;iz=1/dz if abs(dz)>1e-7 else 1e7
    for k in range(nbx):
        if boxhit(ox,oy,oz,ix,iy,iz,B[k],L)[0]<L: return True
    return False
@nb.njit(fastmath=True,cache=True)
def env(dx,dy,dz,P,o):
    g=max(dy,0.);b=.014*g
    # two long soft boxes overhead
    s=0.
    if dy>.02:
        u=dx/dy;v=dz/dy
        s=math.exp(-((u+.9)/.16)**4)*math.exp(-((v-.5)/2.2)**4)+.55*math.exp(-((u-1.5)/.12)**4)*math.exp(-((v-.9)/2.)**4)
    o[0]=(b*.55+s*.55)*P[0];o[1]=(b*.72+s*.62)*P[0];o[2]=(b*1.05+s*.75)*P[0]
@nb.njit(fastmath=True,cache=True)
def shade(ox,oy,oz,dx,dy,dz,B,mat,nbx,P,Tx,Wt,r1,r2,o,rr):
    # returns t; colour in o; rr = (reflectivity,nx,ny,nz,px,py,pz,rough)
    wat=P[1];t,m,ax=hit(ox,oy,oz,dx,dy,dz,B,nbx,wat,Wt);rr[0]=0.
    if m<0: env(dx,dy,dz,P,o);return 1e9
    px=ox+dx*t;py=oy+dy*t;pz=oz+dz*t;nx=ny=nz=0.;er=eg=ebb=0.;ref=0.;rough=0.;al=.5
    if m==100:
        e=.07;nx=-(wh(Wt,px+e,pz)-wh(Wt,px-e,pz))/(2*e);nz=-(wh(Wt,px,pz+e)-wh(Wt,px,pz-e))/(2*e);ny=1/math.sqrt(1+nx*nx+nz*nz);nx*=ny;nz*=ny
        h=py-wat;q=max(0.,h);cr=.006;cg=.034;cb=.046;al=.25
        q=1.35/(1+math.exp(-(h-.018)/.026));er=(.002+.012*q)*P[0];eg=(.007+.060*q)*P[0];ebb=(.014+.080*q)*P[0]
        c=max(0.,-(dx*nx+dy*ny+dz*nz));ref=.03+.97*(1-c)**5
    elif m==99:
        ny=1.;cr=.055;cg=.060;cb=.072;c=-dy;ref=.06+.75*(1-c)**4;rough=.012
        f=math.exp(-max(0.,abs(px)-14)/10-max(0.,-pz-10)/14-max(0.,pz-36)/6);cr*=f;cg*=f;cb*=f;ref*=f
    else:
        if ax==0: nx=-1. if dx>0 else 1.
        elif ax==1: ny=-1. if dy>0 else 1.
        else: nz=-1. if dz>0 else 1.
        k=mat[m]
        if k==0:   # wall: dark gold coated
            cr=.085;cg=.088;cb=.098;ref=.05;rough=.045
            v=.97+.03*math.sin(py*61+.6*math.sin(px*2.1))*math.sin(py*17.3);cr*=v;cg*=v;cb*=v
            if ax==0: cr*=.6;cg*=.6;cb*=.6
            for s in range(2):
                q=abs(px-(DX if s==0 else -DX))-HW;w=max(q,py-SH)
                if w>-.02 and P[2+4*s]>0:
                    g=P[2+4*s]*(1.5*math.exp(-(w/.10)**2)+.10*math.exp(-w/.55));er+=g*P[3+4*s];eg+=g*P[4+4*s];ebb+=g*P[5+4*s]
        elif k==1: # screen
            cr=.022;cg=.028;cb=.030;ref=.04;rough=.006
            if ax==2 and nz<0:
                u=(px+SX)/(2*SX)*TW-.5;v=(SY1-py)/(SY1-SY0)*TH-.5
                er=bil(Tx,u,v,0);eg=bil(Tx,u,v,1);ebb=bil(Tx,u,v,2)
                w=min(SX+.25-abs(px),min(py-SY0+.25,SY1+.25-py))
                if w<.12: er+=.10*P[0];eg+=.12*P[0];ebb+=.13*P[0]
        else:      # door
            cr=.16;cg=.17;cb=.19;ref=.14;rough=.04
    # key light
    lx=-20+r1*4-px;ly=26+r2*4-py;lz=-16.-pz;L=math.sqrt(lx*lx+ly*ly+lz*lz);lx/=L;ly/=L;lz/=L;ndl=nx*lx+ny*ly+nz*lz;s=0.
    if ndl>0 and P[10]>0 and not occl(px+nx*.01,py+ny*.01,pz+nz*.01,lx,ly,lz,B,nbx,L): s=ndl*P[10]*1500/(L*L)
    # fill from the screen side
    fx=14-px;fy=22-py;fz=18-pz;L=math.sqrt(fx*fx+fy*fy+fz*fz);ndf=max(0.,(nx*fx+ny*fy+nz*fz)/L);f=ndf*P[11]*260/(L*L)
    a=.16*P[0]*(.35+.65*min(1.,py/3) if ny<.5 else 1.)
    if ny>.5 and m==99:
        q=max(abs(pz)-.5,0.);a*=1-.6*math.exp(-q/1.2)*(1. if abs(px)<WX else 0.)*P[12]
    o[0]=er+cr*(s*1.05+f*.75+a*.8);o[1]=eg+cg*(s*.96+f*.9+a*.95);o[2]=ebb+cb*(s*.82+f*1.15+a*1.25)
    if m==100 and s>0:   # sun glints
        hx=lx-dx;hy=ly-dy;hz=lz-dz;q=(hx*nx+hy*ny+hz*nz)/math.sqrt(hx*hx+hy*hy+hz*hz)
        g=max(q,0.)**220*s*1.6;o[0]+=g;o[1]+=g*.95;o[2]+=g*.85
    if m==99 and P[15]>0:  # glow of the wave on the floor is handled by the mist pass
        pass
    rr[0]=ref;rr[1]=nx;rr[2]=ny;rr[3]=nz;rr[4]=px;rr[5]=py;rr[6]=pz;rr[7]=rough
    return t
YS=1.6
@nb.njit(fastmath=True,cache=True)
def mist(ox,oy,oz,dx,dy,dz,tm,M,S,P,o,j):
    # M: ripple map, S: smooth map  (z -20..34, x +-20, 16/unit ; S at 2/unit)
    if abs(dy)>1e-6:
        t=(YS-oy)/dy
        if 0<t<tm:
            x=ox+dx*t;z=oz+dz*t;g=min(1.+.25/(abs(dy)+.06),3.0)*P[15]
            bil3(M,(x+20)*16-.5,(z+20)*16,g,o)
    # volume glow
    H=5.4
    if abs(dy)>1e-6:
        a=(H-oy)/dy;b=(0.-oy)/dy;t0=max(min(a,b),0.);t1=min(max(a,b),tm)
    elif oy<H: t0=0.;t1=min(tm,80.)
    else: return
    if t1<=t0: return
    t1=min(t1,t0+70.);n=int(min(18,3+(t1-t0)/1.8));st=(t1-t0)/n
    for q in range(n):
        t=t0+(q+j)*st;y=oy+dy*t;w=math.exp(-abs(y-YS)/1.1)*min(1.,(H-y)*1.2)*st*P[14]
        u=(ox+dx*t+20)*2-.5;v=(oz+dz*t+20)*2
        bil3(S,u,v,w,o)
@nb.njit(fastmath=True,cache=True,parallel=True)
def trace(W,H,cam,B,mat,nbx,P,Tx,Wt,M,S,spp,seed):
    img=np.zeros((H,W,3),np.float32);dep=np.zeros((H,W),np.float32)
    ex,ey,ez=cam[0],cam[1],cam[2];f=cam[12]
    for i in nb.prange(H):
        o=np.zeros(3);o2=np.zeros(3);rr=np.zeros(8);r2_=np.zeros(8)
        for j in range(W):
            h=(i*73856093)^(j*19349663)^((seed+1)*83492791);h=(h^(h>>13))*1274126177&0x7fffffff;a0=(h&0xffff)/65536.;h=(h^(h>>11))*1103515245&0x7fffffff;b0=((h>>8)&0xffff)/65536.;dm=1e9
            ns=spp;l0=0.;d0=0.
            for s0 in range(spp):
                s=(0,3,1,2)[s0]
                if s0==2:
                    pass
                u1=(a0+s*.7548776662)%1.;u2=(b0+s*.5698402910)%1.
                sx=(s%2+.25+.5*u1)/2 if spp>=4 else u1;sy=((s//2)%2+.25+.5*u2)/2 if spp>=4 else u2
                X=(2*(j+sx)/W-1)*f*W/H;Y=(1-2*(i+sy)/H)*f
                dx=cam[3]*X+cam[6]*Y+cam[9];dy=cam[4]*X+cam[7]*Y+cam[10];dz=cam[5]*X+cam[8]*Y+cam[11];L=1/math.sqrt(dx*dx+dy*dy+dz*dz);dx*=L;dy*=L;dz*=L
                g1=(u1*7.13+.31)%1.*2-1;g2=(u2*5.71+.77)%1.*2-1
                t=shade(ex,ey,ez,dx,dy,dz,B,mat,nbx,P,Tx,Wt,g1,g2,o,rr);dm=min(dm,t)
                if P[13]>0: mist(ex,ey,ez,dx,dy,dz,t,M,S,P,o,u1)
                if rr[0]>.004:
                    c=2*(dx*rr[1]+dy*rr[2]+dz*rr[3]);q=rr[7]
                    vx=dx-c*rr[1]+g1*q;vy=dy-c*rr[2]+g2*q*.6;vz=dz-c*rr[3]+(u1+u2-1)*q
                    if rr[2]>.5 and vy<.002: vy=.002
                    L=1/math.sqrt(vx*vx+vy*vy+vz*vz);vx*=L;vy*=L;vz*=L
                    qx=rr[4]+rr[1]*.01;qy=rr[5]+rr[2]*.01;qz=rr[6]+rr[3]*.01;o2[:]=0
                    t2=shade(qx,qy,qz,vx,vy,vz,B,mat,nbx,P,Tx,Wt,g2,g1,o2,r2_)
                    if P[13]>0: mist(qx,qy,qz,vx,vy,vz,t2,M,S,P,o2,u2)
                    for k in range(3): o[k]+=o2[k]*rr[0]
                for k in range(3): img[i,j,k]+=min(o[k],6.)
                lu=min(o[0],6.)+min(o[1],6.)+min(o[2],6.)
                if s0==0: l0=lu;d0=t
                if s0==1 and abs(lu-l0)<.10*(lu+l0)*.5+.006 and abs(t-d0)<.05*t: ns=2;break
            for k in range(3): img[i,j,k]/=ns
            dep[i,j]=dm
    return img,dep
def camera(e,t,fov=35):
    e=np.array(e,float);t=np.array(t,float);w=t-e;w/=np.linalg.norm(w);r=np.cross([0,1,0],w);r/=np.linalg.norm(r);u=np.cross(w,r)
    return np.concatenate([e,r,u,w,[math.tan(math.radians(fov/2))]])
def proj(c,p,W,H):
    q=np.asarray(p,float)-c[:3];x,y,z=q@c[3:6],q@c[6:9],q@c[9:12];z=np.maximum(z,1e-3) if np.ndim(z) else max(z,1e-3)
    return (x/z/c[12]*H/W+1)*W/2,(1-y/z/c[12])*H/2,z,H/(2*c[12]*z)
def boxes(doorA=99,doorB=99,wall=True,screen=True,cut=False):
    B=[];m=[]
    if wall:
        a,b=DX-HW,DX+HW
        for x0,x1,y0,y1 in((-WX,-b,0,WH),(-a,a,0,WH),(b,WX,0,WH),(-b,-a,SH,WH),(a,b,SH,WH)): B.append((x0,x1,y0,y1,-.5,.5));m.append(0)
    if screen: B.append((-SX-.25,SX+.25,SY0-.25,SY1+.25,SZ,SZ+.5));m.append(1)
    for c,y in((DX,doorA),(-DX,doorB)):
        if y<40: B.append((c-1.0-y,c+1.0-y,0.,5.8,-.95,-.55));m.append(2)
    return np.array(B,float),np.array(m,np.int64)
# ---------- splats ----------
@nb.njit(fastmath=True,cache=True)
def splat(img,xs,ys,rs,cs):
    H,W=img.shape[:2]
    for n in range(len(xs)):
        r=rs[n];R=r*3
        if r<=0: continue
        for i in range(max(0,int(ys[n]-R)),min(H,int(ys[n]+R)+2)):
            for j in range(max(0,int(xs[n]-R)),min(W,int(xs[n]+R)+2)):
                q=((i-ys[n])**2+(j-xs[n])**2)/(r*r)
                if q<9:
                    w=math.exp(-q)
                    for k in range(3): img[i,j,k]+=w*cs[n,k]
@nb.njit(fastmath=True,cache=True)
def balls(img,dep,c,ps,rad,cols,mirror,lit):
    H,W=img.shape[:2];f=c[12]
    for n in range(len(ps)):
        qx=ps[n,0]-c[0];qy=ps[n,1]-c[1];qz=ps[n,2]-c[2];z=qx*c[9]+qy*c[10]+qz*c[11]
        if z<1: continue
        cx=((qx*c[3]+qy*c[4]+qz*c[5])/z/f*H/W+1)*W/2;cy=(1-(qx*c[6]+qy*c[7]+qz*c[8])/z/f)*H/2;R=rad[n]*H/(2*f*z)
        for i in range(max(0,int(cy-R-1)),min(H,int(cy+R)+2)):
            for j in range(max(0,int(cx-R-1)),min(W,int(cx+R)+2)):
                a=(j+.5-cx)/R;b=(cy-i-.5)/R;q=a*a+b*b;cov=min(1.,max(0.,(1-math.sqrt(q))*R+.5))
                if cov<=0: continue
                d=math.sqrt(max(0.,1-q));zz=z-d*rad[n]
                if zz>dep[i,j]+.02: continue
                nx=a*c[3]+b*c[6]-d*c[9];ny=a*c[4]+b*c[7]-d*c[10];nz=a*c[5]+b*c[8]-d*c[11]
                l=max(0.,-.45*nx+.72*ny-.52*nz)*lit+.045*lit*(.6+.4*ny);s=max(0.,-.35*nx+.82*ny-.45*nz)**60*.8*lit
                for k in range(3): img[i,j,k]=img[i,j,k]*(1-cov)+(cols[n,k]*l+s)*cov
                if cov>.5: dep[i,j]=zz
# ---------- grade / text ----------
FT={}
def font(name,s):
    k=(name,s)
    if k not in FT: FT[k]=ImageFont.truetype(f'fonts/{name}.ttf',s)
    return FT[k]
def text(W,H,items):
    """items: (string,x,y,size,font,alpha,anchor,colour) in 1920x1080 units"""
    k=H/1080;out=np.zeros((H,W,3),F)
    for s,x,y,z,fn,a,an,col in items:
        if a<=.003: continue
        im=Image.new('L',(W,H));ImageDraw.Draw(im).text((x*k,y*k),s,font=font(fn,max(6,int(z*k))),fill=255,anchor=an)
        m=np.asarray(im,F)/255*a;out=out*(1-m[...,None])+m[...,None]*np.array(col,F);A=m if 'A' not in locals() else 1-(1-A)*(1-m)
    return (out,A) if 'A' in locals() else (None,None)
@nb.njit(fastmath=True,cache=True)
def tone(img,g,ex):
    H,W=img.shape[:2];o=np.empty((H,W,3),np.float32)
    for i in range(H):
        for j in range(W):
            v=1-.33*(((j/W-.5)*2)**2+((i/H-.5)*2)**2)**1.3/1.8
            for k in range(3):
                x=img[i,j,k]*v*ex;x=(x*(2.51*x+.03))/(x*(2.43*x+.59)+.14)
                o[i,j,k]=min(max(x,0.),1.)**(1/2.2)+g[i,j]
    return o
def grade(img,seed,ex=1.,bloom=.16):
    H,W=img.shape[:2];b=cv2.resize(img,(W//4,H//4),interpolation=cv2.INTER_AREA);s=H/1080
    g=cv2.GaussianBlur(b,(0,0),3*s)*.5+cv2.GaussianBlur(b,(0,0),10*s)*.3+cv2.GaussianBlur(b,(0,0),30*s)*.2
    img=img*(1-bloom*.5)+cv2.resize(g,(W,H),interpolation=cv2.INTER_LINEAR)*bloom*2
    n=np.random.default_rng(seed).standard_normal((H,W)).astype(F)*.009
    return tone(img.astype(F),n,ex)
def finish(o,items,W,H,fade=1.):
    t,a=text(W,H,items)
    if a is not None: 
        sh=cv2.GaussianBlur(a,(0,0),9*H/1080)[...,None]
        o=o*(1-.8*np.clip(sh*2.2,0,1));o=o*(1-a[...,None])+t
    return (np.clip(o*fade,0,1)*255+.5).astype(np.uint8)
sm=lambda x,a=0.,b=1.:(lambda u:u*u*(3-2*u))(np.clip((x-a)/(b-a),0,1))
