import numpy as np
from cueq import q
# film time -> seconds since the Big Bang (log interpolation)
K=[(18.5,1e-5),(q('b5',0),1.0e-5),(q('b5',4),1.25e-5),(q('c1',1,1),3e-5),(q('d1',0),6e-5),(q('d1',2),3e-4),(q('d2',0,1)+.6,5.5e-4),(q('d3',0,1),2e-3),(q('e1',0)+.1,1.),(q('e1',2,1),1.),(q('f1',1),4.),(q('f2',0),20.),(q('f2',5,1),40.),
 (q('g1',0),60.),(q('g1',1,1),66.),(q('g2',0),120.),(q('g2',1,1),128.),(q('g3',0),180.),(q('g3',1,1),203.),(q('g4',0,1),226.),(q('g5',0),236.),(q('g5',3,1),262.),(q('g6',0),282.),(q('g6',0,1),310.),(q('i1',0),600.),(q('i1',1,1),1800.),(q('i1',4)-.3,3.156e10),(q('i1',4,1)-1.2,1e8*3.156e7)]
_t=np.array([k[0] for k in K]);_u=np.log([k[1] for k in K])
def ut(t): return float(np.exp(np.interp(t,_t,_u)))
z=np.load('phys/therm.npz')
H=np.array([(1.12e10/1.16e4/1e6*0+1.62e12,2.51e-5),(1.86e12,1.73e-5),(1.90e12,1.36e-5),(1.97e12,1.06e-5),(2.09e12,9.42e-6),(1.51e12,3.04e-5),(1.16e12,5.66e-5),(5.8e11,2.51e-4),(2.32e11,1.78e-3),(1.16e11,7.32e-3),(5.8e10,2.93e-2)]);H=H[np.argsort(H[:,1])]
_k=z['t']>.05;lt=np.r_[np.log(H[:,1]),np.log(z['t'][_k])];lT=np.r_[np.log(H[:,0]),np.log(z['T'][_k]*1.160451812e10)]
def temp(u): return float(np.exp(np.interp(np.log(u),lt,lT))) if u<1.9e4 else 0
if __name__=='__main__':
    for a,b in K: print(round(a,1),b,f'{temp(b):.3g}')
