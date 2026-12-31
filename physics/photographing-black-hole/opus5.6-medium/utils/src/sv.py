import numpy as np,sys
from PIL import Image
A=[]
for f in sys.argv[2:]:
    a=(np.fromfile(f,'u2')[:540*960*3].reshape(540,960,3)/65535.)**2*6
    x=a*.9;y=np.clip(x*(2.51*x+.03)/(x*(2.43*x+.59)+.14),0,1)**(1/2.2);A.append((y*255).astype('u1'))
Image.fromarray(np.vstack([np.hstack(A[:2]),np.hstack(A[2:4])]) if len(A)>2 else np.hstack(A)).save(sys.argv[1])
