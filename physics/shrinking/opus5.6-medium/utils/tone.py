import os;os.environ['OPENCV_IO_ENABLE_OPENEXR']='1'
import sys,numpy as np,bpy
from PIL import Image
def exr(p):
    b=bpy.data.images.load(os.path.abspath(p));b.colorspace_settings.name='Non-Color';w,h=b.size;a=np.empty(w*h*4,'f4');b.pixels.foreach_get(a);return a.reshape(h,w,4)
if __name__=='__main__':
    L=[]
    for q in sys.argv[2:]:
        c=exr(q+'A.exr')[...,:3]+.8*exr(q+'B.exr')[...,:3];c=c*(2.51*c+.03)/(c*(2.43*c+.59)+.14);L.append((np.clip(c,0,1)**(1/2.2)*255).astype('u1')[::-1])
    n=2;L+= [L[0]*0]*(-len(L)%n);Image.fromarray(np.concatenate([np.concatenate(L[i:i+n],1) for i in range(0,len(L),n)])).save(sys.argv[1])
