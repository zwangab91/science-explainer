# The cloud picture of three-globe is transparent white. The film needs plain grey: brightness times opacity.
import sys,numpy as np
from PIL import Image
a=np.array(Image.open(sys.argv[1]).convert('RGBA')).astype(float);l=a[...,0]*a[...,3]/255
Image.fromarray(l.clip(0,255).astype('uint8')).convert('RGB').save(sys.argv[2],'PNG')
