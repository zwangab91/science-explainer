import numpy as np,sys
# own D2Q9 single-relaxation solver; cylinder in a 14D x 7D box, periodic sides
def run(Re,D=20,U=.08,T=90):
    W,H=14*D,7*D;nu=U*D/Re;om=1/(3*nu+.5);e=np.array([(0,0),(1,0),(0,1),(-1,0),(0,-1),(1,1),(-1,1),(-1,-1),(1,-1)]);op=[0,3,4,1,2,7,8,5,6];w=np.array([4/9]+[1/9]*4+[1/36]*4)
    Y,X=np.mgrid[0:H,0:W];S=(X-3.5*D)**2+(Y-H/2+.3)**2<D*D/4
    def fe(r,u,v):
        q=1.5*(u*u+v*v);return np.array([w[k]*r*(1+3*(e[k,0]*u+e[k,1]*v)+4.5*(e[k,0]*u+e[k,1]*v)**2-q) for k in range(9)])
    f=fe(np.ones((H,W)),U*np.ones((H,W)),U*.03*np.sin(2*np.pi*Y/H));Fi=fe(np.ones((H,1)),U*np.ones((H,1)),np.zeros((H,1)));o=[]
    for t in range(int(T*D/U)):
        r=f.sum(0);u=(f*e[:,0,None,None]).sum(0)/r;v=(f*e[:,1,None,None]).sum(0)/r;g=f+om*(fe(r,u,v)-f);b=f[op];g[:,S]=b[:,S]
        for k in range(9): f[k]=np.roll(np.roll(g[k],e[k,1],0),e[k,0],1)
        f[:,:,:2]=Fi;f[:,:,-1]=f[:,:,-2]
        if t%20==0:o.append(v[H//2,int(6*D)])
    o=np.array(o[len(o)//2:])/U;o0=o-o.mean();z=np.nonzero((o0[:-1]<0)&(o0[1:]>=0))[0];St=D/U/(20*np.diff(z).mean()) if len(z)>2 else None
    print('Re',Re,'swing size',o.std(),'swings per post width',St)
run(float(sys.argv[1]))
