# Independent check of the film's flow solver. A Fourier (pseudo-spectral) Navier-Stokes solver, written from
# scratch, runs the Taylor-Green vortex, a standard test flow, and prints kinetic energy and its loss rate.
# The film's lattice-Boltzmann solver is run on the same flow with: ./lbm tgv 64 400 > lbm_tgv_64_Re400.txt
import numpy as np, scipy.fft as sf, sys, time
n=int(sys.argv[1]); Re=float(sys.argv[2]); T=float(sys.argv[3]); dt=float(sys.argv[4]); W=int(sys.argv[5]) if len(sys.argv)>5 else 1
x=(np.arange(n)+.5)*2*np.pi/n; X,Y,Z=np.meshgrid(x,x,x,indexing='ij')
u=np.stack([np.sin(X)*np.cos(Y)*np.cos(Z),-np.cos(X)*np.sin(Y)*np.cos(Z),0*X]).astype('f4')
k=np.fft.fftfreq(n,1/n).astype('f4'); kz=np.fft.rfftfreq(n,1/n).astype('f4'); K=np.stack(np.meshgrid(k,k,kz,indexing='ij')); K2=(K**2).sum(0)
mask=(np.abs(K)<n/3).all(0); iK2=1/np.where(K2==0,1,K2); nu=1/Re
F=lambda a:sf.rfftn(a,axes=(1,2,3),workers=W); G=lambda a:sf.irfftn(a,s=(n,n,n),axes=(1,2,3),workers=W)
cr=lambda a,b:np.stack([a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]])
def rhs(U):
    N=F(cr(G(U),G(1j*cr(K,U))))*mask            # u x vorticity, products cut at 2/3 of the grid
    return N-K*((K*N).sum(0)*iK2)                # remove the gradient part (pressure)
U=F(u)*mask; E1=np.exp(-nu*K2*dt/2).astype('f4'); E2=E1*E1; t0=time.time(); e0=None
wt=np.full(kz.size,2.); wt[0]=1; wt[-1]=1
for s in range(int(round(T/dt))+1):
    if s%int(round(.25/dt))==0:
        p=(np.abs(U)**2).sum(0)*wt/float(n)**6; e=.5*p.sum(); print(f't {s*dt:.2f} E {e:.5f} loss rate {2*nu*.5*(K2*p).sum():.5f}',flush=True)
    a=rhs(U); b=rhs(E1*(U+dt/2*a)); c=rhs(E1*U+dt/2*b); d=rhs(E2*U+dt*E1*c)   # 4th-order Runge-Kutta, exact viscosity
    U=E2*U+dt/6*(E2*a+2*E1*(b+c)+d)
print(f'# grid {n}, Re {Re:g}, {time.time()-t0:.0f} s',file=sys.stderr)
