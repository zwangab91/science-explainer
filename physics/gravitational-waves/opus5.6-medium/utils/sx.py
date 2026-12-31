from exr import rd
from eng import *
r=lambda p:rd('/tmp/gw/plates/'+p+'.exr')
ims=[post(r('base_20')+r('beam_20')*1.0,0,.6),post(r('base_20')+r('beam_20')+r('out_20'),0,.6),post(r('site_000'),0,.4),post(r('site_200'),0,.4)]
g=np.vstack([np.hstack([cv2.resize(x,(960,540),interpolation=cv2.INTER_AREA) for x in ims[i:i+2]]) for i in(0,2)]); cv2.imwrite('/tmp/gw/t.jpg',(g[...,::-1]*255).astype(np.uint8))
