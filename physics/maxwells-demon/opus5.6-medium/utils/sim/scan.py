import subprocess,re,numpy as np
from concurrent.futures import ThreadPoolExecutor
def dem(s):
    o=subprocess.run(['./gas','0','80','36',str(s),'/dev/null'],capture_output=True,text=True).stdout
    v=[(int(m[1]),float(m[2]),int(m[3]),float(m[4]),int(m[5]),int(m[6])) for m in re.finditer(r'L (\d+) (-?\d+)C\s+R (\d+) (-?\d+)C.*> (\d+) < (\d+)',o)]
    d=[x[3]-x[1] for x in v];return (d[6]+d[12]+d[18]+2*min(np.diff(d[:20])),s,v[4],v[8],v[12],v[18])
def fl(s):
    subprocess.run(['./gas','1','80','40',str(s),f'/tmp/f{s}.bin'],stdout=subprocess.DEVNULL)
    a=np.fromfile(f'/tmp/f{s}.bin','<f4').reshape(-1,242);x=a[:,2::3];side=x[0]>0;R=[];Lf=[]
    for k in range(len(x)):
        r=(~side)&(x[k]>.5);l=side&(x[k]<-.5);R.append(r.sum());Lf.append(l.sum());side=(side|r)&~l
    R=np.cumsum(R);Lf=np.cumsum(Lf);g=lambda t:(int(R[int(t*60)]),int(Lf[int(t*60)]));return g(5),g(8),g(14),g(20),g(30),g(39)
with ThreadPoolExecutor(4) as ex:
    for x in sorted(ex.map(dem,range(1,49)),reverse=True)[:6]:print(x)
    r=list(ex.map(fl,range(1,33)))
for s,x in sorted(zip(range(1,33),r),key=lambda z:-(z[1][1][0]-z[1][1][1]*2)+abs(z[1][4][0]-z[1][4][1])*.7+abs(z[1][5][0]-z[1][5][1])*.7)[:7]:print(s,x)
