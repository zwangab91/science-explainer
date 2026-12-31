# usage: dialmeas.py film.mp4
import subprocess,sys,numpy as np
from PIL import Image
import glob
# locate dial: gold ring; measure long hand direction via dark-interior bright pixels
W,H=1920,1080
p=subprocess.run(['ffmpeg','-v','error','-ss','173.2','-t','7.6','-i',sys.argv[1],'-vf','fps=10','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
F=np.frombuffer(p,np.uint8).reshape(-1,H,W,3).astype(float)
def pred(l):
    import math
    ss=lambda a,b,x:(lambda u:u*u*(3-2*u))(min(1,max(0,(x-a)/(b-a))))
    e=.5*ss(1.6,4.2,l);M=.83*l-.03;E=M
    for _ in range(30):E-=(E-e*math.sin(E)-M)/(1-e*math.cos(E))
    return l*2.4+4.5*e*math.sin(E),E,1/(1-e*math.cos(E))
for i in range(0,len(F),2):
    f=F[i];g=(f[...,0]>200)&(f[...,1]>120)&(f[...,1]<205)&(f[...,2]<130)
    ys,xs=np.nonzero(g)
    if len(xs)<200:print(i,'no ring');continue
    # ring bbox by robust mode
    cx,cy=np.median(xs),np.median(ys)
    for _ in range(12):
        d=np.hypot(xs-cx,ys-cy);R=np.median(d);m=abs(d-R)<.25*R
        A=np.c_[2*xs[m],2*ys[m],np.ones(m.sum())];s=np.linalg.lstsq(A,xs[m]**2+ys[m]**2,rcond=None)[0];cx,cy=s[0],s[1]
    R=np.sqrt(s[2]+cx*cx+cy*cy)
    lum=f.max(2);best=[]
    for a in range(0,360,2):
        t=np.radians(a);rr=np.linspace(.15,.68,40)*R
        v=lum[np.clip((cy-rr*np.cos(t)).astype(int),0,H-1),np.clip((cx+rr*np.sin(t)).astype(int),0,W-1)];best.append(np.percentile(v,25))
    a=int(np.argmax(best))*2;print(f"t={173.2+i/10:.1f}s  long hand {a:4d} deg  R={R:.0f}")
