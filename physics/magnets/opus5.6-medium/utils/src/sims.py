import numpy as np,numba as nb,sys,time
TC=2/np.log(1+2**.5)
@nb.njit(parallel=True,fastmath=True)
def sweep(s,p,n,seeds):
    H,W=s.shape
    for k in range(n):
        for c in (0,1):
            for y in nb.prange(H):
                r=seeds[y];u=s[(y-1)%H];d=s[(y+1)%H];me=s[y]
                for x in range((y+c)&1,W,2):
                    h=u[x]+d[x]+me[x-1 if x else W-1]+me[x+1 if x+1<W else 0]
                    r^=(r<<np.uint64(13));r^=(r>>np.uint64(7));r^=(r<<np.uint64(17))
                    me[x]=1 if (r>>np.uint64(11))*1.1102230246251565e-16<p[(h+4)>>1] else -1
                seeds[y]=r
def P(T,h=0.):return 1/(1+np.exp(-2*(np.array([-4,-2,0,2,4])+h)/T))
def S(H,seed):return np.random.default_rng(seed).integers(1,2**63,H,dtype=np.uint64)
def lerp(t,K):return float(np.interp(t,[a for a,_ in K],[b for _,b in K]))
def evolve(s,frames,Tf,nf,hf=None,seed=0,lag=.5,sub=4,disp=False):
    sd=S(s.shape[0],seed);out=np.zeros((len(frames),)+s.shape,np.uint8);m=[];a=s.astype(np.float32)
    for i,f in enumerate(frames):
        t=f/24;n=nf(t);k=min(n,sub) ;acc=0;mm=0
        for j in range(k):
            sweep(s,P(Tf(t),hf(t) if hf else 0),n//k+(j<n%k),sd);acc=acc+s if j>=k-2 or not disp else acc;mm+=s.mean()
        acc=acc/(min(k,2) if disp else max(k,1)) if k else a
        a=a*lag+acc*(1-lag);out[i]=np.round((a+1)*127.5);m.append(mm/max(k,1))
    return out,np.array(m)
@nb.njit
def find(p,i):
    while p[i]!=i:
        p[i]=p[p[i]];i=p[i]
    return i
@nb.njit
def sw(s,nx,pb,n,seed,wrap=True):
    # s flat, dims nx tuple(3)
    np.random.seed(seed);A,B,C=nx;N=s.size;p=np.empty(N,np.int32)
    for k in range(n):
        for i in range(N):p[i]=i
        for a in range(A):
            for b in range(B):
                for c in range(C):
                    i=(a*B+b)*C+c
                    for d in range(3):
                        if d==0:
                            if C==1:continue
                            j=(a*B+b)*C+(c+1)%C
                        elif d==1:j=(a*B+(b+1)%B)*C+c
                        else:
                            if A==1:continue
                            j=(((a+1)%A)*B+b)*C+c
                        if s[i]==s[j] and np.random.random()<pb:
                            x=find(p,i);y=find(p,j)
                            if x<y:p[y]=x
                            elif y<x:p[x]=y
        # roots are minimal index -> single pass
        for i in range(N):
            r=find(p,i)
            if r==i:s[i]=1 if np.random.random()<.5 else -1
            else:s[i]=s[r]
if __name__=="__main__":
    nb.set_num_threads(2);w=sys.argv[1];t0=time.time()
    if w=='cool':
        best=None
        fr=np.arange(1990,2716)
        Tf=lambda t:lerp(t,[(0,8),(92.2,8),(93.4,3.0),(95.2,2.2),(97,1.75),(200,1.75)])
        nf=lambda t:1 if t<95.2 else int(min(220,np.exp((t-95.2)*.95)))
        sc=int(sys.argv[2]);rng=np.random.default_rng(sc);s=np.where(rng.random((360,640))<.5,1,-1).astype(np.int8)
        o,m=evolve(s,fr,Tf,nf,seed=sc)
        print(sc,m[::48].round(2),m[-1],time.time()-t0);np.savez(f'sim/cool{sc}.npz',o=o,m=m,f0=1990,T=[Tf(f/24) for f in fr])
    if w=='heat':
        fr=np.arange(2690,3090);K=[(0,1.0),(113.5,1.0),(119.8,1.95),(122.6,2.2),(123.4,TC-.012),(124.7,2.31),(125.2,2.42),(126.3,3.1),(200,3.1)]
        Tf=lambda t:lerp(t,K);nf=lambda t:12 if t<121 else (3200 if 122.5<t<124.9 else 800 if t<125.2 else 60)
        s=np.ones((450,450),np.int8);sweep(s,P(1.0),50,S(450,3));o,m=evolve(s,fr,Tf,nf,seed=5,sub=8,disp=True,lag=.45)
        np.savez('sim/heat.npz',o=o,m=m,f0=2690,T=[Tf(f/24) for f in fr]);print(m[::20].round(2),time.time()-t0)
    if w=='pair':
        r=[]
        for q in(.97,1.03):
            s=np.ones((450,450),np.int8);sd=S(450,9);sweep(s,P(TC*q),3000,sd)
            o,m=evolve(s,np.arange(200),lambda t:TC*q,lambda t:2,seed=3,lag=.7,sub=2);r.append(o);print(q,m.mean())
        np.savez('sim/pair.npz',a=r[0],b=r[1]);print(time.time()-t0)
    if w=='nail':
        fr=np.arange(3200,3800);rng=np.random.default_rng(int(sys.argv[2]));s=np.where(rng.random((84,320))<.5,1,-1).astype(np.int8)
        sweep(s,P(1.0),110,S(84,1))
        Tf=lambda t:lerp(t,[(0,.9),(147,.9),(149.4,TC*.97),(150.0,5),(200,6)])
        hf=lambda t:lerp(t,[(0,0),(143.1,0),(143.6,.9),(147.5,.9),(148.5,.05),(149.4,.02),(149.6,0),(200,0)])
        o,m=evolve(s,fr,Tf,lambda t:0 if t<143.1 else 1 if t<147 else 4 if t<149.7 else 1,hf,seed=2,lag=.72)
        np.savez('sim/nail.npz',o=o,m=m,f0=3200);print(m[::24].round(2))
    if w=='crit':
        H,W=2880,5120;s=np.where(np.random.default_rng(1).random(H*W)<.5,1,-1).astype(np.int8)
        sw(s,(H,W,1),1-np.exp(-2/TC),int(sys.argv[2]),7);np.save('sim/crit.npy',s.reshape(H,W));print(s.mean(),time.time()-t0)
    if w=='d3':
        n=128;s=np.where(np.random.default_rng(1).random(n**3)<.5,1,-1).astype(np.int8)
        sw(s,(n,n,n),1-np.exp(-2/4.5115),60,11);np.save('sim/d3.npy',s.reshape(n,n,n));print('3d',s.mean(),time.time()-t0)
