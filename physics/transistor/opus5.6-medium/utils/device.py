# 2D n-channel MOSFET: self-consistent Poisson + electron drift-diffusion (Scharfetter-Gummel), Boltzmann statistics, 300 K.
import numpy as np,scipy.sparse as sp,scipy.sparse.linalg as sl,sys
q=1.602e-19;e0=8.854e-14;esi=11.7*e0;eox=3.9*e0;Vt=.02585;ni=1e10
class Dev:
    def __init__(s,gates,Lx,NA=3e18,ND=5e19,tox=2e-7,xj=30e-7,dx=2e-7):
        s.x=np.arange(0,Lx+dx/2,dx);s.y=np.concatenate([[0],np.cumsum(np.minimum(4e-7,.4e-7*1.13**np.arange(45)))]);s.nx=len(s.x);s.ny=len(s.y)
        s.tox=tox;X,Y=np.meshgrid(s.x,s.y,indexing='ij')
        s.gid=np.full(s.nx,-1)
        lat=np.zeros(s.nx)
        for k,(a,b) in enumerate(gates):s.gid[(s.x>=a-1e-9)&(s.x<=b+1e-9)]=k;lat=np.maximum(lat,((s.x>a+1e-9)&(s.x<b-1e-9)).astype(float))
        # smooth junction edges (3 nm)
        edge=np.zeros(s.nx)+1.
        for a,b in gates:edge*=1-.5*(np.tanh((s.x-a)/3e-7)-np.tanh((s.x-b)/3e-7))
        s.N=ND*edge[:,None]*.5*(1-np.tanh((Y-xj)/4e-7))-NA
        s.vfb=-(.56+Vt*np.log(NA/ni))  # n+ poly gate
        hx=np.diff(s.x);hy=np.diff(s.y);s.hx=hx;s.hy=hy
        s.wx=np.r_[hx[0]/2,(hx[1:]+hx[:-1])/2,hx[-1]/2];s.wy=np.r_[hy[0]/2,(hy[1:]+hy[:-1])/2,hy[-1]/2];s.vol=s.wx[:,None]*s.wy[None]
        s.idx=np.arange(s.nx*s.ny).reshape(s.nx,s.ny)
        # contacts: source/drain on the left/right walls in the n+ region, body at the bottom
        s.D=np.zeros((s.nx,s.ny),bool);s.src=np.zeros_like(s.D);s.drn=np.zeros_like(s.D);s.bod=np.zeros_like(s.D)
        d=s.y<xj*.8;s.src[0,d]=1;s.drn[-1,d]=1;s.bod[:,-1]=1;s.D=s.src|s.drn|s.bod
        s.psi0=Vt*np.arcsinh(s.N/2/ni);i=s.idx
        A=[(i[:-1].ravel(),i[1:].ravel(),(esi*s.wy[None]/hx[:,None]).ravel()),(i[:,:-1].ravel(),i[:,1:].ravel(),(esi*s.wx[:,None]/hy[None]).ravel())]
        r=np.concatenate([a[0] for a in A]);c=np.concatenate([a[1] for a in A]);v=np.concatenate([a[2] for a in A]);n=s.nx*s.ny
        L=sp.coo_matrix((np.r_[v,v,-v,-v],(np.r_[r,c,r,c],np.r_[c,r,r,c])),(n,n)).tocsr();s.L=L
        s.cox=np.where(s.gid>=0,eox/tox*s.wx,0)
        s.psi=s.psi0.copy();s.phin=np.zeros_like(s.psi)
    def poisson(s,VG,VD):
        bc=s.psi0+np.where(s.drn,VD,0);D=s.D.ravel();cg=np.zeros((s.nx,s.ny));cg[:,0]=s.cox
        vg=np.zeros((s.nx,s.ny));vg[:,0]=[VG[g]-s.vfb if g>=0 else 0 for g in s.gid]
        # gate voltage measured so that body psi0 is the flat-band reference
        psib=s.psi0[s.nx//2,-1]; vg[:,0]=[VG[g]-s.vfb+psib if g>=0 else 0 for g in s.gid]
        for it in range(200):
            n=ni*np.exp((s.psi-s.phin)/Vt);p=ni*np.exp(-s.psi/Vt)
            F=(s.L@s.psi.ravel())+(q*(p-n+s.N)*s.vol+cg*(vg-s.psi)).ravel();J=s.L-sp.diags((q*(p+n)/Vt*s.vol+cg).ravel())
            F[D]=(bc-s.psi).ravel()[D];K=sp.diags((~D).astype(float))@J+sp.diags(np.where(D,-1.,0))
            d=sl.spsolve(K.tocsc(),-F).reshape(s.psi.shape);m=np.abs(d).max();s.psi=s.psi+np.sign(d)*np.minimum(np.abs(d),.1 if m>.2 else 1e9)
            if m<1e-9:break
        return m
    def cont(s,VD,mu=300.):
        B=lambda x:np.where(np.abs(x)<1e-6,1-x/2,x/np.expm1(np.where(np.abs(x)<1e-6,1,x)))
        i=s.idx;r=[];c=[];v=[];s.fx=None
        def add(a,b,dp,g):# flux b<-... Jn from a to b
            k=q*mu*Vt*g;up=k*B(dp);dn=k*B(-dp) # J=k*(n_b B(dp)-n_a B(-dp))
            r.extend([a,a,b,b]);c.extend([b,a,b,a]);v.extend([up,-dn,-up,dn])
        dx=((s.psi[1:]-s.psi[:-1])/Vt);dy=(s.psi[:,1:]-s.psi[:,:-1])/Vt
        add(i[:-1].ravel(),i[1:].ravel(),dx.ravel(),(s.wy[None]/s.hx[:,None]).ravel());add(i[:,:-1].ravel(),i[:,1:].ravel(),dy.ravel(),(s.wx[:,None]/s.hy[None]).ravel())
        n=s.nx*s.ny;M=sp.coo_matrix((np.concatenate(v),(np.concatenate(r),np.concatenate(c))),(n,n)).tocsr()
        D=s.D.ravel();nb=ni*np.exp(s.psi0/Vt);rhs=np.where(D,nb.ravel(),0)
        sc=1/np.maximum(np.abs(M.diagonal()),1e-300);K=sp.diags(np.where(D,0,sc))@M+sp.diags(D.astype(float))
        N=np.maximum(sl.spsolve(K.tocsc(),rhs).reshape(s.psi.shape),1e-30);s.phin=s.psi-Vt*np.log(N/ni)
        k=q*mu*Vt*(s.wy/s.hx[0]);J=k[None]*(N[1:]*B(dx)-N[:-1]*B(-dx));s.n=N;s.I=J[len(s.x)//4].sum();s.Iall=J.sum(1)
        return N
    def solve(s,VG,VD):
        for k in range(300):
            o=s.psi.copy();s.poisson(VG,VD);s.cont(VD)
            if np.abs(s.psi-o).max()<2e-6:break
        return k
if __name__=='__main__':
    nm=1e-7;d=Dev([(50*nm,150*nm)],200*nm);VD=.7;out=[];d.solve([0],0);
    for v in np.arange(.1,VD+.01,.1):d.solve([0],v)
    vg=np.arange(0,1.001,.05)
    for g in vg:
        k=d.solve([g],VD);out.append((-d.psi.copy(),d.n.copy(),d.I));pk=(-d.psi[:,0]+d.psi[0,0]).max();ns=np.trapezoid(d.n[d.nx//2]-0,d.y)
        print(f"VG {g:.2f} I {d.I:.3e} A/cm it {k} hill {pk:.3f} eV sheet {ns:.2e}/cm2 cons {d.Iall.std()/abs(d.Iall.mean()):.1e}",flush=True)
    np.savez('out/dev1.npz',x=d.x/nm,y=d.y/nm,vg=vg,Ec=np.array([o[0] for o in out]),n=np.array([o[1] for o in out]),I=np.array([o[2] for o in out]),VD=VD)
