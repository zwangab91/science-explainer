# independent check: thin superconducting bowl as a lattice of square current loops (stream function), normal field zero
import numpy as np,sys
mu0=4e-7*np.pi;Ri=.034;ang=1.02;z0=Ri*np.cos(ang)
def seg(p,a,b):
    # H (without 1/4pi*I) of straight segments a->b at p : (P,N,3)
    r1=p[:,None]-a[None];r2=p[:,None]-b[None];n1=np.linalg.norm(r1,axis=-1);n2=np.linalg.norm(r2,axis=-1);c=np.cross(r1,r2);d=n1*n2+(r1*r2).sum(-1)
    return c*((n1+n2)/(n1*n2*d+1e-30))[...,None]/(4*np.pi)
def grid(na,nt,R):
    A=ang*(1-np.cos(np.linspace(0,np.pi/2,na+1)))[::1];A=ang*np.sin(np.linspace(0,np.pi/2,na+1));T=np.linspace(0,2*np.pi,nt+1)
    X=lambda a,t:np.stack([R*np.sin(a)*np.cos(t),R*np.sin(a)*np.sin(t),z0-R*np.cos(a)],-1)
    a0,t0=np.meshgrid(A[:-1],T[:-1],indexing='ij');a1,t1=np.meshgrid(A[1:],T[1:],indexing='ij');a0,t0,a1,t1=[v.ravel() for v in(a0,t0,a1,t1)]
    a0=np.maximum(a0,1e-4);P=[X(a0,t0),X(a1,t0),X(a1,t1),X(a0,t1)];c=X((a0+a1)/2,(t0+t1)/2);n=np.array([0,0,z0])-c;n/=np.linalg.norm(n,axis=1)[:,None];return P,c,n
class B:
    def __init__(s,na=18,nt=40,R=Ri):
        s.P,s.c,s.n=grid(na,nt,R);s.K=(s.F(s.c)*s.n[:,None]).sum(-1);s.inv=np.linalg.inv(s.K)
    def F(s,p): P=s.P;return sum(seg(p,P[i],P[(i+1)%4]) for i in range(4))
def mag(h,dx=0,dy=0,tilt=0,Br=.65,a=.003,L=.022,n=3):
    M=Br/mu0;q=[];x=[]
    for sg in(1,-1):
        for i in range(n):
            m=6*i+4;r0,r1=a*i/n,a*(i+1)/n
            for j in range(m):
                t=2*np.pi*(j+.5)/m;r=(r0+r1)/2;q.append(sg*M*np.pi*(r1**2-r0**2)/m);x.append([sg*L/2,r*np.cos(t),r*np.sin(t)])
    q=np.array(q);x=np.array(x);c,s_=np.cos(tilt),np.sin(tilt);x=x@np.array([[c,0,s_],[0,1,0],[-s_,0,c]]);return q,x+[dx,dy,h]
def H0(p,q,x): d=p[:,None]-x[None];r=np.linalg.norm(d,axis=-1);return (d*(q/(4*np.pi*r**3))[...,None]).sum(1)
def force(b,q,x,h):
    g=b.inv@(-(H0(b.c,q,x)*b.n).sum(1));Hi=(b.F(x)*g[None,:,None]).sum(1);f=mu0*q[:,None]*Hi;return f.sum(0),np.cross(x-x.mean(0),f).sum(0),g
m=6000*np.pi*.003**2*.022;W=m*9.81
for na,nt,R in((14,32,.034),(20,44,.034),(20,44,.0355)):
    b=B(na,nt,R);hs=np.linspace(-.004,.012,9);F=np.array([force(b,*mag(h),h)[0][2] for h in hs])/W;k=np.where((F[:-1]>1)&(F[1:]<=1))[0];print(na,nt,R,'lift/weight',F.round(2),'floats at cm',[round(100*np.interp(-1,-F[i:i+2],hs[i:i+2]),2) for i in k])
b=B(20,44);h=100*0
hs=np.linspace(-.002,.008,21);F=np.array([force(b,*mag(h),h)[0][2] for h in hs])/W;h=float(np.interp(-1,-F,hs));print('h',h*100)
for lab,kw in(('x +1mm',dict(dx=.001)),('y +1mm',dict(dy=.001)),('tilt +5deg',dict(tilt=np.radians(5)))):
    f,t,_=force(b,*mag(h,**kw),h);print(lab,'force/weight',(f/W).round(3),'torque uN m',(t*1e6).round(2))
q,x=mag(h);f,t,g=force(b,q,x,h);p=b.c+b.n*.0025;Hs=H0(p,q,x)+(b.F(p)*g[None,:,None]).sum(1);print('peak field 2.5 mm above lead mT',np.linalg.norm(Hs,axis=1).max()*mu0*1e3)
# film data file
D=np.load(sys.argv[1].rstrip('/')+'/src/cache/bowl.npz');Z=float(D['z0']);print('film h cm',float(D['h']),'z0',Z,{k:D[k].shape for k in D})
Lm=D['L'][0];ins=lambda L:((np.linalg.norm(L-[0,0,Z],axis=-1)>3.42)&(np.linalg.norm(L-[0,0,Z],axis=-1)<3.68)&(L[...,2]<-.02))
for i in(0,8,16): L=D['L'][i];near=((np.abs(np.linalg.norm(L-[0,0,Z],axis=-1)-3.55)<.15)&(L[...,2]<0)).sum(1);ok=near<4;print('height',round(float(D['HS'][i]),2),'lines kept',int(ok.sum()),'of',len(L),'points inside lead in kept lines',int(ins(L[ok]).sum()))
# direction and pattern of the skin current just under the magnet
i=np.argmin(np.linalg.norm(D['c']-[0,0,Z-3.4],axis=1));print('film skin current under the magnet (x along magnet, N at +x):',D['KK'][0][i],'normal',D['n'][i],'expected n x H with H about -x')
# ball
bl=np.load(sys.argv[1].rstrip('/')+'/src/cache/ball.npz');print('closest approach of ball lines to centre, cm',min(np.hypot(v[:,0],v[:,1]).min() for v in bl.values()))
