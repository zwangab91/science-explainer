import sys;sys.path.insert(0,'/root/film/src')
from lib import *;import time
os.environ['OPENCV_IO_ENABLE_OPENEXR']='1'
for n in('UMa Alp','UMa Eta','Sco Alp','Sco Lam'):
    d=nz(NM[n]);print(n,np.degrees(np.arccos(d@FW)),np.degrees(np.arctan2(d@BS[2],d@BS[1])))
sh=lambda x:(tosrgb(aces(x))*255).astype(np.uint8)
W,H=960,540
r=[]
for b in(0,.5,.9,.99):r.append(sh(bloom(sky(W,H,1-b,BS,FW,k=0,E=3,gain=.06))))
t=time.time();c0=city(W,H,0,0,1.9,5,5.1);print(time.time()-t);t=time.time();c1=city(W,H,.9,0,1.9,5,5.1);print(time.time()-t)
r+=[sh(bloom(c0)),sh(bloom(c1))]
import bpy
def exr(p):
    im=bpy.data.images.load(p);a=np.array(im.pixels[:],np.float32).reshape(im.size[1],im.size[0],4)[::-1];return a
for n in('in','soft','hard'):np.save(O+f'cp_{n}.npy',exr(O+f'cp_{n}.exr'))
a=[np.load(O+f'cp_{n}.npy') for n in('in','soft','hard')]
r+=[sh(a[0][...,:3]*3+.3*a[1][...,:3]),sh(a[2][...,:3])]
cv2.imwrite(O+'pv.png',np.vstack([np.hstack(r[i:i+2]) for i in range(0,8,2)])[...,::-1])
