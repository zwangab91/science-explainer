from field import *
C={(c['id'],c['i']):(c['t0'],c['t1']) for c in json.load(open(HERE+'cues.json'))['cues']}
t0=C[('s1',0)][0]-.6; O,_=simulate(C[('a1',0)][0]-t0,seed=8,t0=t0); np.savez(HERE+'a/simh.npz',O=O.astype('f4'),t0=t0)
