import sys,os,bpy,numpy as np
from PIL import Image
def exr(f):
    i=bpy.data.images.load(os.path.abspath(f));w,h=i.size;a=np.empty(w*h*4,'f4');i.pixels.foreach_get(a);return a.reshape(h,w,4)[::-1,:,:3]
a=sum(exr(f) for f in sys.argv[2:]);x=a*.9;x=np.clip(x*(2.51*x+.03)/(x*(2.43*x+.59)+.14),0,1)**(1/2.2);Image.fromarray((x*255).astype('u1')).save(sys.argv[1])
