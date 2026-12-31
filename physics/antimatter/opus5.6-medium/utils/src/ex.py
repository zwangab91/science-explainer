import sys,numpy as np
from PIL import Image
import bpy
def exr(f):
    i=bpy.data.images.load(f,check_existing=False);w,h=i.size;a=np.empty(w*h*4,'f4');i.pixels.foreach_get(a);bpy.data.images.remove(i);return a.reshape(h,w,4)[::-1,:,:3]
def aces(x): return np.clip((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),0,1)
if __name__=='__main__':
    import os
    for f in sys.argv[1:]:
        a=exr(os.path.abspath(f));print(f,a.mean(),np.percentile(a,99));Image.fromarray((aces(a*.9)**(1/2.2)*255).astype('u1')).resize((960,540)).save(f.replace('.exr','.jpg'))
