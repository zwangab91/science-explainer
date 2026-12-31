# Ground heights around Mount Washington, 24 km square: python dem.py  Writes data/dem2k.bin
import numpy as np,urllib.request,io,math,concurrent.futures as cf
from PIL import Image
from scipy.ndimage import map_coordinates
lat,lon=44.2706,-71.3033;Z=13;n=2**Z
xt=(lon+180)/360*n;yt=(1-math.asinh(math.tan(math.radians(lat)))/math.pi)/2*n
x0,y0=int(xt)-5,int(yt)-5;N=11
def g(a):
    x,y=a;d=urllib.request.urlopen(f'https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{Z}/{x}/{y}.png').read()
    im=np.asarray(Image.open(io.BytesIO(d)).convert('RGB')).astype(float);return a,im[...,0]*256+im[...,1]+im[...,2]/256-32768
A=np.zeros((256*N,256*N))
with cf.ThreadPoolExecutor(24) as e:
    for (x,y),im in e.map(g,[(x,y) for x in range(x0,x0+N) for y in range(y0,y0+N)]):A[(y-y0)*256:(y-y0+1)*256,(x-x0)*256:(x-x0+1)*256]=im
mpp=156543.034*math.cos(math.radians(lat))/n
px,py=(xt-x0)*256,(yt-y0)*256
i=np.unravel_index(A[int(py)-20:int(py)+20,int(px)-20:int(px)+20].argmax(),(40,40));py,px=int(py)-20+i[0],int(px)-20+i[1]
print('mpp',mpp,'summit',A[py,px],'range',A.min(),A.max())
S=2048;half=12000;u=np.linspace(-half,half,S)/mpp
X,Y=np.meshgrid(px+u,py+u);H=map_coordinates(A,[Y,X],order=1,mode='nearest')
H.astype('<f4').tofile('data/dem2k.bin');print(H.shape,H.max(),H[1024,1024],H.min())
