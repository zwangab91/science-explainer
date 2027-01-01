"""pack or unpack the four ball runs without loss: python3 pack.py pack|unpack"""
import numpy as np,lzma,sys
for s in(11,12,13,14):
    if sys.argv[1]=='pack':
        a=np.fromfile(f'cache/g{s}.bin','i4');k=len(a)//9000;a=a[:k*9000].reshape(k,9000);d=np.diff(a,axis=0,prepend=np.zeros((1,9000),'i4'));d=d.T.copy().view('u1').reshape(-1,4).T
        open(f'../data/g{s}.xz','wb').write(np.int32(k).tobytes()+lzma.compress(d.tobytes(),preset=1))
    else:
        b=open(f'../data/g{s}.xz','rb').read();k=int(np.frombuffer(b[:4],'i4')[0]);d=np.frombuffer(lzma.decompress(b[4:]),'u1').reshape(4,-1).T.copy().view('i4').reshape(9000,k).T;np.cumsum(d,axis=0,dtype='i4').tofile(f'cache/g{s}.bin')
