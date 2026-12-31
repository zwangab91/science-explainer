import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter as G
import glob,json
S={}
for f in glob.glob('lm/lm_*.npy'):
    k=f.split('/')[-1][3:-4];a=np.load(f);l=a.mean(2);m=(l>0).astype(float);w=G(m,1.3)+1e-6;b=np.stack([G(a[...,c]*m,1.3)/w for c in range(3)],2);s=np.percentile(b,99.7);S[k]=float(s)
    Image.fromarray((np.clip(b/s,0,1)**(1/2.2)*255).astype(np.uint8)[::-1]).save(f'web/m/{k}.png')
json.dump(S,open('web/m/lm.json','w'));print(S)
