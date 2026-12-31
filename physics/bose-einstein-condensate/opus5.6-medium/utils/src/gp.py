# two sodium condensates released and allowed to run into each other (Gross-Pitaevskii, 2-D cut; third direction expands by Castin-Dum scaling)
import numpy as np,scipy.fft as sf,sys
hb=1.0545718e-34;m=22.9898*1.66054e-27;h=2*np.pi*hb;um=1e-6
wx,wy=2*np.pi*18,2*np.pi*250;mu=h*1100
mode=sys.argv[1] # both | one
dx=.42*um;nx,ny=1440,1536;x=(np.arange(nx)-nx/2+.5)*dx;y=(np.arange(ny)-ny/2+.5)*dx
nys=64;ys=(np.arange(nys)-nys/2+.5)*dx
V=.5*m*(wx**2*x[:,None]**2+wy**2*ys[None]**2)+h*9000*np.exp(-2*x[:,None]**2/(9*um)**2)
psi=np.sqrt(np.clip(mu-V,0,None)/mu).astype('c16');psi*=(x[:,None]<0)
psi=psi+1e-3*(x[:,None]<0)*(V<mu*1.3)
kx=2*np.pi*np.fft.fftfreq(nx,dx);k2=kx[:,None]**2+(2*np.pi*np.fft.fftfreq(nys,dx))[None]**2
n0=(abs(psi)**2).sum();dt=4e-6;K=np.exp(-hb*k2/2/m*dt)
for i in range(1500): # imaginary time, density in units with g n = mu
    psi*=np.exp(-(V+mu*abs(psi)**2-mu)/hb*dt/2);psi=sf.ifft2(sf.fft2(psi,workers=2)*K,workers=2);psi*=np.exp(-(V+mu*abs(psi)**2-mu)/hb*dt/2);psi*=np.sqrt(n0/(abs(psi)**2).sum())
P=np.zeros((nx,ny),'c8');o=(ny-nys)//2;P[:,o:o+nys]=psi
c=(abs(psi)**2).sum(1);print('centre um',(c*x).sum()/c.sum()/um,flush=True);D=2*abs((c*x).sum()/c.sum())
if mode=='both': P=P+1j*P[::-1]
k2=(kx[:,None]**2+(2*np.pi*np.fft.fftfreq(ny,dx))[None]**2)
T=.040;nf=100;t=0;fr=[];tn=np.linspace(0,1,nf)**1.6*T;j=0
while j<nf:
    if t>=tn[j]-1e-9:
        d=(abs(P)**2);d=d[nx//2-600:nx//2+600,ny//2-600:ny//2+600].reshape(600,2,600,2).mean((1,3));fr.append(d.astype('f2') if d.max()>1 else d.astype('f4'));j+=1
        if j==nf:break
    dt=min(8e-6+t*.03,1.5e-4,tn[j]-t);bz=np.sqrt(1+(wy*t)**2)
    f=lambda:np.exp(-1j*mu/bz*abs(P)**2/hb*dt/2).astype('c8')
    P=P*f();P=sf.ifft2(sf.fft2(P,workers=2)*np.exp(-1j*hb*k2/2/m*dt).astype('c8'),workers=2);P=P*f();t+=dt
A=np.array([a.astype('f4') for a in fr]);np.savez(f'cache/gp_{mode}.npz',d=A,t=tn,px=2*dx/um,D=D/um)
c=A[-1][:,280:320].mean(1);xx=(np.arange(600)-299.5)*2*dx/um;s=abs(xx)<60;q=c[s]-np.convolve(c,np.ones(19)/19,'same')[s]
F=abs(np.fft.rfft(q*np.hanning(len(q)),8192));fq=np.fft.rfftfreq(8192,2*dx/um);print(mode,'fringe um',1/fq[F[50:].argmax()+50],'h t/(m D)',h*T/m/D/um,'norm',A[0].sum(),A[-1].sum())
