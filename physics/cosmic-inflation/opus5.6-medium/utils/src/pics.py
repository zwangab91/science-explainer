# Packs and unpacks the finished Blender pictures without any loss.
# python3 pics.py pack OUTDIR name... | python3 pics.py unpack INDIR   (writes a/*.npz and a/hand.npy)
import sys,glob,os,zlib,struct,json,numpy as np
from concurrent.futures import ThreadPoolExecutor
def enc(a):
    u=a.view({2:'<u2',4:'<u4'}[a.itemsize]);d=np.diff(u,axis=1,prepend=u[:,:1]*0)
    return zlib.compress(np.ascontiguousarray(d).view('u1').reshape(-1,a.itemsize).T.tobytes(),6)
def dec(b,dt,sh):
    n=np.dtype(dt).itemsize;s=np.frombuffer(zlib.decompress(b),'u1').reshape(n,-1).T
    d=np.ascontiguousarray(s).view({2:'<u2',4:'<u4'}[n]).reshape(sh);return np.cumsum(d,axis=1,dtype=d.dtype).view(dt)
def pack(o,n):
    p=f'a/{n}.npz'
    A=dict(np.load(p)) if os.path.exists(p) else {'arr':np.load(f'a/{n}.npy')}
    H={};B=[]
    for k,a in A.items():
        if a.ndim>1 and a.size>100:b=enc(a);H[k]=[a.dtype.str,a.shape,len(b)]
        else:b=np.ascontiguousarray(a).tobytes();H[k]=[a.dtype.str,a.shape,-len(b)]
        B.append(b)
    h=json.dumps(H).encode();open(f'{o}/{n}.pic','wb').write(struct.pack('<I',len(h))+h+b''.join(B));print(n,flush=True)
def unpack(f):
    b=open(f,'rb').read();n=struct.unpack('<I',b[:4])[0];H=json.loads(b[4:4+n]);p=4+n;A={}
    for k,(t,s,l) in H.items():A[k]=dec(b[p:p+l],t,s) if l>0 else np.frombuffer(b[p:p-l],t).reshape(s);p+=abs(l)
    m=os.path.basename(f)[:-4];np.save(f'a/{m}.npy',A['arr']) if 'arr' in A else np.savez(f'a/{m}.npz',**A)
if sys.argv[1]=='pack':
    [pack(sys.argv[2],n) for n in sys.argv[3:]]
else:
    os.makedirs('a',exist_ok=True);L=[f for f in sorted(glob.glob(sys.argv[2]+'/*.pic'))]
    with ThreadPoolExecutor(4) as e:list(e.map(unpack,L))
    print('unpacked',len(L),'pictures')
