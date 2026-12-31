import sys;sys.path.insert(0,'.')
import numpy as np;from exr import load;from PIL import Image
t=lambda x:(np.clip((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),0,1)**(1/2.2)*255).astype('u1')
P=lambda n:load(f'plates/{n}.exr')
Image.fromarray(np.concatenate([t(P('prism_amb')*.6+P('prism_lit')),t(P('burner_amb')*.6+P('burner_lit')*np.array([1,.5,.03]))],1)).save('p.png')
