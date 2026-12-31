import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter as gf
P='/root/plates/';b=np.asarray(Image.open(P+'both.png').convert('RGB'),float);t=np.asarray(Image.open(P+'table.png').convert('RGB'),float);m=np.asarray(Image.open(P+'cut.png').resize((1920,1080)).getchannel('A'),float)/255
lin=lambda x:x
q=np.clip((gf(b,(1.5,1.5,0))+3)/(gf(t,(1.5,1.5,0))+3),0,1.0)
w=(m<.02).astype(float);  # keep only pixels free of apple, fill the rest from around
f=q.copy();acc=np.zeros_like(q);ws=np.zeros(m.shape)
for s in(4,12,30,70):
    a=gf(q*w[...,None],(s,s,0));c=gf(w,s);k=(c>.02)&(ws==0);acc[k]=(a/np.maximum(c,1e-6)[...,None])[k];ws[k]=1
f[w==0]=acc[w==0];f[:470]=1  # nothing falls on the far wall
yy=np.clip((np.arange(1080)-470)/60,0,1)[:,None,None];f=1-(1-f)*yy
print(f.min(),f.mean());Image.fromarray((f*255).astype('uint8')).save('/home/user/h/pl/ratio.jpg',quality=96)
