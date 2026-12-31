# electrons drifting along the contours of the dirty chip while the filling rises (level 1) and round the walls (level 0)
import numpy as np
from scipy.ndimage import map_coordinates,label
A=.125;NX,NY=640,144;V=np.load('cache/V.npy').astype(float)
gx,gy=np.gradient(V,A)
S=lambda M,x,y:map_coordinates(M,[np.clip(x/A-.5,0,NX-1),np.clip(y/A-.5,0,NY-1)],order=1)
def sim(Ef,T,n,seed,fps=24,k=5.2):
    rg=np.random.default_rng(seed);F=int(T*fps)+2;out=np.zeros((F,n,3),'f4')
    def seeds(m,E):
        X=np.zeros(0);Y=np.zeros(0)
        for _ in range(60):
            x=rg.uniform(.5,79.5,4000);y=rg.uniform(.15,17.85,4000);v=S(V,x,y);g=np.hypot(S(gx,x,y),S(gy,x,y));q=abs(v-E)<.02*np.maximum(g,.15);X=np.r_[X,x[q]];Y=np.r_[Y,y[q]]
            if len(X)>m*3: break
        i=rg.permutation(len(X))[:m];return X[i],Y[i]
    x=np.zeros(n);y=np.zeros(n);a=np.zeros(n);age=np.zeros(n);life=np.zeros(n)
    X,Y=seeds(n,Ef(0.));m=len(X);x[:m],y[:m]=X,Y;a[:m]=1;life[:]=rg.uniform(0,9,n)*fps
    for f in range(F):
        E=Ef(f/fps)
        for sub in range(4):
            for h in(1,):
                X1,Y1=x,y;Gx,Gy=S(gx,x,y),S(gy,x,y);g=np.hypot(Gx,Gy)+1e-4;sp=k*np.clip(g/.25,.12,1.6)**.6/fps/4;xm=x-Gy/g*sp/2;ym=y+Gx/g*sp/2
                Gx,Gy=S(gx,xm,ym),S(gy,xm,ym);g=np.hypot(Gx,Gy)+1e-4;x=x-Gy/g*sp;y=y+Gx/g*sp
            for _ in range(2):
                Gx,Gy=S(gx,x,y),S(gy,x,y);g2=Gx**2+Gy**2+2e-3;d=(E-S(V,x,y))/g2;s=np.clip(d*np.sqrt(g2),-.12,.12)/np.sqrt(g2);x=x+Gx*s;y=y+Gy*s
        bad=(abs(S(V,x,y)-E)>.05)|(x<.2)|(x>79.8);life-=1;die=bad|(life<0)
        a=np.where(die,a-.12,np.minimum(a+.08,1));r=np.where(a<=0)[0]
        if len(r):
            X,Y=seeds(len(r),E);r=r[:len(X)];x[r],y[r]=X[:len(r)],Y[:len(r)];a[r]=.02;life[r]=rg.uniform(5,11,len(r))*fps
        out[f,:,0]=x;out[f,:,1]=y;out[f,:,2]=np.clip(a,0,1)
    return out
def through(E):
    l,_=label(V<E);s=set(l[0])&set(l[-1]);s.discard(0);return len(s)>0
