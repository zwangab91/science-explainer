import numpy as np
from PIL import Image
xs=range(2111,2125);ys=range(1446,1459)
a=np.zeros((13*256,14*256),'f4')
for i,x in enumerate(xs):
    for j,y in enumerate(ys):
        p=np.asarray(Image.open(f'../terr/{x}_{y}.png').convert('RGB'),'f4');a[j*256:j*256+256,i*256:i*256+256]=p[...,0]*256+p[...,1]+p[...,2]/256-32768
a=a.reshape(13*128,2,14*128,2).mean((1,3))
mpp=156543.03*np.cos(np.radians(46.27))/2**12*2
def px(lat,lon):
    n=2**12*128;return (lon+180)/360*n-2111*128,(1-np.arcsinh(np.tan(np.radians(lat)))/np.pi)/2*n-1446*128
c=px(46.2727,6.0660);print(a.shape,mpp,'centre px',c,'elev',a[int(c[1]),int(c[0])],'min/max',a.min(),a.max(),'geneva',px(46.2044,6.1432))
np.savez('cache/terr.npz',h=a,mpp=mpp,c=np.array(c))
Image.fromarray(np.clip((a-300)/14,0,255).astype('u1')).resize((896,832)).save('/tmp/t.png')
