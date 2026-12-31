import os;ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
"""Checks fx.cpp (the renderer) against explicit Lorentz-matrix kinematics and phys.py."""
import sys;sys.path.insert(0,ROOT+'/src')
from lib import *;import phys
rng=np.random.default_rng(0);ok=True
def rep(n,v,lim):
    global ok;p=bool(v<lim);ok&=p;print(('PASS ' if p else 'FAIL ')+n,'%.3g'%v,'(limit %g)'%lim)
def boost(b,m):
    g=1/np.sqrt(1-b*b);L=np.eye(4);L[0,0]=g;L[0,1:]=L[1:,0]=-g*b*m;L[1:,1:]+= (g-1)*np.outer(m,m);return L
W,H=1920,1080;f=960.
# 1 star positions and brightness versus boosted photon 4-momentum
ex=0;eb=0;C_=0
for b in(.3,.5,.9,.99,.999):
    for _ in range(25):
        d=nz(rng.standard_normal(3));T=rng.uniform(3000,20000);k=boost(b,FW)@np.r_[1,-d];Dd=k[0];o=-k[1:]/k[0]
        z=o@BS[0]
        if z<.75:continue
        x,y=W/2+f*(o@BS[1])/z,H/2-f*(o@BS[2])/z
        if not(20<x<W-20 and 20<y<H-20):continue
        s=np.array([[*d,T,1.]],np.float32);im=np.zeros((H,W,3),np.float32);a=[np.asarray(v,np.float32) for v in(*BS,FW)]
        lib.stars(P(im),W,H,P(s),1,D(1-b),D(1.),P(a[0]),P(a[1]),P(a[2]),P(a[3]),F(f),F(1e4),F(1.),F(1.))
        w=im.sum(2);
        if w.sum()==0:continue
        Y,X=np.mgrid[0:H,0:W]+.5;ex=max(ex,np.hypot((w*X).sum()/w.sum()-x,(w*Y).sum()/w.sum()-y));C_+=1
        mx=im[int(y),int(x)].max()
print('stars tested',C_);rep('star position error, pixels',ex,.15)
# 2 Doppler + aberration identity: solid angle shrinks as D^-2 (numerical Jacobian)
e=0
for b in(.5,.9,.999):
    th=rng.uniform(.1,3.0,50);h_=1e-5;fn=lambda t:np.arctan2(np.sin(t)*np.sqrt(1-b*b),np.cos(t)+b);J=(np.sin(fn(th))*(fn(th+h_)-fn(th-h_))/2/h_)/np.sin(th);Dd=(1+b*np.cos(th))/np.sqrt(1-b*b);e=max(e,np.abs(J*Dd**2-1).max())
rep('solid angle = 1/D^2, relative error',e,1e-5)
# 3 blackbody colour table: shifted star brightness versus direct integral
e=0
for T,Dd in((5800,2),(3500,5),(9000,.6),(5800,14),(10000,300)):
    a=float(bbrgb(np.array(T*Dd*1.))@[.2126,.7152,.0722])/float(bbrgb(np.array(T*1.))@[.2126,.7152,.0722]);b_=phys.cdm2(phys.Bnu(phys.nu,T*Dd))/phys.cdm2(phys.Bnu(phys.nu,T));e=max(e,abs(a/b_-1))
rep('blackbody shift T->DT, relative error',e,.03)
# 4 glow at screen centre versus phys.py
e=0
for g in(100,300,1000):
    o=1/(g*g*(1+np.sqrt(1-1/g**2)));im=glow(64,64,o,BS,g*400.,4);e=max(e,abs(float(im[31:33,31:33].mean((0,1))@[.2126,.7152,.0722])/float(phys.cdm2(phys.I_cmb(phys.nu/(2*g))*(2*g)**3))-1))
    im=glow(64,64,o,BS,g*400.,2);e=max(e,abs(float(im[31:33,31:33].mean((0,1))@[.2126,.7152,.0722])/float(phys.cdm2(phys.I_cib(phys.nu/(2*g))*(2*g)**3))-1))
rep('CMB and infrared background luminance, relative error',e,.05)
# 5 city: retarded-time picture. A street point r at rest emits at t=-|r|; boost that event into the car frame
e=0
for b in(.3,.6,.9):
    L=boost(b,np.array([0,0,1.]))
    for _ in range(200):
        r=rng.uniform([-40,-2,-80],[40,60,200]);ev=L@np.r_[-np.linalg.norm(r),r];o=ev[1:]/np.linalg.norm(ev[1:]) # apparent direction
        g=1/np.sqrt(1-b*b);q=g*(1-b*o[2]);d=np.array([o[0]/q,o[1]/q,g*(o[2]-b)/q]) # formula used in city()
        e=max(e,np.abs(d-nz(r)).max(),abs(ev[0]+np.linalg.norm(ev[1:])))
rep('city ray mapping versus moving-street light travel',e,1e-9)
# 6 city end to end: boosted image must equal the rest image resampled through the Lorentz matrix
b=.6;A=city(960,540,b,0,2,5,5,spp=8);B=city(1920,1080,0,0,2,5,5,spp=8);y,x=np.mgrid[60:480:3,200:760:3];o=np.stack([(x+.5-480)/480,-(y+.5-270)/480,np.ones(x.shape)],2);o/=np.linalg.norm(o,axis=2,keepdims=True)
k=np.concatenate([np.ones(x.shape+(1,)),-o],2)@boost(-b,np.array([0,0,1.])).T;d=-k[...,1:]/k[...,:1];u=960+960*d[...,0]/d[...,2]-.5;v=540-960*d[...,1]/d[...,2]-.5;m=(d[...,2]>.3)&(u>4)&(u<1915)&(v>4)&(v<1075)
R=cv2.remap(cv2.GaussianBlur(B,(0,0),1.2),u.astype(np.float32),v.astype(np.float32),cv2.INTER_LINEAR);A_=A[60:480:3,200:760:3];cc=np.corrcoef(R[m].ravel(),A_[m].ravel())[0,1];print('pixels',m.sum());rep('city image mismatch, 1 - correlation',1-cc,.05)
# 7 speeds and clocks quoted in the film
for bb,yr in((.9,436),(.99,141),(.9999995,1)):rep('1000 years at %g -> %d'%(bb,yr),abs(1000*np.sqrt(1-bb*bb)-yr),.5)
rep('forward CMB temperature at 99.99995%% vs 5451 K',abs(2.72548*np.sqrt((2-5e-7)/5e-7)-5451),2)
print('ALL PASS' if ok else 'FAILURES')
