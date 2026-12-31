# noise tile, milk-in-tea stirring, checked Planck cube
import numpy as np,cv2
rng=np.random.default_rng(7);n=1024
k=np.fft.fftfreq(n)*n;K=np.hypot(*np.meshgrid(k,k));out=[]
for i in range(4):
    a=np.fft.ifft2(np.fft.fft2(rng.standard_normal((n,n)))*np.exp(-(K/26)**2)*(K>3)).real;out.append(a/a.std())
np.save('a/noise.npy',np.stack(out,-1).astype('f2'))
m=384;y,x=np.mgrid[0:m,0:m].astype('f4');u=(x-m/2)/(m/2);v=(y-m/2)/(m/2);r=np.hypot(u,v)
c=np.exp(-(((u+.25)**2+(v+.1)**2)/.045)**2).astype('f4');F=[]
psi=[cv2.GaussianBlur(rng.standard_normal((m,m)),(0,0),s) for s in(34,30,22,20)];psi=[p/p.std() for p in psi]
def vel(t):
    w=np.clip(1-r**2,0,1)**2;p=sum(P*np.sin(t*.55+i*1.7) for i,P in enumerate(psi))*w*.030+.34*np.exp(-(r/.62)**2)*np.exp(-t/14);gy,gx=np.gradient(p,2/m);return gy,-gx
dt=1/24
for f in range(330):
    a,b=vel(f*dt);g=.55
    c=cv2.remap(c,(x-a*dt*g*m/2).astype('f4'),(y-b*dt*g*m/2).astype('f4'),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
    if f>90:c=cv2.GaussianBlur(c,(0,0),.33+.5*min(1,(f-90)/200))
    if f%2==0:F.append(np.clip(c,0,1).astype('f2'))
F=np.stack(F);ins=r<.98;mean=F[-1][ins].mean();print('milk',F.shape,[round(float(q[ins].std()),3) for q in F[::20]]);np.save('a/milk.npy',F)
