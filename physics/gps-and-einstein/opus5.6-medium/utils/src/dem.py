# real relief around New York from AWS terrain tiles (terrarium), web-mercator crop centred on Times Square
import numpy as np,math,io,urllib.request as u
from PIL import Image
from concurrent.futures import ThreadPoolExecutor as X
z=11;lat,lon=40.758,-73.9855;n=2**z
fx=(lon+180)/360*n;fy=(1-math.asinh(math.tan(math.radians(lat)))/math.pi)/2*n
R=4;x0,y0=int(fx)-R,int(fy)-R;K=2*R+1
def g(p):
    return p,np.asarray(Image.open(io.BytesIO(u.urlopen(f'https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{x0+p[0]}/{y0+p[1]}.png',timeout=30).read())).convert('RGB'),float)
A=np.zeros((K*256,K*256,3))
with X(8) as e:
    for (i,j),t in e.map(g,[(i,j) for i in range(K) for j in range(K)]):A[j*256:j*256+256,i*256:i*256+256]=t
H=A[...,0]*256+A[...,1]+A[...,2]/256-32768
m=40075016.7*math.cos(math.radians(lat))/n/256   # metres per pixel
cx,cy=(fx-x0)*256,(fy-y0)*256;h=1000
H=H[int(cy)-h:int(cy)+h,int(cx)-h:int(cx)+h];print(H.shape,H.min(),H.max(),'m/px',m,'width km',2*h*m/1e3)
from scipy.ndimage import gaussian_filter as G,distance_transform_edt as D
from scipy.ndimage import label
W=H<=.6;lb,k=label(~W);sz=np.bincount(lb.ravel());W|=(sz[lb]<1500)&~W;lb,k=label(W);sz=np.bincount(lb.ravel());W&=~(sz[lb]<60)
H=np.where(W,np.minimum(H,0),np.maximum(H,.7));H=np.maximum(H,-1);sea=G(W.astype(float),.8);gy,gx=np.gradient(G(H,.7)*5,m);nz=1/np.sqrt(gx**2+gy**2+1);sh=np.clip((-gx*.6+-gy*.6*1+.75)*nz,0,1.6)
land=np.stack([.050+.060*sh,.070+.080*sh,.105+.115*sh],-1);d=D(H<=.6);wat=np.stack([0*d+.008,.020+.03*np.exp(-d/14),.045+.055*np.exp(-d/14)],-1)
c=land*(1-sea[...,None])+wat*sea[...,None];ni=np.asarray(Image.open('web/tex/earth-night.jpg').convert('L'),float)/255
from scipy.ndimage import map_coordinates as MC
yy,xx=np.mgrid[0:2*h,0:2*h];LON=lon+(xx-h)*m/111320/math.cos(math.radians(lat));LAT=lat-(yy-h)*m/111000
q=MC(ni,[(90-LAT)/180*2048-.5,(LON+180)/360*4096-.5],order=3).clip(0,1);q=q**1.6*(1-sea);rng=np.random.default_rng(4)
warm=np.array([1.,.62,.28]);pt=(rng.random(q.shape)<q*.10)*rng.exponential(1,q.shape);c+=warm*(q*.05+G(pt,.75)*1.0+G(pt,4)*.8)[...,None]
ed=np.exp(-((sea-.5)/.28)**2)[...,None];c+=ed*np.array([.05,.16,.22])
Image.fromarray((np.clip(c,0,1)**(1/2.2)*255).astype('uint8')).save('web/tex/ny.jpg',quality=94)
import json;json.dump(dict(km=2*h*m/1e3),open('web/ny.json','w'))
