import numpy as np,ctypes as ct,sys,os
HERE=os.path.dirname(os.path.abspath(__file__));S=ct.CDLL(HERE+'/shell.so')
P=lambda a:a.ctypes.data_as(ct.c_void_p);D=ct.c_double
def grad_check(X,tris,rest):pass
class Sheet:
    def __init__(s,rest,tris,Eh,nu,B,rho,Bm=None):
        s.rest=np.ascontiguousarray(rest,float);s.t=np.ascontiguousarray(tris,np.int32);s.n=len(rest);Bm=np.ones(s.n) if Bm is None else np.ascontiguousarray(Bm,float)
        S.sh_init(s.n,len(s.t),P(s.rest),P(s.t),D(Eh),D(nu),D(B),D(rho),P(Bm));s.X=np.zeros((s.n,3));s.X[:,0]=rest[:,0];s.X[:,2]=rest[:,1];s.str=np.zeros((len(s.t),4));s.e=np.zeros(2)
    def run(s,fix,X1,g,T,dt,damp=2.,bd=1e-5,ext=None):
        X0=s.X.copy();X1=np.ascontiguousarray(X1,float);ext=np.zeros((s.n,3)) if ext is None else np.ascontiguousarray(ext,float);f=np.ascontiguousarray(fix,np.int32);k=max(1,int(round(T/dt)))
        S.sh_run(P(s.X),P(f),P(X0),P(X1),P(ext),D(g),D(damp),D(bd),D(T/k),k,P(s.str),P(s.e))
R=.23;TH=np.radians(22.5);N=36
def mesh(N=N):
    pts=[];idx={}
    for i in range(N+1):
        for j in range(i+1):
            th=TH*(2*j/i-1) if i else 0;r=R*i/N;idx[i,j]=len(pts);pts.append((R-r*np.cos(th),r*np.sin(th)))
    t=[]
    for i in range(N):
        for j in range(i+1):
            t.append((idx[i,j],idx[i+1,j],idx[i+1,j+1]))
            if j<i:t.append((idx[i,j],idx[i+1,j+1],idx[i,j+1]))
    return np.array(pts),np.array(t),np.array([i for i in range(N+1) for j in range(i+1)])
# Inputs the film was made with. Because of the flaw described in shell.cpp, they do NOT describe the slice on screen:
# a correct sheet with these values hangs 13.9 cm flat and 4.5 cm curled. The shapes drawn (12.3 and 1.3 cm) fit h=2.5 mm, E=11 MPa, same weight.
h=.005;nu=.3;E_=float(os.environ.get('EMOD','1.1e6'));Eh=E_*h;B=E_*h**3/12/(1-nu**2);rho=3.4
def curl(rest,k,x0=0):
    # crust rows laid on a cylinder of curvature k (axis along the slice), edges up
    z=rest[:,1];o=np.zeros((len(rest),3));o[:,0]=rest[:,0]
    o[:,2]=np.sin(k*z)/k if abs(k)>1e-6 else z;o[:,1]=(1-np.cos(k*z))/k if abs(k)>1e-6 else 0;return o
def main():
    if len(sys.argv)>1:return cases()
    # beam check (does NOT show the flaw: a narrow strip on another mesh tests only one direction): narrow strip hanging from one end against w L^4 / 8 E I
    # (equilateral lattice, whose bending energy has an effective Poisson ratio of 1/3)
    L=.1;nx=30;dx=L/nx;nz=7;dz=dx*np.sqrt(3)/2;pts=np.array([((i+.5*(j%2))*dx,(j-3)*dz) for i in range(nx+1) for j in range(nz)]);t=[]
    for i in range(nx):
        for j in range(nz-1):
            a=i*nz+j;t+=[(a,a+1,a+nz),(a+1,a+nz+1,a+nz)] if j%2==0 else [(a,a+1,a+nz+1),(a,a+nz+1,a+nz)]
    s=Sheet(pts,np.array(t),Eh,1/3,E_*h**3/12/(1-1/9),rho);s.run(pts[:,0]<dx*1.6,s.X.copy(),9.81,1.0,8e-6,damp=12,bd=1e-6)
    w=9.81*rho;Lf=L-dx*1.25;print('beam check: sag',-s.X[-4,1]*1e3,'mm; formula',w*Lf**4/8/(E_*h**3/12)*1e3)
def cases():
    r,t,row=mesh();fix=row>=N-2;print('weight g',rho*R*R*TH*1e3)
    for K in map(float,sys.argv[1:]):
        s=Sheet(r,t,Eh,nu,B,rho)
        for u in np.linspace(0,1,11)[1:]:s.run(fix,np.where(fix[:,None],curl(r,K*u),s.X),0,.05,2.5e-5,damp=6)
        s.run(fix,s.X.copy(),9.81,1.5,2.5e-5,damp=8);camb=(1-np.cos(K*R*TH))/K if K else 0
        print('curl 1/m',K,'edge lift cm %.1f'%(camb*100),'tip drop cm %.1f'%(-s.X[0,1]*100),'max strain %.4f'%s.str[:,0].max(),'bend,stretch J',s.e)
if __name__=='__main__':main()
