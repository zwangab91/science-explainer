# frame-to-frame changes over the finished pieces: flags single-frame jumps
import subprocess,numpy as np,sys,glob
from concurrent.futures import ThreadPoolExecutor
def rd(k):
    try:return np.frombuffer(subprocess.run(f'ffmpeg -loglevel error -i seg/{k:03d}.mp4 -vf scale=192:108 -f rawvideo -pix_fmt gray -',shell=True,capture_output=True).stdout,'u1').reshape(-1,108,192).astype('f4')
    except Exception:return None
K=range(117) if len(sys.argv)<2 else map(int,sys.argv[1:]);K=list(K)
with ThreadPoolExecutor(3) as e:V=dict(zip(K,e.map(rd,K)))
F=[];T=[]
for k in K:
    if V[k] is not None and len(V[k]):F.append(V[k]);T+=[k*2+i/24 for i in range(len(V[k]))]
F=np.concatenate(F);T=np.array(T);d=np.abs(np.diff(F,axis=0)).mean((1,2));ok=np.diff(T)<.05
for i in range(2,len(d)-2):
    if ok[i-2:i+3].all():
        m=np.median(np.r_[d[i-2:i],d[i+1:i+3]])
        if d[i]>max(2.2*m,m+.8):print(f'{T[i+1]:.2f}s jump {d[i]:.2f} vs {m:.2f}')
b=F.mean((1,2));print('frames',len(F),'missing',[k for k in K if V[k] is None or len(V[k])!=48])
