import math,io,subprocess,numpy as np,os
from PIL import Image
from concurrent.futures import ThreadPoolExecutor
Z=11;n=2**Z;X=lambda lo:(lo+180)/360*n;Y=lambda la:(1-math.asinh(math.tan(math.radians(la)))/math.pi)/2*n
W,E,S,N=-18.1,-16.05,27.95,28.9
x0,x1,y0,y1=int(X(W)),int(X(E)),int(Y(N)),int(Y(S))
os.makedirs('dem',exist_ok=True)
def g(p):
    f=f'dem/{p[0]}_{p[1]}.png'
    if not os.path.exists(f): subprocess.run(['curl','-sSf','-o',f,f'https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{Z}/{p[0]}/{p[1]}.png'],check=True)
    a=np.asarray(Image.open(f).convert('RGB'),float);return p,a[...,0]*256+a[...,1]+a[...,2]/256-32768
ps=[(x,y) for x in range(x0,x1+1) for y in range(y0,y1+1)];M=np.zeros(((y1-y0+1)*256,(x1-x0+1)*256))
with ThreadPoolExecutor(12) as ex:
    for (x,y),a in ex.map(g,ps): M[(y-y0)*256:(y-y0+1)*256,(x-x0)*256:(x-x0+1)*256]=a
M=M[:M.shape[0]//2*2,:M.shape[1]//2*2];M=(M[::2,::2]+M[1::2,::2]+M[::2,1::2]+M[1::2,1::2])/4
la0=28.5;kx=111.32*math.cos(math.radians(la0));h,w=M.shape
lon=((np.arange(w)*2+1)/256+x0)/n*360-180;lat=np.degrees(np.arctan(np.sinh(math.pi*(1-2*((np.arange(h)*2+1)/256+y0)/n))))
np.clip(M,-200,4000).astype('<i2').tofile('web/dem.bin')
P=lambda lo,la:((lo+17.2)*kx,-(la-la0)*111.0)
import json
i=lambda lo,la:M[np.argmin(abs(lat-la)),np.argmin(abs(lon-lo))]
a,b=(-17.8850,28.7572),(-16.5117,28.3009)
json.dump(dict(w=w,h=h,x=((lon+17.2)*kx).round(4).tolist(),z=(-(lat-la0)*111.0).round(4).tolist(),a=[*P(*a),2.36],b=[*P(*b),2.39]),open('web/dem.json','w'))
print(w,h,M.max(),i(*a),i(*b),'distance km',math.dist(P(*a),P(*b)))
