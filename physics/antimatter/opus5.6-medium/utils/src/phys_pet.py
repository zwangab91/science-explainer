# PET simulation: sample annihilation points from an activity map, random line directions, bin the lines, filtered back-projection
import numpy as np
from scipy.ndimage import gaussian_filter
from skimage.transform import iradon
rg=np.random.default_rng(7);N=256;y,x=np.mgrid[-1:1:N*1j,-1:1:N*1j]
r=np.hypot(x/.68,y/.86)
from numpy import sin,cos,pi
n=gaussian_filter(rg.standard_normal((N,N)),5);n/=n.std()
def mir(a): return .75*a+.45*a[:,::-1]
n=mir(n);out=r<1
d=(1-r)  # depth from the surface
fold=np.sin(28*np.arctan2(y/.86,abs(x)/.68)+3*n)*.045+.10
cort=(d<fold+.09)&out
a=np.where(out,.22,0);a=np.where(cort,1.,a)
sul=(np.sin(28*np.arctan2(y/.86,abs(x)/.68)+3*n)>.72)&(d<.13);a=np.where(sul&out,.25,a)
fis=(abs(x)<.022+.01*n*.3)&(abs(y)>.32)&out;a=np.where(fis,.1,a);a=np.where((abs(abs(x)-.03)<.055)&(abs(y)>.34)&out&~fis&(d>.05),.85,a)
for s in(-1,1):
    a=np.where(((x-s*.17)/.075)**2+((y-.12)/.11)**2<1,1.0,a);a=np.where(((x-s*.26)/.06)**2+((y+.06)/.20)**2<1,1.05,a);a=np.where(((x-s*.09)/.05)**2+((y+.10-.0*s)/.20)**2<1,.04,a)
ins=1.*(np.abs(np.hypot((abs(x)-.42)/.8,(y-.02))-.17)<.035)*(abs(x)<.52);a=np.maximum(a,.9*ins*out)
tum=np.exp(-(((x-.36)/.060)**2+((y+.36)/.070)**2)**1.5);a=np.maximum(a,2.3*tum)
a=gaussian_filter(a,2.0)*(r<1.05)
cdf=np.cumsum(a);cdf/=cdf[-1]
def ev(M):
    i=np.searchsorted(cdf,rg.random(M));px=x.ravel()[i]+rg.uniform(-1,1,M)/N;py=y.ravel()[i]+rg.uniform(-1,1,M)/N;return px,py,rg.uniform(0,pi,M)
NA=180;th=np.arange(NA)*180./NA
S=np.zeros((N,NA));im=[];tot=0;lv=[3000,30000,300000,3000000]
for L in lv:
    px,py,ph=ev(L-tot);tot=L
    # iradon convention: s = x cos th - y' sin th with y' down -> use its own forward geometry
    s=px*cos(ph)-py*sin(ph);H,_,_=np.histogram2d(s,ph,bins=[N,NA],range=[[-1,1],[0,pi]]);S+=H
    sig={3000:3.2,30000:2.2,300000:1.4,3000000:.8}[L]
    q=iradon(gaussian_filter(S,(sig,0)),theta=th+.5*180/NA,filter_name='hann',circle=True);q=gaussian_filter(q,sig*.6);im.append(np.clip(q/np.percentile(q,99.7),0,1.4))
im=np.array(im);print('corr with truth',[round(np.corrcoef(i[r<1],a[r<1])[0,1],3) for i in im],'flipped',round(np.corrcoef(im[-1][::-1][r<1],a[r<1])[0,1],3))
px,py,ph=ev(1500);np.savez('cache/pet.npz',im=im.astype('f4'),a=a,px=px,py=py,ph=ph)
from PIL import Image
Image.fromarray((np.concatenate([a/a.max(),*[i/1.4 for i in im]],1)*255).clip(0,255).astype('u1')).save('cache/pet.png')
