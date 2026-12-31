# Two H atoms, parallel spins: UCCSD is exact (= full CI) for two electrons
import numpy as np
from pyscf import gto,scf,cc
Rs=[1.0,1.25,1.5,1.7,2,2.5,3,3.5,4,5,6,8];out=[]
ea=scf.ROHF(gto.M(atom='H',basis='aug-cc-pvtz',spin=1,verbose=0)).run().e_tot
for R in Rs:
    mf=scf.UHF(gto.M(atom=f'H 0 0 0;H 0 0 {R}',unit='Bohr',basis='aug-cc-pvtz',spin=2,verbose=0)).run(); c=cc.UCCSD(mf).run(); out.append(c.e_tot-2*ea)
np.save('/root/film/cache/trip.npy',np.array([Rs,out]));print(ea,dict(zip(Rs,np.round(out,5))),'E(2)=',out[4]+2*ea)
