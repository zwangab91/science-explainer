import subprocess,numpy as np
from concurrent.futures import ThreadPoolExecutor
S=3.2;th=2*S*S*.8
def dem(s):
    subprocess.run(['./gas','0','90','34',str(s),f'/tmp/d{s}.bin'],stdout=subprocess.DEVNULL)
    a=np.fromfile(f'/tmp/d{s}.bin','<f4').reshape(-1,272);x=a[:,2::3];v=a[:,4::3];side=x[0]>0;g=b=0;ev=[]
    for k in range(len(x)):
        for i in np.where(((~side)&(x[k]>.5))|(side&(x[k]<-.5)))[0]:
            side[i]=x[k,i]>0;ok=(v[k,i]**2>th)==side[i];ev.append((k/60,ok));g+=ok;b+=not ok
    T=lambda t:tuple(round(293.15*(v[int(t*60)][m]**2).mean()/2/S/S-273.15) for m in(x[int(t*60)]<0,x[int(t*60)]>0))
    return g,b,T(4),T(8),T(12),T(18),T(26),T(33),s
with ThreadPoolExecutor(4) as ex:r=list(ex.map(dem,range(1,81)))
print('good/bad total',sum(x[0] for x in r),sum(x[1] for x in r))
for x in sorted(r,key=lambda x:-(x[0]-3*x[1])*6-(x[5][1]-x[5][0])-(x[3][1]-x[3][0]))[:12]:print(x)
