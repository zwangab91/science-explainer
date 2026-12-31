import shots3; from shots3 import *
shots3.plate_o=shots3.plate
def pl(n):
    k,i=n.split('_') if '_' in n else (n,None)
    return shots3.plate_o(k+'_10' if i else n)
import sys
shots3.plate=pl
import os
if not os.path.exists(PL+'out_10.exr'):
    shots3._pl['out_10']=plate('beam_10')*.3
ims=[cv2.resize(shotQ(t,1),(960,540),interpolation=cv2.INTER_AREA) for t in(155.5,166.1,167.3,168.5)]
g=np.vstack([np.hstack(ims[:2]),np.hstack(ims[2:])]); cv2.imwrite('/tmp/gw/t.jpg',(g[...,::-1]*255).astype(np.uint8))
