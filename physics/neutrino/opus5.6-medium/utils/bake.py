# bake sunset lighting on the real DEM: colour texture + 512 height mesh + profiles
import numpy as np,json
from PIL import Image
from scipy.ndimage import gaussian_filter,zoom
S=2048;H=np.fromfile('/root/w/data/dem2k.bin','<f4').reshape(S,S).astype(float);d=24000/(S-1)
gy,gx=np.gradient(H,d);nz=1/np.sqrt(1+gx**2+gy**2);N=np.stack([-gx*nz,-gy*nz,nz]) # x east, y south
az=np.radians(215);el=np.radians(38);L=np.array([np.sin(az)*np.cos(el),-np.cos(az)*np.cos(el),np.sin(el)]) # sun WSW
dif=np.clip((N*L[:,None,None]).sum(0),0,1)
# shadow: march toward sun
hx,hy=L[0]/np.cos(el),L[1]/np.cos(el);sh=np.full((S,S),9.)
yy,xx=np.mgrid[0:S,0:S]
for k in list(range(2,40,2))+list(range(40,420,8)):
    x=np.clip((xx+hx*k).astype(int),0,S-1);y=np.clip((yy+hy*k).astype(int),0,S-1)
    sh=np.minimum(sh,(k*d*np.tan(el)-(H[y,x]-H))/(k*d*.03+4))
sh=np.clip(sh*.5+.5,0,1)
ao=np.clip(.75+(H-gaussian_filter(H,18))/220,.35,1.15)*np.clip(.8+(H-gaussian_filter(H,70))/900,.5,1.2)
r=np.random.default_rng(1)
def nn(s):
    a=gaussian_filter(r.standard_normal((S,S)),s,mode='wrap');return a/a.std()
n1,n2,n3=nn(1.1),nn(6),nn(30)
sst=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
slope=1-nz
forest=np.stack([.045+.014*n1,.085+.02*n1,.028+.008*n1],-1)
hard=np.stack([.10+.02*n1,.072+.015*n1,.05+.01*n1],-1)
rock=np.stack([.20+.035*n1,.185+.032*n1,.18+.03*n1],-1);snow=np.array([.86,.89,.95])+.02*n1[...,None]
mix=lambda a,b,k:a*(1-k[...,None])+b*k[...,None]
C=mix(forest,hard,sst(.2,1.4,n2*.5+n3*.7-(H-500)/500)*.7)
C=mix(C,rock,sst(1150,1450,H+n2*50+n3*40))
C=mix(C,snow,sst(1350,1800,H+n2*70+n3*60)*(1-sst(.13,.30,slope+n1*.012))*.9)
sun=np.array([1.0,.92,.80])*2.6;sky=np.array([.42,.55,.80])*.6
img=np.clip(C,0,1)*(dif*sh)[...,None]*sun+np.clip(C,0,1)*(ao*(.55+.45*nz))[...,None]*sky
img=1-np.exp(-img*1.15);img=np.clip(img,0,1)**(1/2.2)
Image.fromarray((img*255).astype('u1')).save('/root/w/data/terrain.jpg',quality=93)
M=513;h=zoom(gaussian_filter(H,1.2),M/S,order=1);h.astype('<f4').tofile('/root/w/data/h513.bin')
# ridge profiles seen from the south, one max-profile per depth band
P=[]
c=S//2
for a,b in[(c-500,c-330),(c-330,c-150),(c-60,c+40),(c+150,c+330),(c+480,c+700)]:
    p=gaussian_filter(H[a:b].max(0),1.);P.append([round(float(v),1) for v in p[::4]])
print([max(p) for p in P]);json.dump(P,open('/root/w/data/ridges.json','w'))
Image.fromarray((img[::2,::2]*255).astype('u1')).save('/root/w/out/bake.jpg')
