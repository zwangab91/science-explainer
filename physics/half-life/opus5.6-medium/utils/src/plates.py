# Packs the Blender pictures without loss (python plates.py pack DIR) and unpacks them again (python plates.py unpack DIR).
# Each picture is a grid of 16-bit floats. Neighbours are subtracted (whole-number arithmetic, modulo 65536) and the rest is compressed with xz.
import sys,os,glob,lzma,json,numpy as np
D=sys.argv[2]
if sys.argv[1]=='pack':
    for f in sorted(glob.glob('a/*.npy')):
        a=np.load(f);assert a.dtype==np.float16;r=a.view('u2').copy();r[1:]-=a.view('u2')[:-1];q=r.copy();r[:,1:]-=q[:,:-1]
        s=r.view('i2').astype('i4');z=((s<<1)^(s>>15)).astype('<u2').transpose(2,0,1).tobytes();z=np.frombuffer(z,'u1')
        open(f'{D}/{os.path.basename(f)[:-4]}.xz','wb').write(lzma.compress(json.dumps(a.shape).encode().ljust(64)+z[1::2].tobytes()+z[0::2].tobytes(),preset=6))
else:
    os.makedirs('a',exist_ok=True)
    for f in sorted(glob.glob(D+'/*.xz')):
        b=lzma.open(f).read();h,w,c=json.loads(b[:64]);b=np.frombuffer(b[64:],'u1');n=len(b)//2;z=(b[:n].astype('u2')<<8|b[n:]).reshape(c,h,w).transpose(1,2,0)
        r=(z>>1)^(0-(z&1)).astype('u2');r=np.cumsum(np.cumsum(r,1,dtype='u2'),0,dtype='u2');np.save(f'a/{os.path.basename(f)[:-3]}.npy',np.ascontiguousarray(r).view('f2'))
