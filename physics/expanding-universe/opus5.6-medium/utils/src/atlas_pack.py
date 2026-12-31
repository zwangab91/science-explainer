import numpy as np
A=[np.load(f'gal/a_{i:02d}.npy').astype('f4') for i in range(28)]
r=np.random.default_rng(1);ax=(np.arange(384)+.5)/384*2.3-1.15;X,Y=np.meshgrid(ax,ax)
for i in range(8): # smooth elliptical galaxies
    e=r.uniform(1,1.7);R=np.hypot(X,Y*e);I=.055*np.exp(-7.67*((R/.24+.003)**.25-1))/6;I=np.minimum(I,1.6)*np.clip((1.05-R)/.5,0,1)**1.5;A.append(I[...,None]*np.array([1.05,.80,.52]))
np.save('gal/atlas.npy',np.stack(A).astype('f2'))
