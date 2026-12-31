import numpy as np,sys;from PIL import Image
p=np.load(sys.argv[1]);n=abs(p)[60:120,400:600].mean();a=np.clip(p.real/abs(p[200:]).max()*.5*2+.5,0,1);b=np.clip(abs(p)**2/ (abs(p[300:])**2).max()*2,0,1)
Image.fromarray((np.hstack([a,b])[::-1]*255).astype('u1')).save(sys.argv[2])
