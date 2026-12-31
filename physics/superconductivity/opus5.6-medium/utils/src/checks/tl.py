import film as F,numpy as np
from eng import q
O,H=F.leaner();n=np.hypot(F.AT[:,1],F.AT[:,2]-1)<1.1;n&=abs(F.AT[:,0])<5;d=np.stack([-F.AT[n][:,1],1-F.AT[n][:,2]],1)
for tt in np.arange(115,139,1.5): i=int((tt-q('d3')+.15)*24);print(tt,round(H[i,1],1),bool(H[i,2]),'lean %.2f'%(O[i][n][:,1:]*d).sum(1).mean())
