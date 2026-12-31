import numpy as np,json; from field import *
C={(c['id'],c['i']):(c['t0'],c['t1']) for c in json.load(open(HERE+'cues.json'))['cues']}
O,born=simulate(C[('s1',0)][0]+1.5); np.savez(HERE+'a/sim.npz',O=O.astype('f4'),born=born); print(O.shape)
