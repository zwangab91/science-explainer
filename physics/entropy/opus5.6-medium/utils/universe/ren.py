import numpy as np,numba as nb,sys,os,cv2
X=np.load('nb_x.npy',mmap_mode='r');D=np.load('nb_d.npy').astype('f4');FPS=24;W,H=1920,1080;NP=X.shape[1]
rg=np.random.default_rng(2);J=(rg.random((NP,3))-.5).astype('f4')/128*1.6
sm=lambda t,a,b:(lambda x:x*x*x*(x*(6*x-15)+10))(np.clip((t-a)/(b-a),0,1))
# growth position s (0 smooth .. 40 today's web) against film time
import json;L={l['scene']:(l['t0'],l['t1']) for l in json.load(open('/root/w/film/timeline.json'))['lines']}
p3,p5,e1=L['past3'],L['past5'],L['end1']
def S(t):return 40*(1-sm(t,p3[0]+6.4,p3[1]+2.6))+40*sm(t,p5[0]+.6,p5[0]+5.0)-40*sm(t,p5[0]+5.2,p5[0]+8.6)+40*sm(t,e1[0]-.2,e1[0]+4.8)
@nb.njit(fastmath=True,parallel=True)
def splat(a,b,f,j,js,da,db,ca,sa,cz,F,W,H,T=4):
    I=np.zeros((T,H,W,2),np.float32);n=len(a)
    for k in nb.prange(T):
        for i in range(k,n,T):
            p=np.zeros(3)
            for c in range(3):
                u=a[i,c]/65535.;d=b[i,c]/65535.-u;d-=np.rint(d);p[c]=u+d*f+j[i,c]*js;p[c]-=np.floor(p[c])
            de=da[i]*(1-f)+db[i]*f
            for r9 in range(30):
                    rx=r9%5-2;ry=(r9//5)%3-1;rz=r9//15
                    x=p[0]-.5+rx;y=p[1]-.5+ry;z=p[2]-.5+rz
                    X=ca*x+sa*z;Z=-sa*x+ca*z+cz
                    if Z<.25 or Z>2.0:continue
                    u=W/2+F*X/Z;v=H/2+F*y/Z
                    if u<0 or u>=W-1 or v<0 or v>=H-1:continue
                    w=min(3.,.5/(Z*Z))*min(1.,(Z-.25)*3)*min(1.,(2.0-Z)*2);x0=int(u);y0=int(v);fu=u-x0;fv=v-y0
                    for q in(0,1):
                        for r in(0,1):
                            g=w*(fu if q else 1-fu)*(fv if r else 1-fv);I[k,y0+r,x0+q,0]+=g;I[k,y0+r,x0+q,1]+=g*de
    return I.sum(0)
ST=np.array([[.0,.01,.03],[.05,.10,.26],[.24,.20,.44],[.75,.40,.30],[1.,.76,.42],[1.,.95,.86]])
def frame(t):
    s=float(S(t));i=min(39,int(s));f=s-i;an=.25+.012*(t-168);I=splat(X[i],X[i+1],f,J,np.float32(1-.75*s/40),D[i],D[i+1],np.cos(an),np.sin(an),.72-.006*(t-168),1050.,W,H)
    A=cv2.GaussianBlur(I,(0,0),1.5)+.35*cv2.GaussianBlur(I,(0,0),5)+.25*cv2.GaussianBlur(I,(0,0),22)
    b=(1-s/40)**5;A=A*(1-b)+b*cv2.GaussianBlur(A,(0,0),7) if b>.01 else A
    L=A[...,0];m=np.clip(A[...,1]/(L+1e-3)*.62+.36,0,1);g=1-np.exp(-L*KE);c=np.clip(.75*g+.42*m*(s/40)**.4*g**.4-.02,0,1)*5
    c=np.minimum(c,4.999);k=c.astype(int);r=(c-k)[...,None];o=ST[k]*(1-r)+ST[k+1]*r;o=o*(.35+.9*g[...,None])
    warm=np.array([1.0,.60,.32])*np.clip(.62+.55*(L/L.mean()-1),0,1)[...,None] ;q=(1-s/40)**6;return np.clip(o*(1-q)+warm*q,0,1)
KE=.2
if __name__=='__main__':
    out=sys.argv[2];os.makedirs(out,exist_ok=True)
    for n in eval(sys.argv[1]):
        p=f'{out}/{n:06d}.jpg'
        if os.path.exists(p) and len(sys.argv)<4:continue
        cv2.imwrite(p,(frame(n/FPS)[...,::-1]*255).astype('u1'),[1,94])
