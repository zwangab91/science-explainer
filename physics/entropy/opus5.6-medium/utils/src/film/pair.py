# two equal atoms, soft repulsion, velocity Verlet; saved at 48/s
import numpy as np,json
x=np.array([[-1.55,-.62],[1.5,.30]]);v=np.array([[.95,.42],[-.62,-.02]]);dt=1/4800
def F(x):
    d=x[0]-x[1];r=np.hypot(*d);f=max(0,3000*(.62-r))*d/r;return np.array([f,-f])
o=[];a=F(x);e0=.5*(v**2).sum()
for s in range(int(4.0/dt)):
    if s%100==0:o.append(x.round(4).tolist())
    v+=a*dt/2;x=x+v*dt;a=F(x);v+=a*dt/2
print('energy drift',.5*(v**2).sum()/e0-1,o[-1]);json.dump(o,open('web/pair.json','w'))
