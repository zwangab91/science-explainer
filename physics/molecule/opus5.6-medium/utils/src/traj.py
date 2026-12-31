# Packs the recorded molecular motion without any loss, and unpacks it again.
#   python3 src/traj.py pack FRAMES.pkl     (needs the full sim/*.npy)      python3 src/traj.py unpack
# Only the stored frames that the film reads are kept, plus the full path of the molecules it follows.
# Each number is predicted from the frames before it; the packed file holds how many float32 steps the prediction is off.
import sys,json,os,lzma,numpy as np
from concurrent.futures import ThreadPoolExecutor as Ex
FL=('liquid_film','ice','gas'); BK=96
def order(x): x=x.view(np.int32); return np.where(x<0,np.int32(-2**31)-x,x).astype(np.int32)      # float bits as an even integer ladder
def unorder(i): return np.where(i<0,np.int32(-2**31)-i,i).astype(np.int32).view(np.float32)
def pred(X,j,K):
    if K==0: return np.zeros(X.shape[1:],np.float32)
    if K==1: return X[j-1].copy()
    if K==2: return X[j-1]+(X[j-1]-X[j-2])
    return X[j-1]+(X[j-1]-X[j-2])+((X[j-1]-X[j-2])-(X[j-2]-X[j-3])) if K==3 else X[j-1]+3*(X[j-1]-X[j-2])-3*(X[j-2]-X[j-3])+(X[j-3]-X[j-4])
def enc(X,K=4):
    R=np.empty(X.shape,np.int32)
    with np.errstate(over='ignore'):
        for j in range(len(X)): R[j]=order(X[j])-order(pred(X,j,min(j,K)).astype(np.float32))
        z=((R<<1)^(R>>31)).view(np.uint32).reshape(len(X),-1)
    return b''.join(len(b).to_bytes(4,'little')+b for b in(lzma.compress((z>>(8*k)).astype(np.uint8).tobytes(),preset=6) for k in range(4)))
def dec(b,sh,K=4):
    z=np.zeros(int(np.prod(sh)),np.uint32); p=0
    for k in range(4): n=int.from_bytes(b[p:p+4],'little'); z|=np.frombuffer(lzma.decompress(b[p+4:p+4+n]),np.uint8).astype(np.uint32)<<(8*k); p+=4+n
    R=((z>>1).view(np.int32)^-((z&1).view(np.int32))).reshape(sh); X=np.empty(sh,np.float32)
    with np.errstate(over='ignore'):
        for j in range(sh[0]): X[j]=unorder(R[j]+order(pred(X,j,min(j,K)).astype(np.float32)))
    return X
def runs(k):  # neighbouring frames, at most BK in a block
    o=[[k[0],k[0]+1]]
    for x in k[1:]:
        if x==o[-1][1] and x-o[-1][0]<BK: o[-1][1]+=1
        else: o.append([x,x+1])
    return o
def pack(use):
    for f in FL:
        D=np.load(f'sim/{f}.npy',mmap_mode='r'); r=runs([int(x) for x in sorted(use[f][0])]); T=sorted(use[f][1]); J=[]; B=[]
        with Ex(4) as e:
            a=[(e.submit(lambda q:enc(np.asarray(D[q[0]:q[1]])),q),q) for q in r]; a=[(x.result(),['f',*q]) for x,q in a]
            a+=[(enc(np.asarray(D[:,m])),['m',int(m)]) for m in T]
        for b,h in a: J.append(h+[len(b)]); B.append(b)
        h=json.dumps(dict(shape=D.shape,blocks=J)).encode(); open(f'sim/{f}.traj','wb').write(len(h).to_bytes(4,'little')+h+b''.join(B)); print(f,len(use[f][0]),'frames',round(os.path.getsize(f'sim/{f}.traj')/1e6,1),'MB',flush=True)
def unpack():
    for f in FL:
        g=open(f'sim/{f}.traj','rb'); h=json.loads(g.read(int.from_bytes(g.read(4),'little'))); sh=h['shape']; D=np.lib.format.open_memmap(f'sim/{f}.npy','w+',np.float32,tuple(sh))   # frames that the film never reads stay zero
        def put(q,b):
            if q[0]=='f': D[q[1]:q[2]]=dec(b,(q[2]-q[1],*sh[1:]))
            else: D[:,q[1]]=dec(b,(sh[0],*sh[2:]))
        with Ex(4) as e: [x.result() for x in [e.submit(put,q,g.read(q[-1])) for q in h['blocks']]]
        D.flush(); print('unpacked',f,flush=True)
if __name__=='__main__':
    if sys.argv[1]=='unpack': unpack()
    else: import pickle; pack(pickle.load(open(sys.argv[2],'rb')))
