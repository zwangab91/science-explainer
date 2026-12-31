import subprocess,numpy as np
from concurrent.futures import ThreadPoolExecutor
S=3.2;th=2*S*S*.8;N=80
def dem(s):
    subprocess.run(['./gas','0',str(N),'80',str(s),f'scan_d{s}.bin'],stdout=subprocess.DEVNULL)
    a=np.fromfile(f'scan_d{s}.bin','<f4').reshape(-1,2+3*N);x=a[:,2::3];v=a[:,4::3];side=x[0]>0;g=b=g12=b12=0;first=[]
    for k in range(len(x)):
        for i in np.where(((~side)&(x[k]>.5))|(side&(x[k]<-.5)))[0]:
            side[i]=x[k,i]>0;ok=(v[k,i]**2>th)==side[i];g+=ok;b+=not ok
            if k<600:g12+=ok;b12+=not ok
            if len(first)<4:first.append((round(k/60,1),'>' if side[i] else '<',bool(ok)))
    def st(t):
        k=int(t*60);f=v[k]>np.median(v[k]);T=[round(293.15*(v[k][m]**2).mean()/2/S/S-273.15) for m in(x[k]<0,x[k]>0)];return T,round(100*(x[k][f]>0).mean()),round(100*(x[k][~f]<0).mean())
    a,b_,c=st(75),st(60),st(12);return c[0][1]-c[0][0]+ (b_[1]+b_[2])*1.5,s,g12,b12,g,b,c,b_,a,first
with ThreadPoolExecutor(4) as ex:r=list(ex.map(dem,range(1,61)))
for x in sorted(r,key=lambda x:-x[0]+3*x[3])[:9]:print(x[1:])
