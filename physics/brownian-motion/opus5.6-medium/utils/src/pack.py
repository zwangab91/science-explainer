# Packs and unpacks the recorded simulations without loss (byte order rearranged, then xz). python3 pack.py pack|unpack
import sys,lzma,numpy as np,os
from multiprocessing import Pool
S=[('ball',9600,470),('fine',1000,520),('coarse',110,520),('share',760,420)]
def enc(a,f):
    d=np.diff(a.view('i4').astype('i8'),axis=0,prepend=0).astype('i4').view('u1').reshape(-1,4).T.tobytes();open(f,'wb').write(lzma.compress(d,preset=6))
def dec(f,sh):
    d=np.frombuffer(lzma.decompress(open(f,'rb').read()),'u1').reshape(4,-1).T.copy().view('i4').reshape(sh);return np.cumsum(d.astype('i8'),axis=0).astype('i4').view('f4')
def job(x):
    k,n=x
    if k=='pack':
        if n[0]=='water':
            z=np.load('sim/water2.npz');enc(z['O'],'sim/water2.O.xz');enc(z['C'],'sim/water2.C.xz')
        else:enc(np.fromfile(f'sim/{n[0]}.pos','f4').reshape(n[2],n[1],3),f'sim/{n[0]}.pos.xz')
    elif n[0]=='water':
        if not os.path.exists('sim/water2.npz'):np.savez('sim/water2.npz',O=dec('sim/water2.O.xz',(900,1739,3,3)),C=dec('sim/water2.C.xz',(900,413,3)),L=[3.4,3.2,6.2])
    elif not os.path.exists(f'sim/{n[0]}.pos'):dec(f'sim/{n[0]}.pos.xz',(n[2],n[1],3)).tofile(f'sim/{n[0]}.pos')
if __name__=='__main__':Pool(4).map(job,[(sys.argv[1],n) for n in S+[('water',)]],1)
