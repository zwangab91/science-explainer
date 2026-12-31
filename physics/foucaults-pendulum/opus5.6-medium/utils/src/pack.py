"""Smooth the baked light a little along each surface and pack the hall for the browser: web/m/hall.bin + hall.json"""
import numpy as np,json,os,sys
from scipy.sparse import coo_matrix
d=np.load('hall.npz');V,N,F,M=d['V'],d['N'],d['F'].astype(int),d['M'];n=len(V)
i=np.concatenate([F[:,0],F[:,1],F[:,2]]);j=np.concatenate([F[:,1],F[:,2],F[:,0]]);A=coo_matrix((np.ones(len(i)),(i,j)),(n,n)).tocsr();A=((A+A.T)>0).astype('f4');dg=np.maximum(np.asarray(A.sum(1)).ravel(),1)[:,None]
def sm(a,k):
    a=a.astype('f4').copy();hi=np.percentile(a.max(1),99.8);a=np.minimum(a,hi)
    for _ in range(k):a=.4*a+.6*(A@a)/dg
    return a
os.makedirs('web/m',exist_ok=True);S=sys.argv[1:3];K=int(sys.argv[3]) if len(sys.argv)>3 else 3
def ld(f):
    a=np.load(f);k=len(a)
    if k<n:
        from scipy.spatial import cKDTree
        lum=a.mean(1);g=np.where(lum>.05)[0];t=cKDTree(V[g]);_,j=t.query(V[k:],8);a=np.concatenate([a,a[g][j].mean(1)*.8])
    return a
def fill(a):
    from scipy.spatial import cKDTree
    l=a.mean(1);b=l<.05;t=cKDTree(V[~b]);_,j=t.query(V[b],12);a=a.copy();a[b]=a[~b][j].mean(1)*.9;print('filled',b.sum());return a
def band(a,m):   # stone strip on the piers that lay exactly on the wall behind it while the light was computed: take the light of the mouldings beside it
    from scipy.spatial import cKDTree
    l=a.mean(1);X,Y=np.abs(V[:,0]),np.abs(V[:,1]);f=lambda x,y:(x>10.4)&(x<12.95)&(np.abs(y-7.47)<.004);b=(f(X,Y)|f(Y,X))&(V[:,2]>12.55)&(V[:,2]<15.05)
    g=lambda x,y:(x>10.4)&(x<14)&(y<7.45)&(y>6.6);q=np.where((g(X,Y)|g(Y,X))&(V[:,2]>12.55)&(V[:,2]<14.1)&(l>m))[0];_,j=cKDTree(V[q]).query(V[b],8);a=a.copy();a[b]=a[q][j].mean(1);print('band',b.sum());return a
def leak(a):   # sunlight that slipped in behind the cornice and lit its small blocks from inside
    l=a.mean(1);k=np.where((V[:,2]>12.5)&(V[:,2]<15.12),np.minimum(1,.03/np.maximum(l,1e-6)),1);return a*k[:,None]
sky=sm(band(fill(ld(S[0])),.3),K);sun=sm(band(leak(ld(S[1])),.004),K+2)
o=np.lexsort((np.arange(len(M)),M));F=F[o];M=M[o];gr=[[int(m),int(np.searchsorted(M,m)*3),int((M==m).sum()*3)] for m in np.unique(M)]
def h(a):return np.asarray(a,'f2')
b=[V.astype('f4').tobytes(),np.clip(np.round(N*32767),-32767,32767).astype('i2').tobytes(),h(np.c_[sky,np.ones(n)]).tobytes(),h(np.c_[sun,np.ones(n)]).tobytes(),F.astype('u4').tobytes()]
# pad the normals to 4-byte alignment
if len(b[1])%4:b[1]+=b'\0'*2
off=np.cumsum([0]+[len(x) for x in b]).tolist();open('web/m/hall.bin','wb').write(b''.join(b));json.dump(dict(n=n,f=F.size,off=off,groups=gr),open('web/m/hall.json','w'));print(sky.mean(0),sun.mean(0),off[-1])
