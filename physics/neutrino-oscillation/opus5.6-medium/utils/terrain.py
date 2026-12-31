# wide real terrain around Japan (AWS terrarium tiles, Web Mercator)
import numpy as np,io,json,math,urllib.request as U
from concurrent.futures import ThreadPoolExecutor as Ex
from PIL import Image
from scipy.ndimage import median_filter
def px(lon,lat,z):
    n=256*2**z;s=math.sin(math.radians(lat));return (lon+180)/360*n,(.5-math.log((1+s)/(1-s))/(4*math.pi))*n
def tile(a):
    z,x,y=a
    for k in range(4):
        try:return a,np.asarray(Image.open(io.BytesIO(U.urlopen(f'https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{x}/{y}.png',timeout=30).read())).convert('RGB')).astype('f4')
        except Exception as e:err=e
    raise err
def get(name,z,lo0,lo1,la0,la1,step):
    x0,y0=map(int,px(lo0,la1,z));x1,y1=map(int,px(lo1,la0,z));T=[(z,x,y) for x in range(x0//256,x1//256+1) for y in range(y0//256,y1//256+1)]
    A=np.zeros(((y1//256-y0//256+1)*256,(x1//256-x0//256+1)*256),'f4')
    with Ex(12) as e:
        for (z_,x,y),t in e.map(tile,T):A[(y-y0//256)*256:(y-y0//256)*256+256,(x-x0//256)*256:(x-x0//256)*256+256]=t[...,0]*256+t[...,1]+t[...,2]/256-32768
    a=A[y0-y0//256*256:y1-y0//256*256,x0-x0//256*256:x1-x0//256*256];m=median_filter(a,5);bad=(abs(a-m)>900);a=np.where(bad,m,a)[::step,::step]
    a=np.clip(a,-60,3800);a.astype('<i2').tofile(f'app/tex/{name}.bin');n=256*2**z
    r=dict(nx=a.shape[1],ny=a.shape[0],x0=x0/n,y0=y0/n,x1=(x0+(a.shape[1]-1)*step)/n,y1=(y0+(a.shape[0]-1)*step)/n);print(name,len(T),r,bad.sum(),a.max());return r
R=dict(near=get('jp_near',8,128.5,147,30.5,42.2,2),far=get('jp_far',6,112,160,24,54,2))
# frame of the original inner map
jl,ja=140.606,36.445;kl,ka=137.3103,36.4258;J=px(jl,ja,0);K=px(kl,ka,0);du=(J[0]-K[0])/256/(.78675-.19827)
R['in']=dict(x0=J[0]/256-.78675*du,w=du,y0=J[1]/256-.49118*du*724/1019,h=du*724/1019);print(R['in'],(K[1]-J[1])/256/R['in']['h'],.49709-.49118)
json.dump(R,open('app/tex/jp.json','w'))
# check: inner map agrees with wide map
el=np.fromfile('app/tex/japan.bin','<f4').reshape(724,1019);n=np.fromfile('app/tex/jp_near.bin','<i2').reshape(R['near']['ny'],R['near']['nx'])
from scipy.ndimage import map_coordinates as mc
yy,xx=np.mgrid[20:700:8,20:1000:8];I=R['in'];N=R['near'];gx=I['x0']+xx/1018*I['w'];gy=I['y0']+yy/723*I['h']
for d in(-3,-1,0,1,3):
    p=mc(n.astype(float),[(gy-N['y0'])/(N['y1']-N['y0'])*(N['ny']-1),(gx-N['x0'])/(N['x1']-N['x0'])*(N['nx']-1)+d],order=1);q=np.clip(el[yy,xx],-60,3800);print(d,np.corrcoef(p.ravel(),q.ravel())[0,1])
for s in('near','far'):
    a=np.fromfile(f'app/tex/jp_{s}.bin','<i2').reshape(R[s]['ny'],R[s]['nx']);Image.fromarray(np.where(a>0,(90+a/16).clip(0,255),0).astype('u1')).resize((700,int(700*a.shape[0]/a.shape[1]))).save(f'{s}.png')
