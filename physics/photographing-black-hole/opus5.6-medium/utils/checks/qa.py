import subprocess,glob,numpy as np
from concurrent.futures import ThreadPoolExecutor
def g(f):
    d=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-threads','1','-i',f,'-vf','scale=160:90','-f','rawvideo','-pix_fmt','gray','-'],capture_output=True).stdout,'u1').reshape(-1,90,160).astype(float);return d
F=sorted(glob.glob('seg/[0-9]*.mp4'))
with ThreadPoolExecutor(4) as e: D=list(e.map(g,F))
P={int(f[4:7]):d for f,d in zip(F,D)}
for k in sorted(P):
    d=P[k]
    if k-1 in P: d=np.concatenate([P[k-1][-1:],d]);o=0
    else:o=1
    j=abs(np.diff(d,axis=0)).mean((1,2));i=j.argmax()
    med=np.median(j);
    if len(P[k])!=96 or j[i]>3.5: print(k,len(P[k]),'jump',round(j[i],1),'at',round(k*4+(i+o)/24,2))
    if (j<1e-6).any(): print(k,'identical frames',(j<1e-6).sum())
