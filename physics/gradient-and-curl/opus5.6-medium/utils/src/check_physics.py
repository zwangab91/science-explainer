"""Independent numerical checks of every physical claim in the film, from first principles."""
import numpy as np
from scipy.integrate import quad, dblquad
rng=np.random.default_rng(0); P=print
P('1. GRADIENT: steepest direction and slope, by brute force over 3600 directions')
f=lambda x,y:2.1*np.exp(-((x-1)**2+(y-.4)**2)/3)+.8*np.exp(-((x+2)**2+(y+1)**2)/2)
h=1e-5; G=lambda x,y:np.array([(f(x+h,y)-f(x-h,y))/2/h,(f(x,y+h)-f(x,y-h))/2/h]); a=np.linspace(0,2*np.pi,3600,endpoint=False); w1=w2=0
for x,y in rng.uniform(-2.5,2.5,(200,2)):
    g=G(x,y); D=(f(x+h*np.cos(a),y+h*np.sin(a))-f(x-h*np.cos(a),y-h*np.sin(a)))/2/h; k=D.argmax()
    w1=max(w1,abs(np.angle(np.exp(1j*(a[k]-np.arctan2(g[1],g[0])))))); w2=max(w2,abs(D[k]-np.hypot(*g)))
P(f'   worst direction error {np.degrees(w1):.3f} deg (grid step 0.1), worst slope error {w2:.1e}')
P('2. LOOPS ON A HILL: total climb around 200 random closed loops, and curl of the gradient')
m=0;c=0
for _ in range(200):
    t=np.linspace(0,2*np.pi,4001); r=1+.3*np.sin(3*t+rng.uniform(0,6)); X=rng.uniform(-1,1)+r*np.cos(t); Y=rng.uniform(-1,1)+r*np.sin(t); g=G(X,Y); dx,dy=np.diff(X),np.diff(Y); m=max(m,abs(sum((g[0][1:]+g[0][:-1])/2*dx+(g[1][1:]+g[1][:-1])/2*dy)))
    x,y=rng.uniform(-2,2,2);e=1e-3; c=max(c,abs((G(x+e,y)[1]-G(x-e,y)[1]-G(x,y+e)[0]+G(x,y-e)[0])/2/e))
P(f'   largest net climb {m:.1e}, largest curl {c:.1e}')
def spin(v,p,R,V0,n=6,drag=1,steady=True):
    """blade-element wheel: n flat blades 0..R from the hub, drag ~|dv|^(drag-1) dv normal to blade; averages torque over wheel angle; finds zero-torque spin"""
    s=(np.arange(40)+.5)/40*R; ph=np.linspace(0,2*np.pi/n,24,endpoint=False)[:,None]+np.arange(n)*2*np.pi/n; ph=ph[...,None]
    X=p[0]+s*np.cos(ph); Y=p[1]+s*np.sin(ph); u,w=v(X,Y); vt=-(u-V0[0])*np.sin(ph)+(w-V0[1])*np.cos(ph)
    T=lambda om:np.sum(s*np.abs(vt-om*s)**(drag-1)*(vt-om*s))
    lo,hi=-50,50
    for _ in range(80):
        mid=(lo+hi)/2
        if T(mid)>0: lo=mid
        else: hi=mid
    return mid
P('3. PADDLE WHEEL IN A STRAIGHT RIVER u=U(1-y^2/w^2), U=4.5, w=3, wheel radius 0.55')
U,W=4.5,3.; riv=lambda x,y:(U*(1-y**2/W**2),0*y)
for y in (0,1.5,2.0,2.4): curl=2*U*y/W**2; P(f'   y={y}: curl={curl:.3f}  curl/2={curl/2:.3f}  wheel freely drifting (linear drag)={spin(riv,(0,y),.55,(riv(0,y)[0],0)):.3f}  pinned axle (linear)={spin(riv,(0,y),.55,(0,0)):.3f}  pinned (quadratic drag)={spin(riv,(0,y),.55,(0,0),drag=2):.3f}')
P('4. IDEAL (IRROTATIONAL) WHIRLPOOL v=k/r, wheel radius 0.5 at r=2.45, carried by the water')
k=3.1; vor=lambda x,y:(-k*y/(x*x+y*y),k*x/(x*x+y*y)); e=1e-4; x,y=2.45,0.
P(f'   curl there = {((vor(x+e,y)[1]-vor(x-e,y)[1])-(vor(x,y+e)[0]-vor(x,y-e)[0]))/2/e:.1e};  carried round at {k/2.45**2:.3f} rad/s;  wheel turns at {spin(vor,(2.45,0),.5,(0,k/2.45)):.1e} rad/s (linear drag), {spin(vor,(2.45,0),.5,(0,k/2.45),drag=2):.1e} (quadratic)')
t=np.linspace(0,2*np.pi,20001); P(f'   circulation round a loop that encloses the core = {np.trapezoid(vor(2*np.cos(t),2*np.sin(t))[0]*-2*np.sin(t)+vor(2*np.cos(t),2*np.sin(t))[1]*2*np.cos(t),t):.3f} = 2 pi k, all of it from the spinning core')
P('5. GENERATOR: point dipole at d=2.05 on the axis (x) of a ring R=1.5, turning about z; A = m x r / r^3')
R,d,w=1.5,2.05,1.
def ring(a): return np.array([0*a,R*np.cos(a),R*np.sin(a)]),np.array([0*a,-np.sin(a),np.cos(a)])   # anticlockwise about +x
def E(a,th):
    p,tt=ring(a); r=p-np.array([d,0,0])[:,None]; md=w*np.array([-np.sin(th),np.cos(th),0]); A=np.cross(md,r.T).T/np.linalg.norm(r,axis=0)**3; return -(A*tt).sum(0)
a=np.linspace(0,2*np.pi,721)[:-1]
for th in (0,30,60,90,180,270):
    e_=E(a,np.radians(th)); emf=e_.mean()*2*np.pi*R; pred=2*np.pi*R**2*w*np.sin(np.radians(th))/(R*R+d*d)**1.5
    P(f'   theta={th:3d}: emf={emf:+.4f}  -dPhi/dt={pred:+.4f}  spread of E along wire={np.ptp(e_):.1e}')
P('   At 90 deg (the frozen moment) E is the same at every point of the wire. Positive emf: E anticlockwise about +x, so electrons are pushed clockwise.')
