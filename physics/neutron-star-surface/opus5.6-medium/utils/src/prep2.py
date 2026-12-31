import os;R0=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
# mw2.npy: same sky with the darkest areas smoothed, for the strongly blueshifted squeeze shot, where the photo's coarse dark steps would show
import numpy as np
from scipy import ndimage as nd
m=np.load(R0+'work/assets/mw.npy');g=lambda a,s:np.stack([nd.gaussian_filter(a[...,c],s,mode=('nearest','wrap'),truncate=3) for c in range(3)],-1)
def sph(a,s): # gaussian of the same angular width everywhere on the sphere: wider in longitude near the poles
    H,W=a.shape[:2];lat=(.5-(np.arange(H)+.5)/H)*np.pi;sx=s/np.maximum(np.cos(lat),1e-4);k=np.fft.rfftfreq(W)
    F=np.fft.rfft(a,axis=1)*np.exp(-2*(np.pi*k[None,:]*sx[:,None])**2)[...,None];x=np.fft.irfft(F,W,axis=1)
    p=4*s;t=np.roll(x[:p][::-1],W//2,1);b=np.roll(x[-p:][::-1],W//2,1);y=np.concatenate([t,x,b],0);return nd.gaussian_filter1d(y,s,axis=0,truncate=3)[p:-p]
l=sph(np.minimum(m,.05),3)[...,1:2];w=np.clip((l-.007)/(.030-.007),0,1);w=w*w*(3-2*w)
np.save(R0+'work/assets/mw2.npy',(m*w+sph(np.minimum(m,.02),30)*(1-w)).astype(np.float32))
