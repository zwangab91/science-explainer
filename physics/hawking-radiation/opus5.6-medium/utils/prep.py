import numpy as np,csv,math
from PIL import Image
from scipy import ndimage as nd
Image.MAX_IMAGE_PIXELS=None
im=Image.open('/home/user/hr/dl/mw1.jpg').convert('RGB').resize((4096,2048),Image.BOX)
a=(np.asarray(im,np.float32)/255);
b=np.stack([nd.percentile_filter(a[...,c],40,size=7,mode='wrap') for c in range(3)],-1)
b=np.stack([nd.gaussian_filter(b[...,c],1.2,mode='wrap') for c in range(3)],-1)
g=nd.gaussian_filter(b.mean(-1),1.5,mode='wrap')[...,None];g=np.maximum(g-.004,0)**1.25;w=np.clip(g/np.percentile(g,99.7),0,1);b=g*(np.array([.80,.92,1.12],np.float32)*(1-w)+np.array([1.15,1.0,.80],np.float32)*w)
b/=np.percentile(g,99.8)
np.save('/home/user/hr/assets/mw.npy',b.astype(np.float32))
np.save('/home/user/hr/assets/mwl.npy',np.asarray(b[::1].reshape(128,16,256,16,3).mean((1,3)),np.float32))
# stars
M=np.array([[-0.0548755604,-0.8734370902,-0.4838350155],[0.4941094279,-0.4448296300,0.7469822445],[-0.8676661490,-0.1980763734,0.4559837762]])
S=[]
for r in csv.DictReader(open('/home/user/hr/dl/hyg.csv')):
    if r['proper']=='Sol':continue
    m=float(r['mag']); 
    if m>9.2: continue
    ra=float(r['rarad']);de=float(r['decrad']);v=M@np.array([math.cos(de)*math.cos(ra),math.cos(de)*math.sin(ra),math.sin(de)])
    try:bv=float(r['ci'])
    except:bv=.6
    bv=min(max(bv,-.35),1.9);T=4600*(1/(.92*bv+1.7)+1/(.92*bv+.62))
    S.append([*v,10**(-.4*m*.82),T])
np.save('/home/user/hr/assets/stars.npy',np.array(S));print(len(S))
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
rgb=np.maximum(rgb,xyz[:,1:2]/xyz[i,1]*.02); np.save('/home/user/hr/assets/bb.npy',rgb.astype(np.float32))
# disc noise, stretched along phi, periodic
rng=np.random.default_rng(4);H,W=1024,2048;d=np.zeros((H,W))
for amp,sy,sx in [(1,60,190),(1,22,120),(.9,9,90),(.75,4,60),(.5,1.8,34)]:
    n=nd.gaussian_filter(rng.standard_normal((H,W)),(sy,sx),mode='wrap');
    # shear into trailing spiral
    n=np.stack([np.roll(n[y],int(y*.55)) for y in range(H)]);d+=amp*n/n.std()
d/=d.std();d=.5+d*.2;np.save('/home/user/hr/assets/disc.npy',np.clip(d,0,1.2).astype(np.float32))

# STARNORM: catalogue V magnitude is the flux at g=1, so divide out the unshifted blackbody luminance
st=np.load('/home/user/hr/assets/stars.npy');lum=rgb@np.array([.2126,.7152,.0722]);st[:,3]*=np.interp(np.log(6500),np.log(T[:,0]),lum)/np.interp(np.log(st[:,4]),np.log(T[:,0]),lum);np.save('/home/user/hr/assets/stars.npy',st)
