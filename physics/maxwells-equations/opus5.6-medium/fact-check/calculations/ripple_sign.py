"""Electric and magnetic field reaching a point 6 units away, from the film's own exact field code.
Usage: python3 ripple_sign.py <folder with the film's phys.py>"""
import sys;sys.path.insert(0,sys.argv[1])
import numpy as np, phys as ph
r=np.array([6.])
for t in np.linspace(6.0,8.6,14):
    e=ph.fields(ph.Shake,t,r,np.array([1e-9]));print(round(t,2),'E_y*r',round(float(e[1][0]*6),3),'B*r',round(float(e[2][0]*6),3))
print('charge height at t=.3,.6,1.2:',ph.sh_y(np.array([.3,.6,1.2])))
