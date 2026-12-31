# exact whole-number Hall response of small dirty chips: Chern number of the N lowest states, for every N, from a loop over boundary twists
import numpy as np,sys,time
from scipy.linalg import eigh
def run(L,inv,W,seed,K=6,top=4.6):
    rg=np.random.default_rng(seed);N=L*L;M=int(top*N/inv);X,Y=[a.ravel() for a in np.meshgrid(np.arange(L),np.arange(L),indexing='ij')];id=lambda x,y:(x%L)*L+(y%L);i=id(X,Y);v=rg.uniform(-W/2,W/2,N)
    a0,b0=rg.uniform(0,2*np.pi,2)/K
    def st(a,b):
        T=np.zeros((N,N),complex);T[id(X+1,Y),i]+=np.exp(1j*a/L);T[id(X,Y+1),i]+=np.exp(2j*np.pi*X/inv+1j*b/L);H=-(T+T.conj().T);H[i,i]+=v;return eigh(H,subset_by_index=(0,M-1),driver='evr')[1]
    g=2*np.pi/K;U=[[st(a0+g*p,b0+g*q) for q in range(K)] for p in range(K)]
    get=lambda p,q:U[p%K][q%K]*(np.exp(2j*np.pi*X/L*(p//K)*s)[:,None])*(np.exp(2j*np.pi*Y/L*(q//K)*s)[:,None])
    s=1
    def lk(A,B):
        S=A.conj().T@B;S=S.copy();d=np.zeros(M,complex)
        for k in range(M): # elimination without pivoting: running product = determinant of every leading block
            d[k]=S[k,k]
            if k<M-1: S[k+1:,k+1:]-=np.outer(S[k+1:,k]/S[k,k],S[k,k+1:])
        return np.cumsum(np.angle(d))
    # check the gauge at the seam
    if seed==0: A=get(K,0);B=st(a0+2*np.pi,b0);print('seam',abs(np.linalg.det((A.conj().T@B)[:24,:24])))
    LX={(p,q):lk(get(p,q),get(p+1,q)) for p in range(K) for q in range(K+1)};LY={(p,q):lk(get(p,q),get(p,q+1)) for p in range(K+1) for q in range(K)}
    F=sum(np.angle(np.exp(1j*(LX[p,q]+LY[p+1,q]-LX[p,q+1]-LY[p,q]))) for p in range(K) for q in range(K));return F/2/np.pi
if __name__=='__main__':
    L,inv,W,n0,n1=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]);t=time.time();R=[]
    for s in range(n0,n1):
        R.append(run(L,inv,W,s))
        if s==n0: print(round(time.time()-t,1),'s; non-integer part',abs(R[0]-np.round(R[0])).max(),flush=True)
    R=np.array(R);np.save(f'cache/chern_{W}_{n0}.npy',R);k=L*L//inv;print(time.time()-t,[(round(float(f),2),round(float(R.mean(0)[int(f*k)-1]),2)) for f in np.arange(.25,4.6,.125)])
