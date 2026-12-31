# central map of Japan: a crop of the AWS terrarium tiles at zoom 8, heights in metres -> app/tex/japan.bin
import io,numpy as np,urllib.request as U
from concurrent.futures import ThreadPoolExecutor as Ex
from PIL import Image
X,Y,NX,NY=57562,25279,1019,724
def tile(a):
    t=np.asarray(Image.open(io.BytesIO(U.urlopen('https://s3.amazonaws.com/elevation-tiles-prod/terrarium/8/%d/%d.png'%a,timeout=30).read())).convert('RGB')).astype('f8');return a,t[...,0]*256+t[...,1]+t[...,2]/256-32768
x0,y0=X//256,Y//256;nx,ny=(X+NX-1)//256-x0+1,(Y+NY-1)//256-y0+1;A=np.zeros((ny*256,nx*256))
with Ex(12) as e:
    for (x,y),t in e.map(tile,[(x,y) for x in range(x0,x0+nx) for y in range(y0,y0+ny)]):A[(y-y0)*256:(y-y0+1)*256,(x-x0)*256:(x-x0+1)*256]=t
A[Y-y0*256:Y-y0*256+NY,X-x0*256:X-x0*256+NX].astype('<f4').tofile('app/tex/japan.bin')
