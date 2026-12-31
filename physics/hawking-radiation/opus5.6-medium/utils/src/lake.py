import numpy as np,ctypes as C,math,os
from paths import ROOT
A=ROOT+'/assets/';lib=C.CDLL(ROOT+'/src/'+os.environ.get('LAKE','liblake.so'))
def assets():
    from PIL import Image;from scipy.ndimage import gaussian_filter as gf
    Image.MAX_IMAGE_PIXELS=None
    if not os.path.exists(A+'sky8.npy'):
        im=Image.open(ROOT+'/inputs/8k_stars_milky_way.jpg').convert('RGB');print(im.size);np.save(A+'sky8.npy',np.ascontiguousarray(np.asarray(im)))
    if not os.path.exists(A+'foam.npy'):
        r=np.random.default_rng(3);n=1024;o=np.zeros((n,n))
        for s,a in((60,1),(26,.8),(11,.6),(5,.45),(2,.3)):
            g=gf(r.standard_normal((n,n)),s,mode='wrap');o+=a*g/g.std()
        o=o.argsort(None).argsort().reshape(n,n)/n**2;np.save(A+'foam.npy',o.astype(np.float32))
assets()
SKY=np.load(A+'sky8.npy',mmap_mode='r');FOAM=np.load(A+'foam.npy')
fp=lambda a:a.ctypes.data_as(C.POINTER(C.c_float));up=lambda a:a.ctypes.data_as(C.POINTER(C.c_uint8))
lib.lk_init(up(SKY),SKY.shape[1],SKY.shape[0],fp(FOAM),FOAM.shape[0])
F_=['cx','cy','cz','tx','ty','tz','fov','t','open','amb','ambE','rg','rb','ring','sky','foam','haze','dusk','far']
class P(C.Structure):_fields_=[(k,C.c_int) for k in('W','H','NR','NT')]+[(k,C.c_float) for k in F_]+[('nl',C.c_int)]+[(k,C.c_float) for k in('skrot','flow','rip','rh','seed')]
# --- vacuum-like ripple tile: random phases, light-like dispersion w=ck, amplitude^2 ~ 1/k (zero point)
n=512;kx=np.fft.fftfreq(n,1/n)[None,:n//2+1]*0+np.fft.rfftfreq(n,1/n)[None,:];ky=np.fft.fftfreq(n,1/n)[:,None];KK=np.hypot(kx,ky);KK[0,0]=1
_r=np.random.default_rng(11);_a=_r.normal(size=KK.shape)+1j*_r.normal(size=KK.shape);_b=_r.normal(size=KK.shape)+1j*_r.normal(size=KK.shape)
_w=KK**-.5*np.exp(-(KK/34)**2)*(KK>=3)*KK**-.35
def tile(t,sp=.55):
    w=2*np.pi*KK/7.3*sp*(7.3/6.5);h=(_a*np.exp(-1j*w*t)+_b*np.exp(1j*w*t))*_w
    g=np.stack([np.fft.irfft2(1j*kx*h,s=(n,n)),np.fft.irfft2(1j*ky*h,s=(n,n)),np.fft.irfft2(h,s=(n,n))],-1)
    return g
_g=tile(0);_s0=_g[...,:2].std();_h0=_g[...,2].std()
def ntile(t):
    g=tile(t);g[...,:2]/=_s0;g[...,2]/=_h0;return np.ascontiguousarray(g,np.float32)
# --- polar grid for the outgoing field; regular coordinate U across the edge (rs=1): dr/dt=1-r^-1/2
EPS=.02;R0,R1=.14,95.;NR,NT=1300,512
r2q=lambda r:np.where(r>1,np.log1p(np.abs(r-1)/EPS),-np.log1p(np.abs(r-1)/EPS))
q=np.linspace(r2q(np.float64(R0)),r2q(np.float64(R1)),NR);RR=1+np.sign(q)*EPS*np.expm1(np.abs(q));TH=np.arange(NT)*2*np.pi/NT
lib.lk_range(C.c_float(R0),C.c_float(R1))
LU=np.log(np.abs(np.sqrt(RR)-1)+1e-12)+(RR+2*np.sqrt(RR))/2;SG=np.sign(RR-1)      # ln|U| at t=0
def Uf(t):return SG*np.exp(np.clip(LU-t/2,-60,60))
def rofu(t,U0,out=True): # radius of outgoing ray label U0 at t
    m=RR>1 if U0>0 else RR<1;x=(LU-t/2)[m];y=RR[m];o=np.argsort(x);return float(np.interp(math.log(abs(U0)),x[o],y[o]))
ang=lambda th0,w:np.exp(-.5*((np.angle(np.exp(1j*(TH-th0))))/w)**2)
def cam(p):return p
D=dict(cx=0,cy=-9,cz=4,tx=0,ty=0,tz=-.5,fov=math.radians(45),t=0,open=1,amb=.05,ambE=0,rg=1,rb=1,ring=.0,sky=1,foam=.6,haze=.004,dusk=1,far=94,skrot=.5,flow=1,rip=0,rh=1,seed=0)
W,H=1920,1080
def lake(H_=None,E_=None,lan=(),tw=None,W=None,H=None,**k):
    W=W or globals()['W'];H=H or globals()['H'];d=dict(D);d.update(k);z=np.zeros((2,2),np.float32)
    if H_ is None:H_=z;E_=z;nr=nt=2;d['rip']=0
    else:nr,nt=H_.shape;H_=np.ascontiguousarray(H_,np.float32);E_=np.ascontiguousarray(E_,np.float32)
    l=np.asarray(lan,np.float32).reshape(-1,5).copy() if len(lan) else np.zeros((1,5),np.float32);T=ntile(d['t'] if tw is None else tw)
    p=P(W=W,H=H,NR=nr,NT=nt,nl=len(lan),**d);o=np.empty((H,W,4),np.float32)
    lib.lake(C.byref(p),fp(H_),fp(E_),fp(T),n,fp(l),fp(o));return o
def tanks(W=None,H=None,flash=None,**k):
    d=dict(D);d.update(k);p=P(W=W or globals()['W'],H=H or globals()['H'],NR=0,NT=0,nl=0,**d);o=np.empty((p.H,p.W,4),np.float32);f=np.zeros(1024,np.float32) if flash is None else flash.astype(np.float32)
    lib.tanks(C.byref(p),fp(f),fp(o));return o
