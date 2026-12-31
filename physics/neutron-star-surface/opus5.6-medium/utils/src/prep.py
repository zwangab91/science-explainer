import os;R0=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
import numpy as np,csv,math
from PIL import Image
from scipy import ndimage as nd
Image.MAX_IMAGE_PIXELS=None
im=Image.open(R0+'inputs/eso0932a.jpg').convert('RGB')
a=(np.asarray(im,np.float32)/255);
b=np.stack([nd.percentile_filter(a[...,c],35,size=7,mode='wrap') for c in range(3)],-1)
# two planets were in the photograph; replace each by its surroundings
yy,xx=np.mgrid[0:a.shape[0],0:a.shape[1]]
for px,py in((2775,1775),(1850,2470)):
    sl=(slice(py-90,py+90),slice(px-90,px+90));sub=b[sl];q=np.hypot(yy[sl]-py,xx[sl]-px);oy,ox=np.unravel_index(np.argmax(nd.gaussian_filter(sub.sum(-1),3)*(q<60)),q.shape);q=np.hypot(yy[sl]-yy[sl][oy,ox],xx[sl]-xx[sl][oy,ox]);R=34
    m=np.clip((R+6-q)/8,0,1)[...,None];b[sl]=sub*(1-m)+np.median(sub[(q>R)&(q<R+14)],0)*m;print('planet at',px-90+ox,py-90+oy)
b=np.stack([nd.gaussian_filter(b[...,c],1.1,mode='wrap') for c in range(3)],-1)
g=nd.gaussian_filter(b.mean(-1),1.0,mode='wrap')[...,None];g=np.maximum(g-.004,0)**1.75;w=np.clip(g/np.percentile(g,99.7),0,1);b=g*(np.array([.80,.92,1.12],np.float32)*(1-w)+np.array([1.15,1.0,.80],np.float32)*w)
b/=np.percentile(g,99.8)
b=np.asarray(nd.zoom(b,(2048/3000,4096/6000,1),order=1));np.save(R0+'work/assets/mw.npy',b.astype(np.float32))

# stars
M=np.array([[-0.0548755604,-0.8734370902,-0.4838350155],[0.4941094279,-0.4448296300,0.7469822445],[-0.8676661490,-0.1980763734,0.4559837762]])
S=[]
for r in csv.DictReader(open(R0+'inputs/hygdata_v41.csv')):
    if r['proper']=='Sol':continue
    m=float(r['mag']); 
    if m>9.6: continue
    ra=float(r['rarad']);de=float(r['decrad']);v=M@np.array([math.cos(de)*math.cos(ra),math.cos(de)*math.sin(ra),math.sin(de)])
    try:bv=float(r['ci'])
    except:bv=.6
    bv=min(max(bv,-.35),1.9);T=4600*(1/(.92*bv+1.7)+1/(.92*bv+.62))
    S.append([*v,10**(-.4*m*.82),T])
np.save(R0+'work/assets/stars.npy',np.array(S));print(len(S))
# blackbody -> linear sRGB, Y normalised so BB(6500)=1 luminance
l=np.arange(380,781,5.)
G=lambda x,m,a,b:np.exp(-.5*((x-m)*np.where(x<m,a,b))**2)
X=.362*G(l,442,.0624,.0374)+1.056*G(l,599.8,.0264,.0323)-.065*G(l,501.1,.049,.0382)
Y=.821*G(l,568.8,.0213,.0247)+.286*G(l,530.9,.0613,.0322)
Z=1.217*G(l,437,.0845,.0278)+.681*G(l,459,.0385,.0725)
T=np.exp(np.linspace(np.log(200),np.log(2e7),2048))[:,None]
B=1/(l/550)**5/np.expm1(1.4388e7/(l*T)); B/=(1/(l/550)**5/np.expm1(1.4388e7/(l*6500)))[34]
xyz=np.stack([(B*c).sum(1) for c in (X,Y,Z)],1); R=np.array([[3.2406,-1.5372,-.4986],[-.9689,1.8758,.0415],[.0557,-.204,1.057]])
rgb=xyz@R.T; i=np.argmin(abs(T[:,0]-6500)); rgb/=xyz[i,1]
rgb=np.maximum(rgb,xyz[:,1:2]/xyz[i,1]*.02); np.save(R0+'work/assets/bb.npy',rgb.astype(np.float32))
# STARNORM: catalogue V magnitude is the flux at g=1, so divide out the unshifted blackbody luminance
st=np.load(R0+'work/assets/stars.npy');lum=rgb@np.array([.2126,.7152,.0722]);st[:,3]*=np.interp(np.log(6500),np.log(T[:,0]),lum)/np.interp(np.log(st[:,4]),np.log(T[:,0]),lum);np.save(R0+'work/assets/stars.npy',st)
