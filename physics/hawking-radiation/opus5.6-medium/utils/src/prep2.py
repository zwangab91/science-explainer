import numpy as np
from paths import ROOT
from PIL import Image
from scipy.ndimage import map_coordinates as mc, gaussian_filter as gf
im={k:np.asarray(Image.open(ROOT+f'/assets/cmb/{k}.png').convert('L'),np.float32)/255 for k in('px','nx','py','ny','pz','nz')}
H,W=1024,2048;lon=(.5-(np.arange(W)+.5)/W)*2*np.pi;lat=(.5-(np.arange(H)+.5)/H)*np.pi
lo,la=np.meshgrid(lon,lat);x,z,y=np.cos(la)*np.cos(lo),np.cos(la)*np.sin(lo),np.sin(la);a=np.stack([abs(x),abs(y),abs(z)]);m=a.argmax(0);o=np.zeros((H,W),np.float32)
for ax,(p,n) in enumerate((('px','nx'),('py','ny'),('pz','nz'))):
    for s,k in((1,p),(-1,n)):
        c=(x,y,z)[ax];q=(m==ax)&(c*s>0);A=np.abs(c[q])
        sc,tc={'px':(-z,-y),'nx':(z,-y),'py':(x,z),'ny':(x,-z),'pz':(x,-y),'nz':(-x,-y)}[k]
        o[q]=mc(im[k],[(tc[q]/A+1)/2*1023,(sc[q]/A+1)/2*1023],order=1)
v=(o-o.mean())/o.std();v=np.clip(v,-3,3)/3
c=np.stack([.55+.36*v,.24+.20*v,.075+.085*v],-1);np.save(ROOT+'/assets/cmb.npy',np.maximum(c,0).astype(np.float32));np.save(ROOT+'/assets/cmbl.npy',c.reshape(128,8,256,8,3).mean((1,3)).astype(np.float32))
