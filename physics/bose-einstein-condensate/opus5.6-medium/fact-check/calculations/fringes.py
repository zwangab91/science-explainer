"""Stripe spacing and contrast in the output of the film's own simulation (gp.py both -> cache/gp_both.npz).
Usage: python3 fringes.py gp_both.npz"""
import sys,numpy as np
from scipy.signal import find_peaks
d=np.load(sys.argv[1]);c=d['d'][-1][:,280:320].mean(1);px=float(d['px']);x=(np.arange(600)-299.5)*px
p,_=find_peaks(c,height=c.max()*.05)
print('D',d['D'],'t',d['t'][-1]);print('peaks um',x[p].round(1));print('spacing',np.diff(x[p]).round(1))
for i,j in zip(p[:-1],p[1:]):
    m=c[i:j].min();print(round(x[i],1),'contrast',round(float((min(c[i],c[j])-m)/(min(c[i],c[j])+m)),2),end='; ')
w=c[p];print('\nweighted mean spacing',np.average(np.diff(x[p]),weights=(w[1:]+w[:-1])/2))
