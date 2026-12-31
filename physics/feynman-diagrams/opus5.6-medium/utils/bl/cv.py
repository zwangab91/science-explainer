import bpy,numpy as np,sys,os
for s,l in(('wide','base'),('wide','red'),('wide','green'),('close','base'),('close','red')):
    f=f'/root/film/bl/o/van_{s}_{l}.exr'
    p=f'/root/film/bl/o/pv_{s}_{l}.exr'
    f=f if os.path.exists(f) else p
    if not os.path.exists(f): f=f.replace('green','red')
    i=bpy.data.images.load(f);w,h=i.size;a=np.empty(w*h*4,'f4');i.pixels.foreach_get(a);np.save(f'/root/film/app/cache/van_{s}_{l}.npy',a.reshape(h,w,4).astype('f2'));print(f,w,h)
