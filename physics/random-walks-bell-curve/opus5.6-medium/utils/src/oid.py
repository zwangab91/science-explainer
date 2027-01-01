import ctypes as ct,numpy as np,importlib.util,os
_d=None;QUAL=4
def _init():
    global _d,L
    p=os.path.dirname(importlib.util.find_spec('pyoidn').origin)+'/oidn/lib/'
    L=ct.CDLL(p+'libOpenImageDenoise.so.2',mode=ct.RTLD_GLOBAL);v=ct.c_void_p;s=ct.c_char_p;z=ct.c_size_t
    L.oidnNewDevice.restype=v;L.oidnNewDevice.argtypes=[ct.c_int];L.oidnCommitDevice.argtypes=[v];L.oidnSetDeviceInt.argtypes=[v,s,ct.c_int]
    L.oidnNewFilter.restype=v;L.oidnNewFilter.argtypes=[v,s];L.oidnSetSharedFilterImage.argtypes=[v,s,v,ct.c_int,z,z,z,z,z]
    L.oidnSetFilterBool.argtypes=[v,s,ct.c_bool];L.oidnSetFilterInt.argtypes=[v,s,ct.c_int];L.oidnCommitFilter.argtypes=[v];L.oidnExecuteFilter.argtypes=[v];L.oidnReleaseFilter.argtypes=[v];L.oidnGetDeviceError.argtypes=[v,ct.POINTER(s)];L.oidnGetDeviceError.restype=ct.c_int
    _d=L.oidnNewDevice(1);L.oidnSetDeviceInt(_d,b'numThreads',1);L.oidnSetDeviceInt(_d,b'setAffinity',0);L.oidnCommitDevice(_d)
def denoise(a,al,no):
    if _d is None:_init()
    o=np.empty_like(a);H,W=a.shape[:2];f=L.oidnNewFilter(_d,b'RT')
    for n,b in((b'color',a),(b'albedo',al),(b'normal',no),(b'output',o)):L.oidnSetSharedFilterImage(f,n,b.ctypes.data,3,W,H,0,0,0)
    L.oidnSetFilterBool(f,b'hdr',True);L.oidnSetFilterInt(f,b'quality',QUAL);L.oidnCommitFilter(f);L.oidnExecuteFilter(f);L.oidnReleaseFilter(f);e=ct.c_char_p()
    if L.oidnGetDeviceError(_d,ct.byref(e)): raise RuntimeError(e.value)
    return o
