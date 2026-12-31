import subprocess,re,sys,numpy as np
def go(s):
    subprocess.run(['./gas','1','80','30',str(s),f'/tmp/f{s}.bin'],stdout=subprocess.DEVNULL)
    a=np.fromfile(f'/tmp/f{s}.bin','<f4').reshape(-1,242)[:, :];x=a[:,2::3];al=a[:,0];side=x[0]>0;R=[];Lf=[]
    for k in range(len(x)):
        r=(~side)&(x[k]>.5);l=side&(x[k]<-.5);R.append(r.sum());Lf.append(l.sum());side=(side|r)&~l
    R=np.cumsum(R);Lf=np.cumsum(Lf);g=lambda t:(int(R[int(t*60)]),int(Lf[int(t*60)]));return g(5),g(9),g(16),g(22),g(29),round(float(al[60*12:].mean()),2)
from concurrent.futures import ThreadPoolExecutor
S=range(1,41)
with ThreadPoolExecutor(3) as ex:r=list(ex.map(go,S))
for s,x in sorted(zip(S,r),key=lambda z:-(z[1][1][0]-z[1][1][1]*2)+abs(z[1][3][0]-z[1][3][1])*.7)[:8]:print(s,x)
