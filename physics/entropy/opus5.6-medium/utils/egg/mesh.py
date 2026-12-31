# per-frame meshes: fluid + yolk via density splat + marching cubes; shell shards as thick rigid pieces
import numpy as np,sys,os
from scipy.ndimage import gaussian_filter
from scipy.spatial import cKDTree
from skimage.measure import marching_cubes
F='fin.bin';f=open(F,'rb');N,S=np.fromfile(f,'i4',2);h=np.fromfile(f,np.dtype([('t','i4'),('s','i4'),('r','f4',3)]),N)
rec=np.dtype([('x','f4',(N,3)),('sh','f4',(S,12))]);D=np.memmap(F,rec,'r',offset=8+20*N)
C0=np.array([12,14,2.46]);FL=.2;HL=2.9
def prof(u):return 2.2*np.sqrt(np.maximum(0,1-u*u))*(1+.12*u)
def eggmesh(nu=170,na=360):
    th=np.linspace(0,np.pi,nu+1);u=-np.cos(th);a=np.arange(na)*2*np.pi/na
    U,A=np.meshgrid(u,a,indexing='ij');r=prof(U);V=np.stack([r*np.cos(A),U*HL,r*np.sin(A)],-1).reshape(-1,3)
    i,j=np.meshgrid(np.arange(nu),np.arange(na),indexing='ij');j2=(j+1)%na;q=np.stack([i*na+j,i*na+j2,(i+1)*na+j2,(i+1)*na+j],-1).reshape(-1,4)
    T=np.concatenate([q[:,[0,1,2]],q[:,[0,2,3]]]);p=V[T];ar=np.linalg.norm(np.cross(p[:,1]-p[:,0],p[:,2]-p[:,0]),axis=1);return V,T[ar>1e-7]
def shell():
    V,T=eggmesh();sp=h['t']==2;r=D['x'][0][sp]-C0;lab=h['s'][sp];tr=cKDTree(r)
    c=V[T].mean(1);rg=np.random.default_rng(1);_,i=tr.query(c+rg.normal(0,.012,c.shape));l=lab[i]
    e0=np.concatenate([T[:,[0,1]],T[:,[1,2]],T[:,[2,0]]]);fl=np.concatenate([l]*3);o=np.lexsort((np.sort(e0,1)[:,1],np.sort(e0,1)[:,0]));es=np.sort(e0,1)[o];ls=fl[o]
    m=(es[1:]==es[:-1]).all(1)&(ls[1:]!=ls[:-1]);be=es[1:][m];V=V.copy()
    for it in range(14):
        ac=np.zeros_like(V);ct=np.zeros(len(V))
        for a,b in((0,1),(1,0)):np.add.at(ac,be[:,a],V[be[:,b]]);np.add.at(ct,be[:,a],1)
        i=ct>=2;V[i]=.5*V[i]+.5*ac[i]/ct[i][:,None]
    # normals of ellipsoid-ish profile
    e=1e-3;u=V[:,1]/HL;dr=(prof(np.clip(u+e,-1,1))-prof(np.clip(u-e,-1,1)))/(2*e*HL);rr=np.hypot(V[:,0],V[:,2])+1e-9
    n=np.stack([V[:,0]/rr,-np.clip(dr,-1e3,1e3),V[:,2]/rr],-1);n/=np.linalg.norm(n,axis=1)[:,None];n[rr<1e-6]=np.sign(V[rr<1e-6])*[0,1,0]
    Vs=[];Ts=[];Ls=[];Uv=[];k=0
    for s in range(S):
        t=T[l==s]
        if len(t)<1:continue
        uq,inv=np.unique(t,return_inverse=True);t=inv.reshape(-1,3);m=len(uq)
        e=np.sort(np.concatenate([t[:,[0,1]],t[:,[1,2]],t[:,[2,0]]]),1);ed=np.concatenate([t[:,[0,1]],t[:,[1,2]],t[:,[2,0]]])
        _,ix,ct=np.unique(e,axis=0,return_index=True,return_counts=True);b=ed[ix[ct==1]]
        P=V[uq];I=P-n[uq]*.04
        tt=np.concatenate([t[:,::-1],t+m,np.stack([b[:,0],b[:,1],b[:,1]+m],-1),np.stack([b[:,0],b[:,1]+m,b[:,0]+m],-1)])
        Vs.append(np.concatenate([P,I]));Ts.append(tt+k);Ls.append(np.full(2*m,s));k+=2*m
    return np.concatenate(Vs),np.concatenate(Ts),np.concatenate(Ls)
def shardpos(V,L,fr):
    s0=D['sh'][0];sh=D['sh'][fr];q=V+C0-s0[L,:3];R=sh[L,3:].reshape(-1,3,3);return sh[L,:3]+np.einsum('nij,nj->ni',R,q)
def surf(x,h_=.07,sig=1.45,lev=.45,sp=.1):
    lo=x.min(0)-.5;lo[2]=min(lo[2],-.3);n=np.ceil((x.max(0)+.5-lo)/h_).astype(int);q=(x-lo)/h_-.5;b=np.floor(q).astype(int);fr=q-b;G=np.zeros(n+1,'f4')
    for a in range(8):
        o=np.array([a>>2&1,a>>1&1,a&1]);w=np.prod(np.where(o,fr,1-fr),1);np.add.at(G,tuple((b+o).T),w)
    G=gaussian_filter(G,(sig,sig,min(sig,1.5)))/(h_/sp)**3
    v,t,_,_=marching_cubes(G,lev);return v*h_+lo+.5*h_,t
def smooth(v,t,it=6):
    from scipy.sparse import coo_matrix
    e=np.concatenate([t[:,[0,1]],t[:,[1,2]],t[:,[2,0]]]);n=len(v);A=coo_matrix((np.ones(len(e)*2),(np.r_[e[:,0],e[:,1]],np.r_[e[:,1],e[:,0]])),(n,n)).tocsr();A.data[:]=1;d=np.asarray(A.sum(1)).ravel()[:,None]
    for i in range(it):
        for l in(.5,-.52):v=v+l*(A@v/d-v)
    return v
def frame(k):
    e=max(0,1-k/14)**1.5
    x=D['x'][k];x0=x.copy();x0[:,2]-=FL;w,tw=surf(x0[h['t']==0],sig=3.0-1.6*e,lev=.30+.5*e);y,ty=surf(x0[h['t']==1],sig=2.6-1.2*e,lev=.42+.3*e)
    w=smooth(w,tw,30);y=smooth(y,ty,25);w[:,2]=np.maximum(w[:,2],-.02);y[:,2]=np.maximum(y[:,2],.02)
    return w.astype('f4'),tw.astype('i4'),y.astype('f4'),ty.astype('i4')
if __name__=='__main__':
    os.makedirs('m',exist_ok=True);from multiprocessing import Pool
    V,T,L=shell();np.savez('m/shell.npz',V=V.astype('f4'),T=T,L=L);E=eggmesh();np.savez('m/egg.npz',V=E[0],T=E[1])
    def job(k):
        w,tw,y,ty=frame(k);p=shardpos(V,L,k);p[:,2]-=FL;np.savez(f'm/f{k:03d}.npz',w=w,tw=tw,y=y,ty=ty,s=p.astype('f4'));return k,len(w),float(w[:,0].min()),float(w[:,0].max()),float(p[:,2].min())
    ks=eval(sys.argv[1]) if len(sys.argv)>1 else range(len(D))
    with Pool(4) as p:
        for r in p.imap(job,ks):
            if r[0]%10==0:print(r,flush=True)
