# Bends the pizza mesh slightly in known ways and compares its bending energy with the exact plate formula. Shows the flaw named in shell.cpp.
from pizza_sim import *
r,t,_=mesh();A=R*R*TH;k=.05
def e(a,b,c=0):
    s=Sheet(r,t,Eh,nu,B,rho);q=r-r.mean(0);s.X[:,1]=.5*a*q[:,0]**2+.5*b*q[:,1]**2+c*q[:,0]*q[:,1]
    s.run(np.ones(s.n,bool),s.X.copy(),0,1e-6,1e-6);return s.e[0]/A/(.5*B*k*k)
a,b,ab,w=e(k,0),e(0,k),e(k,k),e(0,0,k)
print('along %.2f (exact 1)  across %.2f (exact 1)  coupling %.2f (exact %.2f)  twist %.2f (exact %.2f)'%(a,b,(ab-a-b)/2,nu,w,2*(1-nu)))
