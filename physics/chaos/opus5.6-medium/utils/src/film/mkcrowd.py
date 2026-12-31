import ctypes as ct,numpy as np
from dp import PM,L1
l=ct.CDLL('./libcrowd.so');pf=np.ctypeslib.ndpointer('f8',flags='C');l.crowd.argtypes=[pf,ct.c_double,ct.c_double,pf,ct.c_int,ct.c_int,ct.c_double,ct.c_int,np.ctypeslib.ndpointer('f4',flags='C')]
da=np.random.default_rng(5).uniform(-.5,.5,1000)*1e-3/L1;n=48*62;o=np.zeros((1000,n,2),'f4');l.crowd(PM,2.1,2.1,da,1000,n,1/48,50,o);np.save('cache/crowd.npy',o)
z=-30*np.cos(o[:,:,0])-30*np.cos(o[:,:,1])
for t in(2,4,6,8,10,14,20,40,60):print(t,np.histogram(z[:,t*48],np.linspace(-62,42,14))[0])
