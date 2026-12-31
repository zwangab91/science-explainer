"""The hall: the crossing of a great domed church, modelled on the Pantheon in Paris (dome 67 m up), simplified.
Every surface is a fine grid patch; light is stored at the grid points. Writes hall.npz. x east, y north, z up, metres."""
import numpy as np
P=[];rng=np.random.default_rng(1)
STONE,FLOOR,DOME,GOLD,WOOD,GLASS,PAINT,DARK,COL=range(9)
def patch(p,mat,look=None,flip=False,rep=None):
    """p: (nu,nv,3) grid; normals point toward `look` (a point or a function of position)"""
    p=np.asarray(p,float);du=np.gradient(p,axis=0);dv=np.gradient(p,axis=1);n=np.cross(du,dv);l=np.linalg.norm(n,axis=2,keepdims=True);n=n/np.maximum(l,1e-9)
    if look is not None:
        L=look(p) if callable(look) else np.asarray(look)-p
        if np.nanmean((n*L).sum(2))<0:n=-n;flip=True
        else:flip=False
    elif flip:n=-n
    nu,nv=p.shape[:2];i=np.arange(nu*nv).reshape(nu,nv);a,b,c,d=i[:-1,:-1].ravel(),i[1:,:-1].ravel(),i[1:,1:].ravel(),i[:-1,1:].ravel()
    f=np.concatenate([np.stack([a,b,c],1),np.stack([a,c,d],1)])
    if flip:f=f[:,::-1]
    P.append((p.reshape(-1,3),n.reshape(-1,3),f,mat));return P[-1]
def rot(q,k):
    c,s=[(1,0),(0,1),(-1,0),(0,-1)][k%4];v,n,f,m=q;R=np.array([[c,-s,0],[s,c,0],[0,0,1]],float);return(v@R.T,n@R.T,f,m)
def quad(a,b,c,d,mat,look,h=.5):
    a,b,c,d=map(lambda x:np.asarray(x,float),(a,b,c,d));nu=max(2,int(max(np.linalg.norm(b-a),np.linalg.norm(c-d))/h)+1);nv=max(2,int(max(np.linalg.norm(d-a),np.linalg.norm(c-b))/h)+1)
    u=np.linspace(0,1,nu)[:,None,None];v=np.linspace(0,1,nv)[None,:,None];return patch((1-u)*(1-v)*a+u*(1-v)*b+u*v*c+(1-u)*v*d,mat,look)
def box(c,s,mat,h=.5):
    c=np.array(c,float);s=np.array(s,float)/2
    for ax in range(3):
        for g in(-1,1):
            o=[0,1,2];o.remove(ax);e=np.zeros(3);e[ax]=g*s[ax];U=np.zeros(3);U[o[0]]=s[o[0]];W=np.zeros(3);W[o[1]]=s[o[1]]
            quad(c+e-U-W,c+e+U-W,c+e+U+W,c+e-U+W,mat,lambda p,e=e:np.broadcast_to(e,p.shape),h)
def lathe(prof,c,mat,n=96,a0=0,a1=2*np.pi,out=True,flute=0,fd=.05):
    """profile [(r,z)...] split at sharp corners"""
    prof=np.array(prof,float);th=np.linspace(a0,a1,n+1)
    segs=[prof[i:i+2] for i in range(len(prof)-1)] if prof.ndim==2 else prof
    for s in segs:
        L=np.linalg.norm(s[1]-s[0]);k=max(2,int(L/.5)+1);u=np.linspace(0,1,k)[:,None];q=s[0]*(1-u)+s[1]*u;r=q[:,0][:,None]*np.ones_like(th);z=q[:,1][:,None]*np.ones_like(th)
        p=np.stack([c[0]+r*np.cos(th),c[1]+r*np.sin(th),c[2]+z],2);d=s[1]-s[0];nr,nz=(d[1],-d[0])
        # outward side of the profile walked upward is +r; `out` False looks to the axis
        sg=1 if out else -1;N=np.stack([sg*nr*np.cos(th)+0*r,sg*nr*np.sin(th)+0*r,sg*nz+0*r],2);patch(p,mat,lambda p,N=N:N)
def smooth_lathe(prof,c,mat,n=96,out=True,flute=0,fd=0):
    prof=np.array(prof,float);th=np.linspace(0,2*np.pi,n+1);r=prof[:,0][:,None]*(1-fd*(np.abs(np.sin(flute*th/2))[None,:]**.7 if flute else 0));z=prof[:,1][:,None]*np.ones_like(th)
    p=np.stack([c[0]+r*np.cos(th),c[1]+r*np.sin(th),c[2]+z],2);patch(p,mat,lambda p:(p-np.array([c[0],c[1],0]))*np.array([1,1,0])*(1 if out else -1))
def column(x,y,z0,h,r,fl=20,seg=4):
    """fluted shaft, moulded base, leafy capital"""
    box((x,y,z0+.12*r*2),(2.9*r,2.9*r,.24*r*2),COL,1);t=np.linspace(0,np.pi,7)
    zb=z0+.48*r;base=[(1.40*r-.0+.17*r*np.sin(a)-.0,zb+.17*r*(1-np.cos(a))) for a in t]+[(1.2*r,zb+.42*r),(1.18*r,zb+.55*r)]+[(1.14*r+.10*r*np.sin(a),zb+.55*r+.10*r*(1-np.cos(a))) for a in t]+[(r,zb+.82*r)]
    smooth_lathe(base,(x,y,0),COL,28);hc=2.3*r;s0=zb+.8*r;s1=z0+h-hc;u=np.linspace(0,1,max(8,int((s1-s0)/.8)))
    smooth_lathe([(r*(1-.14*k**1.8),s0+(s1-s0)*k) for k in u],(x,y,0),COL,fl*seg,True,fl,.085)
    rt=.86*r;u=np.linspace(0,1,8);smooth_lathe([(rt*(1+.10*np.sin(np.pi*min(1,k*8))*(k<.13)+.42*k**3),s1+hc*.86*k) for k in u],(x,y,0),COL,24)
    for row,(k0,lh,na,ph) in enumerate(((.03,.40,8,0),(.10,.62,8,.5),(.40,.50,4,.5))):
        for i in range(na):
            a=2*np.pi*(i+ph)/na+(0 if row<2 else 0);w=(.40 if row<2 else .22)*r;q=np.linspace(0,1,7);R=rt*1.05+.10*r*q+ (.34 if row<2 else .62)*r*np.clip(q-.55,0,1)**1.5*2.2;Z=s1+hc*(k0+lh*np.sin(q*np.pi*.62)/np.sin(np.pi*.5)*.95)
            g=np.linspace(-1,1,5);W=w*np.sin(np.pi*(.18+.80*q))**.6;d=np.array([np.cos(a),np.sin(a)]);e=np.array([-d[1],d[0]])
            p=np.stack([x+(R[:,None]+.06*r*(1-np.abs(g)))*d[0]+W[:,None]*g*e[0],y+(R[:,None]+.06*r*(1-np.abs(g)))*d[1]+W[:,None]*g*e[1],Z[:,None]+0*g],2);patch(p,COL,lambda p,d=d:np.broadcast_to(np.array([d[0],d[1],.2]),p.shape))
    box((x,y,z0+h-.13*r),(2.75*r,2.75*r,.26*r),COL,1)
def entab(a,b,z,side,dep=.9):
    """entablature along a line a->b (2d), bottom at z, height 2.4; `side` = 2d direction it faces"""
    a=np.array(a,float);b=np.array(b,float);s=np.array(side,float)
    pr=[(0,0),(0,.32),(.06,.32),(.06,.68),(.14,.74),(.14,.80),(.0,.80),(.0,1.42),(.08,1.46),(.08,1.72),(.34,1.76),(.60,1.80),(.60,2.0),(.68,2.04),(.80,2.30),(.80,2.4),(0,2.4)]
    n=int(np.linalg.norm(b-a)/.6)+2;u=np.linspace(0,1,n)[:,None]
    for (o0,z0),(o1,z1) in zip(pr[:-1],pr[1:]):
        l=a*(1-u)+b*u;p=np.stack([np.c_[l+s*o0,np.full(n,z+z0)],np.c_[l+s*o1,np.full(n,z+z1)]],1);N=np.array([s[0]*(z1-z0),s[1]*(z1-z0),-(o1-o0)]);patch(p,STONE,lambda p,N=N:np.broadcast_to(N,p.shape))
    L=np.linalg.norm(b-a);m=int(L/.36)
    for i in range(m):
        c=a+(b-a)*(i+.5)/m+s*.17;box((c[0],c[1],z+1.60),(.2 if s[0]==0 else .20,.2,.22),STONE,1)
A=10.5;Wd=7.5;HS=15.;RING=24.6;E=36.
def quarter():
    """everything in the +x arm and the pier at +x+y; copied four times"""
    # arch edge -> ring: the pendentive
    n=121;y=np.linspace(-Wd,Wd,n);z=HS+np.sqrt(np.maximum(0,Wd**2-y**2));th=np.radians(41)*y/Wd;v=np.linspace(0,1,14)
    def pend(B,T):
        o=[]
        for s in v:
            q=B*(1-s)+T*s;r0=np.hypot(B[:,0],B[:,1]);r1=np.hypot(T[:,0],T[:,1]);r=r1+(r0-r1)*(1-s)**1.6;k=r/np.hypot(q[:,0],q[:,1]);q=q.copy();q[:,0]*=k;q[:,1]*=k;q[:,2]=B[:,2]+(T[:,2]-B[:,2])*s;o.append(q)
        return np.stack(o,1)
    ring=lambda t:np.stack([A*np.cos(t),A*np.sin(t),np.full_like(t,RING)],1)
    # archivolt band standing 12 cm proud, then the pendentive
    patch(pend(np.stack([np.full(n,A),y,z],1),ring(th)),STONE,(0,0,20))
    for r0,r1,o in((7.5,8.05,.14),(8.05,8.35,.24)):
        t=np.linspace(0,np.pi,61);
        for (ra,oa,rb,ob) in((r0,o,r1,o),(r1,o,r1,0)):
            p=np.stack([np.stack([A-oa+0*t,ra*np.cos(t),HS+ra*np.sin(t)],1),np.stack([A-ob+0*t,rb*np.cos(t),HS+rb*np.sin(t)],1)],1);patch(p,STONE,lambda p,oa=oa,ob=ob:np.broadcast_to((-1,0,0),p.shape) if oa==ob else (p-np.array([0,0,HS]))*np.array([0,1,1]))
    t=np.linspace(np.radians(41),np.radians(49),16);u=(t-t[0])/(t[-1]-t[0]);patch(pend(np.stack([A+(Wd-A)*u,Wd+(A-Wd)*u,np.full(16,HS)],1),ring(t)),STONE,(0,0,20))
    # pier: chamfer face, faces toward the arms, engaged columns, impost
    quad((A,Wd,0),(Wd,A,0),(Wd,A,HS),(A,Wd,HS),STONE,(0,0,7))
    d=1/np.sqrt(2)
    for s in(-1,1):column((A+Wd)/2-.12+s*1.25*d,(A+Wd)/2-.12-s*1.25*d,0,12.6,.62)
    c=np.array([(A+Wd)/2,(A+Wd)/2])-.55*d*np.array([1,1]);e=np.array([d,-d]);entab(c-e*2.35,c+e*2.35,12.6,(-d,-d))
    for g in(-1,1):
        a_=c+g*e*2.35;b_=a_+np.array([d,d])*1.2;o=g*e;quad((*a_,12.6),(*b_,12.6),(*b_,15),(*a_,15),STONE,lambda p,o=o:np.broadcast_to((*o,0),p.shape))
    for g in(-1,1):
        quad((A,g*Wd,0),(A+2.4,g*Wd,0),(A+2.4,g*Wd,HS),(A,g*Wd,HS),STONE,(12,0,7));quad((A+2.4,g*Wd,0),(A+2.4,g*(Wd+6),0),(A+2.4,g*(Wd+6),HS),(A+2.4,g*Wd,HS),STONE,lambda p:np.broadcast_to((1,0,0),p.shape))
        entab((A,g*(Wd-.03)),(A+2.4,g*(Wd-.03)),12.6,(0,-g));entab((A+2.4,g*Wd),(E,g*Wd),12.6,(0,-g))
        quad((A+2.4,g*Wd,12.6),(E,g*Wd,12.6),(E,g*(Wd+6),12.6),(A+2.4,g*(Wd+6),12.6),STONE,lambda p:np.broadcast_to((0,0,-1),p.shape))
        for x in(15.1,19.4,23.7,28.0,32.3):column(x,g*(Wd+.15),0,12.6,.58)
        quad((A+2.4,g*(Wd+6),0),(E,g*(Wd+6),0),(E,g*(Wd+6),12.6),(A+2.4,g*(Wd+6),12.6),STONE,(25,0,6))
        for x in(17.25,21.55,25.85,30.15):          # painted panels in the aisle walls
            box((x,g*(Wd+5.95),6.2),(3.0,.12,6.4),GOLD,1);box((x,g*(Wd+5.90),6.2),(2.7,.12,6.1),PAINT,.4)
    # coffered barrel vault
    nx,na=170,240;x=np.linspace(A,E,nx);t=np.linspace(0,np.pi,na);cx=((x-A-1.2)/2.35)%1;ct=(t/np.pi*11)%1
    f=lambda q,w:np.clip((np.minimum(q,1-q)-w)/.05,0,1);g=f(cx,.13)[:,None]*f(ct,.13)[None,:]+.6*f(cx,.24)[:,None]*f(ct,.24)[None,:];g[x<A+1.2]=0;r=Wd+.22*g
    patch(np.stack([x[:,None]+0*r,r*np.cos(t),HS+r*np.sin(t)],2),DOME,lambda p:-(p-np.array([0,0,HS]))*np.array([0,1,1]))
    # end wall with a great arched window: opening |y|<4, z 5.5..15 + half round
    w=4.;zs=5.5;ym=np.linspace(-Wd,Wd,61);T=np.linspace(0,np.pi,49);lk=lambda p:np.broadcast_to((-1,0,0),p.shape)
    quad((E,-Wd-6,0),(E,Wd+6,0),(E,Wd+6,zs),(E,-Wd-6,zs),STONE,lk)
    for g in(-1,1):quad((E,g*w,zs),(E,g*(Wd+6),zs),(E,g*(Wd+6),HS),(E,g*w,HS),STONE,lk)
    p=np.stack([np.stack([E+0*T,r*np.cos(T),HS+r*np.sin(T)],1) for r in np.linspace(w,Wd+.4,8)],1);patch(p,STONE,lk)
    X=E+.9;patch(np.stack([np.stack([x_+0*T,w*np.cos(T),HS+w*np.sin(T)],1) for x_ in(E,X)],1),STONE,(E,0,HS))
    for g in(-1,1):quad((E,g*w,zs),(X,g*w,zs),(X,g*w,HS),(E,g*w,HS),STONE,(E,0,10))
    quad((E,-w,zs),(X,-w,zs),(X,w,zs),(E,w,zs),STONE,(E,0,30))
    G.append(('end',X));quad((X,-w,zs),(X,w,zs),(X,w,HS),(X,-w,HS),GLASS,lk);patch(np.stack([np.stack([X+0*T,r*np.cos(T),HS+r*np.sin(T)],1) for r in(.01,w)],1),GLASS,lk)
    for q in(-2.4,-.8,.8,2.4):box((X-.12,q,(zs+HS+np.sqrt(w*w-q*q))/2),(.14,.12,HS+np.sqrt(w*w-q*q)-zs),DARK,2)
    for q in np.arange(zs+1.6,HS+3,1.6):
        h=w if q<HS else np.sqrt(max(.1,w*w-(q-HS)**2));box((X-.12,0,q),(.12,2*h,.10),DARK,2)
    # doorway below the window
    box((E-.10,0,2.2),(.3,3.4,4.4),STONE,1);box((E-.2,0,2.05),(.3,2.6,4.1),DARK,1);box((E-.3,0,4.6),(.7,4.0,.4),STONE,1)
G=[]
i0=len(P);quarter();Q=P[i0:]
for k in(1,2,3):P.extend(rot(q,k) for q in Q)
# ring cornice, drum
lathe([(A,24.6),(A-.12,24.6),(A-.12,25.),(A-.3,25.1),(A-.3,25.35),(A-.75,25.55),(A-.75,25.8),(A-.85,26.0),(A-.85,26.15),(A+.3,26.15)],(0,0,0),STONE,192,out=False)
Rw=A+.3;nb=16;zs,zt=29.2,36.2;hw=1.15
for b in range(nb):
    c=2*np.pi*(b+.5)/nb;db=np.pi/nb;wa=hw/Rw;L=(0,0,33)
    cyl=lambda a,z,r=Rw:np.stack([r*np.cos(a),r*np.sin(a),z],-1)
    def pc(a0,a1,z0,z1,na=6,nz=14):a,z=np.meshgrid(np.linspace(c+a0,c+a1,na),np.linspace(z0,z1,nz),indexing='ij');patch(cyl(a,z),STONE,lambda p:-p*np.array([1,1,0]))
    pc(-db,-wa,26.15,zt);pc(wa,db,26.15,zt);pc(-wa,wa,26.15,zs);T=np.linspace(0,np.pi,25)
    top=np.stack([c+wa*np.cos(T),zt+hw*np.sin(T)],1);out=np.stack([c+db*np.cos(T)/np.maximum(np.abs(np.cos(T)),np.sin(T)),zt+np.sin(T)/np.maximum(np.abs(np.cos(T)),np.sin(T))*2.9],1);s=np.linspace(0,1,6)[None,:,None];q=top[:,None]*(1-s)+out[:,None]*s;patch(cyl(q[...,0],q[...,1]),STONE,lambda p:-p*np.array([1,1,0]));pc(-db,db,zt+2.9,42.2,8,8)
    R1=Rw+.8;edge=np.concatenate([[[c+wa,zs]],top,[[c-wa,zs]],[[c+wa,zs]]]);patch(np.stack([cyl(edge[:,0],edge[:,1]),cyl(edge[:,0],edge[:,1],R1)],1),STONE,(Rw*np.cos(c),Rw*np.sin(c),33))
    a,z=np.meshgrid(np.linspace(c-wa,c+wa,5),np.linspace(zs,zt,8),indexing='ij');patch(cyl(a,z,R1),GLASS,lambda p:-p*np.array([1,1,0]));q=top[:,None]*(1-s)+np.array([c,zt])*s;patch(cyl(q[...,0],q[...,1],R1),GLASS,lambda p:-p*np.array([1,1,0]))
    ca,sa=np.cos(c),np.sin(c)
    for q in np.linspace(zs+1.2,zt+.3,6):
        n0=len(P);box((R1-.1,0,q),(.08,2*hw,.07),DARK,2)
        for i in range(n0,len(P)):v,n,f,m=P[i];M=np.array([[ca,-sa,0],[sa,ca,0],[0,0,1]]);P[i]=(v@M.T,n@M.T,f,m)
    n0=len(P);box((R1-.1,0,(zs+zt+hw)/2),(.08,.08,zt+hw-zs),DARK,2)
    for i in range(n0,len(P)):v,n,f,m=P[i];P[i]=(v@M.T,n@M.T,f,m)
    a=2*np.pi*b/nb;column((A-.55)*np.cos(a),(A-.55)*np.sin(a),27.0,11.2,.40,16,3)
lathe([(A-1.1,26.15),(A-1.1,27.0),(A+.3,27.0)],(0,0,0),STONE,192,out=False)
lathe([(A+.3,38.2),(A-.95,38.2),(A-.95,38.6),(A-1.0,38.6),(A-1.0,39.3),(A-1.15,39.4),(A-1.55,39.75),(A-1.6,40.1),(A+.2,40.1)],(0,0,0),STONE,192,out=False)
# coffered inner dome with its round opening
na,nz=24*22+1,150;th=np.linspace(0,2*np.pi,na);ph=np.linspace(0,np.radians(71),nz);k=ph/ph[-1];row=(k-.05)/.86*6;cr=np.where((k>.05)&(k<.91),row%1,0);ca=(th/(2*np.pi)*24)%1
fq=lambda q,w:np.clip((np.minimum(q,1-q)-w)/.05,0,1);g=(fq(ca,.12)[:,None]*fq(cr,.12)[None,:]+.7*fq(ca,.22)[:,None]*fq(cr,.22)[None,:])*(1-.5*k);r=(A-.2)+.26*g;zz=41.8+(10.6)*np.sin(ph)*1.0+0*r+.26*g*np.sin(ph)
patch(np.stack([r*np.cos(ph)*np.cos(th)[:,None],r*np.cos(ph)*np.sin(th)[:,None],zz],2),DOME,(0,0,38))
lathe([(A+.3,40.1),(A-.2,40.1),(A-.2,41.8)],(0,0,0),STONE,192,out=False);ro=(A-.2)*np.cos(ph[-1]);zo=41.8+10.6*np.sin(ph[-1])
lathe([(ro+.05,zo-.05),(ro-.1,zo-.12),(ro-.25,zo),(ro-.25,zo+1.0)],(0,0,0),GOLD,120,out=False)
# the painted dome above
u=np.linspace(0,1,40);prof=np.stack([8.2*np.cos(u*np.pi/2)**.8,zo+1+(67.8-zo-1)*np.sin(u*np.pi/2)],1);th=np.linspace(0,2*np.pi,129);patch(np.stack([prof[:,0][:,None]*np.cos(th),prof[:,0][:,None]*np.sin(th),prof[:,1][:,None]+0*th],2),PAINT,(0,0,52))
# floor; the platform for the sand is made in the film itself
n=2*76+1;x=np.linspace(-38,38,n);patch(np.stack(np.meshgrid(x,x,[0.],indexing='ij'),-1)[:,:,0],FLOOR,(0,0,9))
# solid cores behind the entablatures of the piers (added after the light was computed; pack.py gives them their neighbours' light)
for sx in(-1,1):
    for sy in(-1,1):box((sx*11.7,sy*10.2,13.78),(2.3,5.3,2.55),STONE,.6);box((sx*10.2,sy*11.7,13.78),(5.3,2.3,2.55),STONE,.6)
PR=[(0,0),(0,.32),(.06,.32),(.06,.68),(.14,.74),(.14,.80),(.0,.80),(.0,1.42),(.08,1.46),(.08,1.72),(.34,1.76),(.60,1.80),(.60,2.0),(.68,2.04),(.80,2.30),(.80,2.4)]
def cap(a,side,o,z=12.6,back=1.25):      # closes the open end of an entablature
    a=np.array(a,float);s=np.array(side,float)
    for (o0,z0),(o1,z1) in zip(PR[:-1],PR[1:]):
        if z1==z0:continue
        w=np.linspace(-back,1,8)[:,None];f=lambda oo,zz:np.concatenate([np.stack([np.r_[a+s*(-back+(oo+back)*u),z+zz] for u in np.linspace(0,1,6)])]);patch(np.stack([f(o0,z0),f(o1,z1)],1),STONE,lambda p:np.broadcast_to((*o,0),p.shape))
for q in range(4):
    c_,s_=[(1,0),(0,1),(-1,0),(0,-1)][q];r2=lambda v:(v[0]*c_-v[1]*s_,v[0]*s_+v[1]*c_);d=1/np.sqrt(2);c=np.array([9.,9.])-.55*d;e=np.array([d,-d])
    for g in(-1,1):cap(r2(c+g*e*2.353),r2((-d,-d)),r2(g*e));cap(r2((A-.003,g*(Wd-.03))),r2((0,-g)),r2((-1,0)))
# join
V=np.concatenate([p[0] for p in P]);N=np.concatenate([p[1] for p in P]);o=np.cumsum([0]+[len(p[0]) for p in P[:-1]]);F=np.concatenate([p[2]+k for p,k in zip(P,o)]);M=np.concatenate([np.full(len(p[2]),p[3]) for p in P]);MV=np.concatenate([np.full(len(p[0]),p[3]) for p in P])
ar=np.linalg.norm(np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]),axis=1);ok=ar>1e-9;F,M=F[ok],M[ok]
np.savez('hall.npz',V=V.astype('f4'),N=N.astype('f4'),F=F.astype('u4'),M=M.astype('u1'),MV=MV.astype('u1'));print(len(V),len(F),'oculus',ro,zo)
