# staircase: Kubo Hall response of a dirty lattice chip (Hofstadter + random potential), every state's contribution
import numpy as np,sys,time
def run(L,inv,W,seed):
    rg=np.random.default_rng(seed);N=L*L;phi=1/inv;X,Y=np.meshgrid(np.arange(L),np.arange(L),indexing='ij');id=lambda x,y:((x%L)*L+(y%L)).ravel()
    i=id(X,Y);tx=np.exp(1j*rg.uniform(0,2*np.pi)/L)*np.ones(N);ty=np.exp(2j*np.pi*phi*X.ravel()+1j*rg.uniform(0,2*np.pi)/L)
    Tx=np.zeros((N,N),complex);Ty=np.zeros((N,N),complex);Tx[id(X+1,Y),i]=tx;Ty[id(X,Y+1),i]=ty
    H=-(Tx+Tx.conj().T+Ty+Ty.conj().T)+np.diag(rg.uniform(-W/2,W/2,N))
    vx=-1j*(-(Tx-Tx.conj().T));vy=-1j*(-(Ty-Ty.conj().T))
    E,U=np.linalg.eigh(H);M=int(5.5*N/inv);Uo=U[:,:M]
    a=U.conj().T@(vx@Uo);b=U.conj().T@(vy@Uo)
    d=E[:,None]-E[None,:M];d[np.arange(M),np.arange(M)]=np.inf
    d[np.arange(M),np.arange(M)]=0;c=np.imag(a.conj()*b);return np.array([2*np.pi/N*np.cumsum((2*c/(d**2+e*e)).sum(0)) for e in(.02,.04,.08)])
if __name__=='__main__':
    L,inv,W,n0,n1=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]);t=time.time()
    R=np.array([run(L,inv,W,s) for s in range(n0,n1)]);np.save(f'cache/kubo2_{n0}.npy',R);m=R.mean(0)[1];k=L*L/inv
    print(time.time()-t,[(round(f,2),round(float(m[int(f*k)-1]),3)) for f in np.arange(.25,4.6,.25)])
