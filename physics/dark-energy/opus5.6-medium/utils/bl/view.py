import bpy,numpy as np,sys
from PIL import Image
for n in sys.argv[1:]:
    im=bpy.data.images.load(f'/root/f/a/{n}.exr');w,h=im.size;a=np.array(im.pixels[:]).reshape(h,w,4)[::-1]
    if n=='meadow': # drop leaf clumps that float free of every tree
        from scipy.ndimage import label,binary_dilation as bd
        l,k=label(bd(a[...,3]>.15,iterations=3));c=np.bincount(l.ravel());c[0]=0;a[(l!=c.argmax())]=0;print('removed clumps',k-1)
    np.save(f'/root/f/a/{n}.npy',a.astype('f2'));print(n,w,h,a.reshape(-1,4).mean(0),np.percentile(a[...,:3],99));b=a[...,:3]*(2.5 if n=='meadow' else 1.3)+(1-a[...,3:])*np.array([.5,.3,.25]);Image.fromarray((np.clip(b,0,1)**(1/2.2)*255).astype('u1')).save(f'/tmp/{n}.png')
