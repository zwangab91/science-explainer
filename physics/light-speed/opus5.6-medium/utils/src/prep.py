import os;ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import sys;sys.path.insert(0,ROOT+'/src')
import numpy as np,csv,json,cv2
from scipy.ndimage import gaussian_filter
O=ROOT+'/out/'
# blackbody -> linear sRGB LUT
lam=np.arange(380,781,5.)*1e-9
g=lambda x,m,a,b:np.exp(-.5*((x-m)/np.where(x<m,a,b))**2)
l=lam*1e9
X=1.056*g(l,599.8,37.9,31)+.362*g(l,442,16,26.7)-.065*g(l,501.1,20.4,26.2)
Y=.821*g(l,568.8,46.9,40.5)+.286*g(l,530.9,16.3,31.1)
Z=1.217*g(l,437,11.8,36)+.681*g(l,459,26,13.8)
T=10**np.linspace(2,9,7001)
x=np.minimum(6.626e-34*2.998e8/(lam[None]*1.381e-23*T[:,None]),650)
B=1/(l[None]/550)**5/np.expm1(x)
xyz=np.stack([B@X,B@Y,B@Z],1)
M=np.array([[3.2406,-1.5372,-.4986],[-.9689,1.8758,.0415],[.0557,-.2040,1.0570]])
rgb=xyz@M.T
def fixg(rgb):
    Yl=rgb@[.2126,.7152,.0722];mn=rgb.min(1);k=np.where(mn<0,Yl/(Yl-mn+1e-300),1);return np.maximum(Yl[:,None]+(rgb-Yl[:,None])*k[:,None],0)
Yl=rgb@[.2126,.7152,.0722]
# gamut-map out-of-gamut toward white, keep luminance
mn=rgb.min(1);k=np.where(mn<0,Yl/(Yl-mn+1e-300),1);rgb=Yl[:,None]+(rgb-Yl[:,None])*k[:,None]
np.save(O+'lut.npy',np.maximum(rgb,0).astype(np.float32))
# stars
S=[];names={}
want={}
for r in csv.DictReader(open(ROOT+'/dl/hyg.csv')):
    if r['proper']=='Sol':continue
    m=float(r['mag'])
    if m>9.5:continue
    ra=float(r['ra'])*np.pi/12;de=float(r['dec'])*np.pi/180
    ci=float(r['ci']) if r['ci'] else .6
    ci=min(max(ci,-.35),2.2);t=4600*(1/(.92*ci+1.7)+1/(.92*ci+.62))
    d=[np.cos(de)*np.cos(ra),np.cos(de)*np.sin(ra),np.sin(de)]
    S.append(d+[t,10**(-.4*m)])
    if r['bayer'] and r['con'] in('Ori','UMa','Sco'):names.setdefault(r['con']+' '+r['bayer'],d)
np.save(O+'stars.npy',np.array(S,np.float32));json.dump(names,open(O+'names.json','w'))
print(len(S),[n for n in names if n.startswith('Ori') ][:40],[n for n in names if n[:3]=='Sco'])
# procedural Milky Way in galactic coords
rng=np.random.default_rng(3);W,H=4096,2048
def fbm(sx,sy,o=7,p=.55):
    a=np.zeros((H,W),np.float32);amp=1
    for i in range(o):
        n=rng.standard_normal((max(2,int(sy*2**i)),max(2,int(sx*2**i)))).astype(np.float32)
        n=np.concatenate([n,n[:,:3]],1);u=cv2.resize(n,(int(W*(n.shape[1])/(n.shape[1]-3)),H),interpolation=cv2.INTER_CUBIC)[:,:W]
        a+=amp*u;amp*=p
    return a/a.std()
lon=(np.arange(W)+.5)/W*360-180;lat=90-(np.arange(H)+.5)/H*180;L,Bb=np.meshgrid(lon,lat)
w=fbm(8,4);w2=fbm(16,12);w3=fbm(30,40)
b=Bb+1.2*w
cen=np.exp(-(L/65)**2)
h=5+5*cen
disc=(.30+.75*cen)*np.exp(-np.abs(b)/h)*(1+.22*w2+.1*w3)
bul=1.3*np.exp(-np.sqrt((L/13)**2+(b/8)**2))
I=np.maximum(disc+bul,0)
lane=np.exp(-((Bb-.6*w-1.0*np.sin(L/20))/(2.0+1.6*cen))**2)
fil=np.clip(.55+.55*w2+.35*w3,0,3)*np.exp(-(Bb/11)**2)
from phys import I_dust,I_cib
from astropy.io import fits
from scipy.ndimage import map_coordinates
# measured dust column: Schlegel, Finkbeiner & Davis 1998 E(B-V)
lo,la=np.radians(L),np.radians(Bb);ebv=np.zeros((H,W),np.float32)
for nm,sg in(('ngp',1),('sgp',-1)):
    d=fits.getdata(ROOT+f'/dl/sfd/{nm}.fits').astype(np.float32);k=la*sg>=0;r_=2048*np.sqrt(1-sg*np.sin(la[k]))
    ebv[k]=map_coordinates(d,[-sg*r_*np.sin(lo[k])+2047.5,r_*np.cos(lo[k])+2047.5],order=1,mode='nearest')
tau=2.85*ebv                       # visual optical depth of the full column
tau=np.minimum(tau,40);I=I*(.25*np.exp(-tau)+.75*(1-np.exp(-tau*1.3))/np.maximum(tau*1.3,1e-6))+.010
Tm=5600-900*np.clip(tau*.35,0,2)
# glow LUT, absolute cd/m2
Ds=10**np.linspace(0,4,4001);nu_=2.99792458e8/lam;w_=2.99792458e8/lam**2*5e-9*683
def rg(fn):
    a=np.stack([d**3*fn(nu_/d) for d in Ds])*w_;return fixg(np.stack([a@X,a@Y,a@Z],1)@M.T)
np.save(O+'glow.npy',np.concatenate([rg(lambda n:I_dust(n,1.)),rg(I_cib)],1).astype(np.float32))
m=np.stack([np.maximum(I,0),Tm,ebv],2).astype(np.float32);np.save(O+'mw0.npy',m)
