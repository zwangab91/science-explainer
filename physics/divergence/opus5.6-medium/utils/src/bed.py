"""Pond bed: sand with thousands of overlapping pebbles, painted into a height map and a colour map (seeded)."""
import numpy as np
from scipy.ndimage import gaussian_filter as gf
N=4096; EXT=12.; rng=np.random.default_rng(31); cell=2*EXT/N
def fn(n,beta,seed,lo=1):
    r=np.random.default_rng(seed); f=np.fft.fftfreq(n)*n; k=np.hypot(*np.meshgrid(f,f)); k[0,0]=1; A=np.where(k>=lo,k**(-beta),0); A[0,0]=0
    z=np.fft.ifft2(np.fft.fft2(r.normal(size=(n,n)))*A).real; return (z/z.std()).astype('f4')
x=(np.arange(N)+.5)*cell-EXT; X,Y=np.meshgrid(x,x); n1=fn(N,1.9,1); n2=fn(N,1.2,2,40); n3=fn(N,.6,3,300)
rip=np.sin((X*.8+Y*.45+n1*.35)*7.5); H=.10*n1+.022*rip*(.6+.4*np.tanh(n1))+.005*n2+.0009*n3; base=gf(H,6)
C=np.array([.36,.29,.19])*(1+.16*n2+.12*n3+.10*n1)[...,None]; C=C.astype('f4'); H=H.astype('f4')
dens=np.clip(.5+.55*fn(N,2.2,9,2)[::16,::16],.03,1)       # where gravel lies
for c in((1.37,-.83),(-4.4,-1.2)): xx=x[::16]; dens=np.maximum(dens,np.exp(-(np.add.outer((xx-c[1])**2,(xx-c[0])**2))/2.2))
PAL=np.array([[.34,.31,.27],[.46,.42,.35],[.24,.24,.25],[.52,.45,.36],[.30,.21,.16],[.58,.56,.51],[.20,.22,.21],[.40,.30,.21]])
def paint(n,r0,r1,p=1.,sink=.25):
    for _ in range(n):
        cx,cy=rng.uniform(-EXT,EXT,2)
        if rng.uniform()>dens[int((cy+EXT)/cell)//16,int((cx+EXT)/cell)//16]**p: continue
        a=r0*(r1/r0)**(rng.uniform()**1.6)
        if a>.10 and min(np.hypot(cx-1.37,cy+.83),np.hypot(cx+4.4,cy+1.2))<.35+a: continue
        b=a*rng.uniform(.62,.95); h=a*rng.uniform(.45,.75); th=rng.uniform(0,3.14); c,s=np.cos(th),np.sin(th); R=int(a*1.15/cell)+2
        i,j=int((cy+EXT)/cell),int((cx+EXT)/cell); i0,i1,j0,j1=max(i-R,0),min(i+R,N),max(j-R,0),min(j+R,N)
        dx=X[i0:i1,j0:j1]-cx; dy=Y[i0:i1,j0:j1]-cy; u=(dx*c+dy*s)/a; v=(-dx*s+dy*c)/b; k=rng.uniform(-.18,.18); d=np.abs(u)**2.35+np.abs(v+k*u*u)**2.35; m=d<1
        if not m.any(): continue
        z0=float(base[min(i,N-1),min(j,N-1)])*.6+float(H[i0:i1,j0:j1][m].mean())*.4-h*sink; z=z0+h*np.sqrt(np.clip(1-d,0,1))**.8+rng.uniform(-.1,.1)*h*u
        Hh=H[i0:i1,j0:j1]; mm=m&(z>Hh); Hh[mm]=z[mm]; col=PAL[rng.integers(8)]*rng.uniform(.75,1.2)
        g=1+.13*n3[i0:i1,j0:j1]+.10*n2[i0:i1,j0:j1]; 
        if rng.uniform()<.25: w=np.abs(u*np.cos(k*9)+v*np.sin(k*9)-k*2)<rng.uniform(.03,.08); g=g+w*.5
        C[i0:i1,j0:j1][mm]=(col*g[...,None])[mm]
paint(700,.16,.42,1.3,.45); paint(9000,.07,.19,1.1); paint(46000,.03,.085,.9)
ao=np.ones_like(H)
for s in(4,11,30): ao-=np.clip((gf(H,s)-H)/(s*cell)*.75,-.06,.4)
gy,gx=np.gradient(H,cell)
np.savez('a/bed.npz',h=H.astype('f2'),g=np.stack([gx,gy],-1).clip(-6,6).astype('f2'),c=(np.clip(C,0,1)**.5*255).astype('u1'),ao=(np.clip(ao,.1,1)*255).astype('u1'))

