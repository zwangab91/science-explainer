"""Physics behind the pictures. Units c=1 where noted. Run directly to test."""
import numpy as np
# ---------- one shaken charge: exact Lienard-Wiechert (c=1, motion along y)
W1=2.4;AMP=.33   # a single shake: up and back, lasting W1
def sh_y(t):
    u=np.clip(t/W1,0,1);return AMP*np.sin(np.pi*u)**4
def sh_v(t):
    u=np.clip(t/W1,0,1);return AMP*np.pi/W1*4*np.sin(np.pi*u)**3*np.cos(np.pi*u)
def sh_a(t):
    u=np.clip(t/W1,0,1);s,c=np.sin(np.pi*u),np.cos(np.pi*u);return AMP*(np.pi/W1)**2*4*(3*s*s*c*c-s**4)
class Osc: # steady shaking that switches on smoothly at t=0
    def __init__(s,A=.10,w=2.4): s.A,s.w=A,w
    def g(s,t): u=np.clip(t/2.,0,1);return u*u*u*(10-15*u+6*u*u)
    def dg(s,t): u=np.clip(t/2.,0,1);return 30*u*u*(1-u)**2/2.
    def y(s,t): return s.A*s.g(t)*np.sin(s.w*t)
    def v(s,t): return s.A*(s.dg(t)*np.sin(s.w*t)+s.g(t)*s.w*np.cos(s.w*t))
    def a(s,t,h=1e-4): return (s.v(t+h)-s.v(t-h))/(2*h)
class Shake: y=staticmethod(sh_y);v=staticmethod(sh_v);a=staticmethod(sh_a)
def lines(M,t,th0,R,n=260):
    """field lines (rho,y): each keeps its angle in the charge's own rest frame. shape (len(th0),n,2)"""
    s=np.linspace(0,1,n)*R;tr=t-s;b=M.v(tr);c0=np.cos(th0)[:,None];c=(c0+b)/(1+b*c0);sn=np.sqrt(np.clip(1-c*c,0,1));return np.stack([s*sn,M.y(tr)+s*c],-1)
def fields(M,t,rho,y):
    """E_rho,E_y,B_phi of a unit charge (q/4pi eps0=1,c=1) at points"""
    rho=np.asarray(rho,float);y=np.asarray(y,float);d=np.hypot(rho,y);lo=t-d-2.;hi=t*np.ones_like(lo)
    for _ in range(60):
        m=.5*(lo+hi);f=t-m-np.hypot(rho,y-M.y(m));lo=np.where(f>0,m,lo);hi=np.where(f>0,hi,m)
    tr=.5*(lo+hi);R=t-tr;b=M.v(tr);a=M.a(tr);nr=rho/R;ny=(y-M.y(tr))/R;k=1-ny*b
    # velocity + acceleration parts ; n x ((n-b) x a) = (n-b)(n.a) - a(1-n.b)
    na=ny*a;Er=nr*(1-b*b)/(k**3*R*R)+(nr*na)/(k**3*R);Ey=(ny-b)*(1-b*b)/(k**3*R*R)+((ny-b)*na-a*k)/(k**3*R)
    B=ny*Er-nr*Ey  # (n x E) along phi, with rho x y... sign: phi_hat = y_hat x rho_hat
    return Er,Ey,B
# ---------- magnets as solenoids: flux function, contours are closed loops
from scipy.special import ellipk,ellipe
def psi_loop(rho,z,a,z0):
    m=4*a*rho/((a+rho)**2+(z-z0)**2);m=np.clip(m,1e-12,1-1e-12);return np.sqrt((a+rho)**2+(z-z0)**2)*((1-m/2)*ellipk(m)-ellipe(m))
def psi(rho,z,mags,a=.38,n=60):
    return sum(psi_loop(rho,z,a,z0)*(z1-z_0)/n for z_0,z1 in mags for z0 in (z_0+(np.arange(n)+.5)*(z1-z_0)/n))
def bar_B(P,L=1.1,a=.38,n=80):
    """direction field of a bar magnet along x centred at 0 (sum of current loops). P (...,3)"""
    x=P[...,0];r=np.hypot(P[...,1],P[...,2])+0.02;h=1e-3;f=lambda r_,z_:psi(r_,z_,[(-L,L)],a,n);Bz=(f(r+h,x)-f(np.maximum(r-h,1e-7),x))/(r+h-np.maximum(r-h,1e-7))/r;Br=-(f(r,x+h)-f(r,x-h))/(2*h)/r
    return np.stack([Bz,Br*P[...,1]/r,Br*P[...,2]/r],-1)
def biot(C,P,eps=.03):
    d=np.diff(C,axis=0);m=.5*(C[1:]+C[:-1]);r=P[:,None]-m[None];q=(r**2).sum(-1)+eps**2;return (np.cross(d[None],r)/q[...,None]**1.5).sum(1)/(4*np.pi)
if __name__=='__main__':
    r=np.random.default_rng(0)
    for M,T in((Shake,3.1),(Osc(),9.)):
        L=lines(M,T,np.linspace(.2,2.9,9),7,4001);mid=L[:,1:-1];tg=L[:,2:]-L[:,:-2];tg/=np.linalg.norm(tg,axis=-1,keepdims=True);k=slice(200,None,37)
        Er,Ey,B=fields(M,T,mid[:,k,0],mid[:,k,1]);E=np.stack([Er,Ey],-1);E/=np.linalg.norm(E,axis=-1,keepdims=True);print('line direction vs exact field, worst angle (deg):',np.degrees(np.arccos(np.clip((E*tg[:,k]).sum(-1),-1,1))).max(),'max speed/c',abs(M.v(np.linspace(0,9,4000))).max())
    # Maxwell: dB/dt=-curl E, dE/dt=curl B on random points
    M=Shake;rho=r.uniform(.8,3,200);y=r.uniform(-2,2,200);T=2.9;h=1e-3
    f=lambda t,a,b:fields(M,t,a,b)
    dB=(f(T+h,rho,y)[2]-f(T-h,rho,y)[2])/(2*h);dErdy=(f(T,rho,y+h)[0]-f(T,rho,y-h)[0])/(2*h);dEydr=(f(T,rho+h,y)[1]-f(T,rho-h,y)[1])/(2*h)
    curl=dErdy-dEydr # component along y x rho
    s=[np.abs(dB-q*curl).max()/np.abs(dB).max() for q in(1,-1)];print('Faraday residual for sign +/-:',s)
    dEy=(f(T+h,rho,y)[1]-f(T-h,rho,y)[1])/(2*h);rb=((rho+h)*f(T,rho+h,y)[2]-(rho-h)*f(T,rho-h,y)[2])/(2*h)/rho;print('Ampere-Maxwell residual +/-:',[np.abs(dEy-q*rb).max()/np.abs(dEy).max() for q in(1,-1)])
    div=((rho+h)*f(T,rho+h,y)[0]-(rho-h)*f(T,rho-h,y)[0])/(2*h)/rho+(f(T,rho,y+h)[1]-f(T,rho,y-h)[1])/(2*h);print('div E',abs(div).max())
    q=np.array([[2.,0,0],[0,2.,0],[1.5,1.,0]]);print('bar field',bar_B(q))
    ke,km=8.9875517862e9,1.25663706127e-6/4/np.pi;print('sqrt',np.sqrt(ke/km),'310740 from 439450:',439450/2**.5)
