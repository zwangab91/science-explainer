import numpy as np,sys
from PIL import Image
from scipy.ndimage import map_coordinates,gaussian_filter
tag,al,be,ga,T=sys.argv[1],*map(float,sys.argv[2:5]),int(sys.argv[5])
R=int(sys.argv[6]) if len(sys.argv)>6 else 190;n=2*R+1
q,r=np.meshgrid(np.arange(-R,R+1),np.arange(-R,R+1),indexing='ij'); H=np.maximum(np.maximum(abs(q),abs(r)),abs(q+r))
ins=H<R
s=np.full((n,n),be,np.float32); s[R,R]=1; ft=np.full((n,n),1e9,np.float32)
D=[(1,0),(-1,0),(0,1),(0,-1),(1,-1),(-1,1)]
def nb(a):
    o=np.zeros_like(a)
    for d in D: o+=np.roll(a,d,(0,1))
    return o
for t in range(T):
    ice=s>=1; ft[ice&(ft>1e8)]=t
    rec=ice|(nb(ice.astype(np.float32))>0)
    u=np.where(rec,0,s); u[~ins]=be
    s=np.where(rec,s+ga,0)+u+al/2*(nb(u)/6-u); s[~ins]=be
    if t%50==0 and (H[ice].max()>R*.86): break
ice=s>=1; print(tag,t,ice.sum(),H[ice].max(),s[ice].max())
# sample to square
N=1536; ext=R*.95; y,x=np.mgrid[0:N,0:N]; x=(x-N/2+.5)/(N/2)*ext; y=(y-N/2+.5)/(N/2)*ext
rr=y/(np.sqrt(3)/2); qq=x-rr/2
h=np.where(ice,s,0); h=np.minimum(h,np.percentile(s[ice],99.5)); h/=h.max()
f=lambda a,o=1: map_coordinates(a,[qq+R,rr+R],order=o,mode='nearest')
m=gaussian_filter(f(ice.astype(np.float32)),1.6); hh=gaussian_filter(f(h.astype(np.float32)),1.4)
F=f(np.where(ice,ft,t*1.05)/(t*1.05)); F=gaussian_filter(F,1)
from scipy.ndimage import distance_transform_edt as edt
dt=np.sqrt(np.clip(edt(m>.5)/26,0,1)); hh=gaussian_filter(.6*dt+.4*np.sqrt(hh),1.2)
im=np.stack([m,hh,F],-1); Image.fromarray((np.clip(im,0,1)*255).astype(np.uint8)).save(f'assets/flake_{tag}.png')
