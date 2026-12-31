import numpy as np
NR,NZ,D=300,1000,6.
g=np.memmap('cache/cl_gas.f32','f4','r').reshape(-1,NR,NZ,3);L=np.loadtxt('cache/cl_log.txt')
R=(np.arange(NR)+.5)*D;z=-3000+(np.arange(NZ)+.5)*D
for s in (30,36,39,40,41,42,43,44,45,46,47,48,50):
    a=np.array(g[s]);rho,T,tr=a[...,0],a[...,1],a[...,2]
    m=2*np.pi*R[:,None]*D*D*rho;e=m*rho*np.sqrt(np.maximum(T,0));c=R<250
    ax=lambda q:(q*z)[c].sum()/q[c].sum()
    def pk(q):# projected on axis: integrate |y|
        S=q[:60].sum(0);S=np.convolve(S,np.ones(9)/9,'same');return z[S.argmax()]
    em=rho**2*np.sqrt(np.maximum(T,0))
    mb,ma=m*tr,m*(1-tr)
    print(int(s),L[s,1:].astype(int),'mass-ctr main %d bullet %d'%(ax(ma),ax(mb)),'med bullet %d'%z[np.searchsorted(np.cumsum(mb[c].sum(0)),.5*mb[c].sum())],'med main %d'%z[np.searchsorted(np.cumsum(ma[c].sum(0)),.5*ma[c].sum())],'Xpk bullet %d main %d'%(pk(em*tr**2),pk(em*(1-tr)**2)),'gas total',int(m.sum()))
