"""heights of women aged 20+, NHANES 2009-2012, and 240 drawn at random with the survey weights"""
import rdata,numpy as np,warnings;warnings.filterwarnings('ignore')
d=rdata.read_rda('../data/NHANESraw.rda')['NHANESraw'];w=d[(d.Gender=='female')&(d.Age>=20)&d.Height.notna()]
h=w.Height.values.astype('f4');p=w.WTMEC2YR.values.astype(float);np.savez('cache/women.npz',h=h,w=p)
np.save('cache/women240.npy',np.random.default_rng(4).choice(h,240,p=p/p.sum(),replace=False))
