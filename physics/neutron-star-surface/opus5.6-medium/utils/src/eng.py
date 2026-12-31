import os;R0=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
import numpy as np,ctypes as C,math
lib=C.CDLL(R0+'src/libns.so');LP=C.CDLL(R0+'src/libpost.so');d=C.c_double
class P(C.Structure):
    _fields_=[(k,C.c_int) for k in('W','H','mode','proj')]+[(k,d) for k in('R','rs','cx','cy','cz','yaw','pitch','roll','fov','spin','dspin')]+[('nblur',C.c_int)]+[(k,d) for k in('sky','star','ground','tint','grid','figx','figz','figh')]+[('fig',C.c_int),('pose',C.c_int),('coin',d*4)]+[(k,d) for k in('rot','sptheta','spot','poles','fexp','reflect','dim','dash')]
MW=np.load(R0+'work/assets/mw.npy',mmap_mode='r');ST=np.ascontiguousarray(np.load(R0+'work/assets/stars.npy'),np.float64);BB=np.ascontiguousarray(np.load(R0+'work/assets/bb.npy'),np.float32)
fp=lambda a:a.ctypes.data_as(C.POINTER(C.c_float));dp=lambda a:a.ctypes.data_as(C.POINTER(d))
lib.init(fp(MW),MW.shape[1],MW.shape[0],dp(ST),len(ST),fp(BB))
MW2=np.load(R0+'work/assets/mw2.npy',mmap_mode='r')
def raw2(**k):
    """raw() with the smoothed dark sky"""
    lib.init(fp(MW2),MW2.shape[1],MW2.shape[0],dp(ST),len(ST),fp(BB))
    try:return raw(**k)
    finally:lib.init(fp(MW),MW.shape[1],MW.shape[0],dp(ST),len(ST),fp(BB))
for f in('crit','q_sky','q_sur','q_inv'):getattr(lib,f).restype=d
lib.q_sky.argtypes=lib.q_sur.argtypes=lib.q_inv.argtypes=[d];lib.table.argtypes=[d]*3
lib.city.argtypes=[C.c_int]*2+[d]*12+[C.POINTER(C.c_float)]
RS=4134.675;R12=12000.
D0=dict(W=1920,H=1080,mode=0,proj=0,R=R12,rs=RS,cx=0,cy=1.7,cz=0,yaw=0,pitch=0,roll=0,fov=math.radians(75),spin=0,dspin=0,nblur=1,sky=.30,star=9.,ground=.16,tint=0,grid=0,figx=0,figz=0,figh=0,fig=0,pose=0,coin=(0,-1,0,0),rot=0,sptheta=0,spot=0,poles=0,fexp=1.5,reflect=.5,dim=1,dash=0)
def params(**k):
    q=dict(D0);q.update(k);q['coin']=(d*4)(*q['coin']);return P(**q)
def raw(**k):
    p=params(**k);o=np.zeros((p.H,p.W,4),np.float32);lib.render(C.byref(p),fp(o));return o
def proj(v,**k):
    p=params(**k);o=(d*3)();a=(d*3)(*v);return (o[0],o[1]) if lib.project(C.byref(p),a,o) else None
def city(W,H,*a):
    o=np.zeros((H,W,4),np.float32);lib.city(W,H,*a,fp(o));return o
def post(o,expo=1,bl=.13,seed=0,fade=1):
    H,W=o.shape[:2];o=np.ascontiguousarray(o,np.float32);u=np.empty((H,W,3),np.uint8);LP.post(fp(o),W,H,C.c_float(expo),C.c_float(bl),C.c_float(fade),C.c_uint(seed),u.ctypes.data_as(C.c_void_p));return u
