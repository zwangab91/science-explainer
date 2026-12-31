import numpy as np,ctypes as C,math
A='/home/user/hr/assets/';lib=C.CDLL('/home/user/hr/src/libbh.so')
class P(C.Structure):
    _fields_=[('W',C.c_int),('H',C.c_int),('ss',C.c_int)]+[(k,C.c_double) for k in('r','lat','lon')]+[('rain',C.c_int)]+[(k,C.c_double) for k in('pitch','yaw','roll','fov','t','expo','disc','sky','star','discT','tw')]+[('dbg',C.c_int)]
_k=[np.load(A+f+'.npy') for f in('mw','mwl','stars','disc','bb')]
_k[2]=np.ascontiguousarray(_k[2],np.float64);_k[4]=np.ascontiguousarray(_k[4],np.float32)
fp=lambda a:a.ctypes.data_as(C.POINTER(C.c_float));dp=lambda a:a.ctypes.data_as(C.POINTER(C.c_double))
lib.set_tex(fp(_k[0]),_k[0].shape[1],_k[0].shape[0],fp(_k[1]),_k[1].shape[1],_k[1].shape[0]);lib.set_stars(dp(_k[2]),len(_k[2]));lib.set_disc(fp(_k[3]));lib.set_bb(fp(_k[4]))
def skyrot(a,b,c):
    def R(ax,t):
        m=np.eye(3);i,j=[(1,2),(2,0),(0,1)][ax];m[i,i]=m[j,j]=math.cos(t);m[i,j]=-math.sin(t);m[j,i]=math.sin(t);return m
    m=np.ascontiguousarray(R(2,a)@R(1,b)@R(0,c));lib.set_skyrot(dp(m));return m
_m=skyrot(0.4,0.9,0.5)
D=dict(W=1920,H=1080,ss=3,r=20,lat=.2,lon=0,rain=1,pitch=0,yaw=0,roll=0,fov=math.radians(75),t=0,expo=1,disc=1,sky=.11,star=60,discT=3750,tw=0,dbg=0)
def raw(**k):
    q=dict(D);q.update(k);p=P(**q);o=np.zeros((p.H,p.W,4),np.float32);lib.render(C.byref(p),fp(o));return o[...,:3]
def crit(**k):
    q=dict(D);q.update(k);p=P(**q);v=C.c_double();lib.critical(C.byref(p),C.byref(v));return v.value
def down(a):
    h,w=a.shape[0]//2*2,a.shape[1]//2*2;a=a[:h,:w];return .25*(a[::2,::2]+a[1::2,::2]+a[::2,1::2]+a[1::2,1::2])
def blur(a):
    k=np.array([1,4,6,4,1],np.float32)/16
    for ax in(0,1):
        p=np.pad(a,[(2,2) if i==ax else (0,0) for i in range(3)],mode='edge');n=a.shape[ax]
        a=sum(k[i]*np.take(p,range(i,i+n),axis=ax) for i in range(5))
    return a
from PIL import Image
def up(a,w,h):
    return np.stack([np.asarray(Image.fromarray(a[...,c]).resize((w,h),Image.BILINEAR)) for c in range(3)],-1)
def bloom(x,amt=.16):
    H,W=x.shape[:2];x0=np.minimum(x,40);L=[];a=down(x0)
    for i in range(6):
        a=blur(a);L.append(a);a=down(a)
    acc=L[-1]
    for b in L[-2::-1]: acc=up(acc,b.shape[1],b.shape[0])*.85+b
    return x*(1-amt)+up(acc,W,H)*amt/3.6
def tone(x):
    # desaturating filmic shoulder; returns uint8 sRGB
    x=np.maximum(x,0);l=x@np.array([.25,.6,.15],np.float32);
    m=x.max(-1);t=(m*(1+m/36))/(1+m);k=np.clip((m-1.2)/22,0,1)[...,None]**.8*.85
    y=x*(t/(m+1e-6))[...,None];y=y+(t[...,None]-y)*k
    y=np.clip(y,0,1);return y
def srgb(y): return (np.where(y<.0031308,12.92*y,1.055*np.power(np.maximum(y,1e-8),1/2.4)-.055)*255)
LP=C.CDLL('/home/user/hr/src/libpost.so')
def frame(expo=1,bl=.13,seed=0,fade=1,**k):
    q=dict(D);q.update(k);p=P(expo=expo,**{a:b for a,b in q.items() if a!='expo'});o=np.zeros((p.H,p.W,4),np.float32);lib.render(C.byref(p),fp(o))
    return postp(o,expo,bl,seed,fade)
def postp(o,expo=1,bl=.13,seed=0,fade=1):
    H,W=o.shape[:2];u=np.empty((H,W,3),np.uint8);LP.post(fp(o),W,H,C.c_float(expo),C.c_float(bl),C.c_float(fade),C.c_uint(seed),u.ctypes.data_as(C.c_void_p));return u
