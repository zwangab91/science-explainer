import rasterio,numpy as np,re,requests,os
from rasterio.windows import from_bounds
from PIL import Image
from scipy import ndimage as nd
from concurrent.futures import ThreadPoolExecutor as TP
os.environ.update(AWS_NO_SIGN_REQUEST='YES',GDAL_DISABLE_READDIR_ON_OPEN='EMPTY_DIR')
B='https://sentinel-cogs.s3.us-west-2.amazonaws.com/';E0,N0=585000,4511000;H=48000
a=np.asarray(Image.open('assets/nyc.png')).astype('f4')
def g(q):
    z,y,m,d=q;r=requests.get(B+f'?list-type=2&prefix=sentinel-s2-l2a-cogs/18/T/{z}/{y}/{m}/&delimiter=/').text
    k=[x for x in re.findall(r'<Prefix>(sentinel[^<]*_L2A/)</Prefix>',r) if d in x]
    if not k:print('none',q);return None
    with rasterio.open(B+k[0]+'TCI.tif') as f: return f.read(window=from_bounds(E0-H,N0-H,E0+H,N0+H,f.transform),boundless=True,out_shape=(3,4800,4800),fill_value=0)
with TP(4) as t: R=list(t.map(g,[(z,2024,10,'20241018') for z in('XL','XK','WL','WK')]))
o=np.zeros((3,4800,4800),'u1')
for r in R:
    if r is not None:o=np.where(o.max(0)>0,o,r)
o=o.transpose(1,2,0).astype('f4');va=a.max(-1)>0;vb=o.max(-1)>0;m=va&vb;print('cover',va.mean(),vb.mean(),(va|vb).mean())
for c in range(3):
    q=[2,25,50,75,98];o[...,c]=np.interp(o[...,c],np.percentile(o[m][:,c],q),np.percentile(a[m][:,c],q))
d=nd.distance_transform_edt(nd.binary_erosion(va,iterations=4)[::4,::4]);w=np.clip(np.kron(d,np.ones((4,4)))/60,0,1)[...,None]
w=np.where(vb[...,None],w,1);r=a*w+o*(1-w)
im=Image.fromarray(np.clip(r,0,255).astype('u1'));im=im.resize((4096,4096),3);im.save('assets/nycf.png');im.resize((700,700)).save('t_nyc.jpg')
