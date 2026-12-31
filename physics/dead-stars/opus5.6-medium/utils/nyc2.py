import rasterio,numpy as np,re,requests,os
from rasterio.windows import from_bounds
from PIL import Image
from concurrent.futures import ThreadPoolExecutor as TP
os.environ.update(AWS_NO_SIGN_REQUEST='YES',GDAL_DISABLE_READDIR_ON_OPEN='EMPTY_DIR')
B='https://sentinel-cogs.s3.us-west-2.amazonaws.com/';E0,N0=585000,4511000;H=48000
def g(q):
    z,d=q;r=requests.get(B+f'?list-type=2&prefix=sentinel-s2-l2a-cogs/18/T/{z}/2024/10/&delimiter=/').text
    k=[x for x in re.findall(r'<Prefix>(sentinel[^<]*_L2A/)</Prefix>',r) if d in x];print(z,k)
    if not k:return None
    with rasterio.open(B+k[0]+'TCI.tif') as f: return f.read(window=from_bounds(E0-H,N0-H,E0+H,N0+H,f.transform),boundless=True,out_shape=(3,4800,4800),fill_value=0)
with TP(4) as t: R=list(t.map(g,[(z,'20241011') for z in('WL','WK','XL','XK')]))
o=np.zeros((3,4800,4800),'u1')
for r in R:
    if r is not None: o=np.where(o.max(0)>0,o,r)
im=Image.fromarray(o.transpose(1,2,0));im.save('assets/nyc.png');im.resize((900,900)).save('t_nyc.jpg')
