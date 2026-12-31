import numpy as np,ctypes as C,os
from scipy.ndimage import gaussian_filter
_l=C.CDLL(os.path.dirname(os.path.abspath(__file__))+'/libgas.so');RC=80.;RO=22.
class P(C.Structure): _fields_=[(k,C.c_int) for k in('W','H','ss')]+[(k,C.c_float) for k in('t','fov','inc','az','roll','h','turb','per','gp','cx','cy')]
_l.init(C.c_double(RC),C.c_double(RO));_l.flow(*map(C.c_double,(.95,.92,.86,6.5,4.2)));_l.psicrit.restype=C.c_double
def _noise():
    r=np.random.default_rng(11);n=np.zeros((96,256,32),'f4')
    for s,a in(((4,16,5),1.),((2,9,3),.9),((1.,5,1.6),.7),((.6,3,.9),.45)):
        q=gaussian_filter(r.standard_normal(n.shape),s,mode=('nearest','wrap','nearest'));n+=(a*q/q.std()).astype('f4')
    for i in range(96): n[i]=np.roll(n[i],int(i*1.6),0)   # trailing spiral
    return np.ascontiguousarray(n/n.std(),'f4')
_N=_noise();_l.noise(_N.ctypes.data_as(C.c_void_p))
PSIC=_l.psicrit();FOV=lambda half:2*np.arctan(half/np.sqrt(27)*np.tan(PSIC)) # vertical half-field in units of M (impact parameter)
import cv2;cv2.setNumThreads(1)
def _call(fn,o,W,H,ss,a): getattr(_l,fn)(C.byref(P(W,H,ss,*a)),o.ctypes.data_as(C.c_void_p))
def render(t=0,inc=70,half=11.,az=0,roll=0,h=.36,turb=.62,per=150,gp=3,W=1920,H=1080,ss=3,cx=0,cy=0,q=4):
    a=(t,FOV(half),np.radians(inc),np.radians(az),np.radians(roll),h,turb,per,gp);w,h_=W//q,H//q
    s=np.empty((h_,w),'f4');_call('render',s,w,h_,1,a+(cx/q,cy/q));o=cv2.resize(s,(W,H),interpolation=cv2.INTER_CUBIC).copy()
    _call('strip',o,W,H,ss,a+(cx,cy));return np.maximum(o,0)
_a=np.zeros(2800);_b=np.zeros(2800);_l.pinf(_a.ctypes.data_as(C.c_void_p),_b.ctypes.data_as(C.c_void_p))
