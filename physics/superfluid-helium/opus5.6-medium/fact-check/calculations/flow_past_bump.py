import numpy as np
# own Gross-Pitaevskii check: one soft bump, height .45, width 2.6, units sound speed=1; push on the bump at two speeds
N,M,d=256,128,.6;x=(np.arange(N)-N/2)*d;y=(np.arange(M)-M/2)*d;X,Y=np.meshgrid(x,y,indexing='ij');V=.45*np.exp(-(X**2+Y**2)/2/2.6**2);kx=2*np.pi*np.fft.fftfreq(N,d)[:,None];ky=2*np.pi*np.fft.fftfreq(M,d)[None];g=-X/2.6**2*V
def run(v):
    p=np.sqrt(np.clip(1-V,0,1)).astype(complex);dt=.05
    for i in range(1200):
        p*=np.exp(-(V+abs(p)**2-1)*dt/2);p=np.fft.ifft2(np.fft.fft2(p)*np.exp(-.5*((kx+.0)**2+ky**2)*dt));p*=np.exp(-(V+abs(p)**2-1)*dt/2)
    D=[];n0=1;T=2600
    for i in range(T):
        a=v*min(1,i/600);p*=np.exp(-.5j*dt*(V+abs(p)**2-1));p=np.fft.ifft2(np.fft.fft2(p)*np.exp(-.5j*((kx+a)**2+ky**2)*dt));p*=np.exp(-.5j*dt*(V+abs(p)**2-1))
        if i>1200:D.append((abs(p)**2*g).sum()*d*d)
        n0=min(n0,(abs(p)**2).min())
    print('speed',v,'mean push',round(np.mean(D),4),'biggest',round(np.abs(D).max(),3),'lowest density',round(n0,3))
run(.2);run(.92)
