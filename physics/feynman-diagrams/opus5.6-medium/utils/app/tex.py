# wood textures, tileable enough: walnut desk and maple court planks (sRGB-linear albedo)
import numpy as np,cv2
r=np.random.default_rng(3)
def fbm(h,w,sy,sx,o=6):
    a=np.zeros((h,w),'f4');g=1.
    for i in range(o):
        hh,ww=max(2,int(h/sy*2**i)),max(2,int(w/sx*2**i))
        if hh>h or ww>w: hh,ww=min(hh,h),min(ww,w)
        a+=g*cv2.resize(r.standard_normal((hh,ww)).astype('f4'),(w,h),interpolation=cv2.INTER_CUBIC);g*=.55
    return a/a.std()
N=2048
def planks(n,L,c0,c1,var,gap,gw):
    out=np.zeros((N,N,3),'f4');h=N//n;grain=fbm(N,N,26,1400);fine=fbm(N,N,3,500,3);wav=fbm(N,N,300,900,3)
    for i in range(n):
        off=r.integers(0,N);lens=r.uniform(.6,1.4,9);cuts=np.r_[0,np.cumsum(lens/lens.sum()*N*1.)].astype(int) if L else np.array([0,N])
        rows=slice(i*h,(i+1)*h)
        for a,b in zip(cuts,cuts[1:]):
            s=r.integers(0,N);G=np.roll(np.roll(grain,s,0),s*3*L,1)[rows,a:b];F=np.roll(fine,s,0)[rows,a:b];W=np.roll(wav,s,0)[rows,a:b]
            t=np.clip(.5+.20*G+.10*F+.14*W+r.normal(0,var),0,1)[...,None];c=np.array(c0)*(1-t)+np.array(c1)*t;out[rows,a:b]=c*(1+r.normal(0,var*.5))
            if L: out[rows,b-2:b]*=gap
        out[i*h:i*h+gw]*=gap;
    out=cv2.resize(np.clip(out[:h*n],0,1),(N,N),interpolation=cv2.INTER_AREA)
    if not L: o2=cv2.resize(out,(N,N));out=np.hstack([out[:,:N//2],out[:,:N//2][:,::-1]])
    return out
d=planks(8,0,(.030,.013,.007),(.135,.062,.030),.06,.35,2);np.save('cache/walnut.npy',d.astype('f2'))
m=planks(36,1,(.40,.225,.095),(.66,.43,.21),.10,.45,1);np.save('cache/maple.npy',m.astype('f2'))
cv2.imwrite('/tmp/tx.jpg',(np.hstack([d[:1000,:1000],m[:1000,:1000]])**(1/2.2)*255)[...,::-1])
