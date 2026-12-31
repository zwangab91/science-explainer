# Lossless packing of the light pictures (web/p/*.bin, half-float RGBA) into small files, and back.
# python pack.py pack DIR    writes DIR/*.xz        python pack.py unpack DIR    writes web/p/*.bin and web/p/meta.json
import sys,os,glob,json,lzma,numpy as np
from concurrent.futures import ProcessPoolExecutor
W,H=1920,1080
def pack(a):
    f,D=a;x=np.fromfile(f,np.uint16).reshape(H,W,4);assert (x[...,3]==15360).all();x=x[...,:3].astype(np.int32)
    p=np.zeros_like(x);p[1:,1:]=x[1:,:-1]+x[:-1,1:]-x[:-1,:-1];p[0,1:]=x[0,:-1];p[1:,0]=x[:-1,0]
    d=x-p;z=((d<<1)^(d>>31)).astype(np.uint32);z=np.stack([z>>16,z>>8&255,z&255]).astype(np.uint8).transpose(0,3,1,2)
    open(f'{D}/{os.path.basename(f)[:-4]}.xz','wb').write(lzma.compress(z.tobytes(),preset=9|lzma.PRESET_EXTREME))
def unpack(f):
    z=np.frombuffer(lzma.decompress(open(f,'rb').read()),np.uint8).reshape(3,3,H,W).transpose(0,2,3,1).astype(np.int64);z=z[0]<<16|z[1]<<8|z[2];d=(z>>1)^-(z&1)
    x=np.cumsum(np.cumsum(d,0),1);o=np.full((H,W,4),15360,np.uint16);o[...,:3]=x;n=os.path.basename(f)[:-3];o.tofile(f'web/p/{n}.bin');return n
if __name__=='__main__':
    D=sys.argv[2]
    with ProcessPoolExecutor(3) as e:
        if sys.argv[1]=='pack':os.makedirs(D,exist_ok=True);list(e.map(pack,[(f,D) for f in sorted(glob.glob('web/p/*.bin'))]))
        else:os.makedirs('web/p',exist_ok=True);n=list(e.map(unpack,sorted(glob.glob(D+'/*.xz'))));json.dump({k:[W,H] for k in n},open('web/p/meta.json','w'));print(len(n),'light pictures unpacked')
