import numpy as np
from scipy import constants as C
from scipy.special import exp1
from scipy.optimize import minimize_scalar
from scipy.spatial.distance import cdist
a0=C.physical_constants['Bohr radius'][0];Ry=C.physical_constants['Rydberg constant'][0];rp=C.physical_constants['proton rms charge radius'][0];mr=C.m_p/C.m_e
print('a0',a0,'rp',rp,'a0/rp',a0/rp,'| 1cm marble -> m',.005*a0/rp,'fields(109.7)',.005*a0/rp/109.73,'16mm ->',.008*a0/rp)
print('proton mass share %',100*mr/(mr+1))
R=Ry/(1+1/mr);print('Lyman series nm',[round(1e9/(R*(1-1/n**2)),2) for n in(2,3,4,5)],'limit',round(1e9/R,2))
lam=1/(R*.75);w=2*np.pi*C.c/lam;print('freq Hz',w/2/np.pi,'slowdown at 7.6 rad/s',w/7.6)
# 2p lifetime: Einstein A with <1s|z|2p0> = 2^7.5/3^5 a0 (numerical radial integral)
r=np.linspace(1e-6,60,400001);dr=r[1]-r[0];R1=2*np.exp(-r);R2=r*np.exp(-r/2)/np.sqrt(24);I=np.sum(R1*R2*r**3)*dr;z=I/np.sqrt(3)*a0
A=w**3*C.e**2*z**2/(3*np.pi*C.epsilon_0*C.hbar*C.c**3);print('tau 2p ns',1e9/A)
for L in(650,532,460):
  k=2*np.pi/(L*1e-9);w1=C.c*k;al=0
  # polarisability, static 4.5 a0^3
  s=8*np.pi/3*k**4*(4.5*a0**3)**2;print(L,'Rayleigh/geometric',s/(np.pi*a0**2))
print('550nm / (2 a0)',550e-9/2/a0,' range',380e-9/2/a0,750e-9/2/a0)
# Heitler-London-Wang H2, closed forms
g=np.euler_gamma
def parts(w):
  S=np.exp(-w)*(1+w+w*w/3);Sp=np.exp(w)*(1-w+w*w/3);k=np.exp(-w)*(1+w);j=1/w-np.exp(-2*w)*(1+1/w);T=(1+2*S*(k-S/2))/(1+S*S)
  J=1/w-np.exp(-2*w)*(1/w+11/8+3*w/4+w*w/6);K=.2*(-np.exp(-2*w)*(-25/8+23*w/4+3*w*w+w**3/3)+6/w*(S*S*(g+np.log(w))-Sp*Sp*exp1(4*w)+2*S*Sp*exp1(2*w)))
  V=(-(2+2*j)-4*S*k+J+K)/(1+S*S)+1/w;return T,V
def E(z,R):T,V=parts(z*R);return z*z*T+z*V
rows=[]
for Rr in(.6,.7,.8,1,1.2,1.4,1.42,1.6,2,2.5,3,4,5,7):
  o=minimize_scalar(lambda z:E(z,Rr),bounds=(.8,1.9),method='bounded');rows.append((Rr,o.x,(o.fun+1)*27.2114))
print('R zeta E-2E_H(eV)');[print('%.2f %.4f %.3f'%q) for q in rows]
o=minimize_scalar(lambda R:minimize_scalar(lambda z:E(z,R),bounds=(.8,1.9),method='bounded').fun,bounds=(1,2),method='bounded');print('Re a0',o.x,'pm',o.x*a0*1e12,'De eV',-(o.fun+1)*27.2114)
# water MD
M=np.fromfile('out/md.bin','f4').reshape(-1,1536,3);L=2.486;O=M[::40,::3];h=np.zeros(120);b=np.linspace(0,1.2,121)
for f in O:
  d=f[:,None]-f[None];d-=L*np.round(d/L);d=np.sqrt((d**2).sum(-1))[np.triu_indices(512,1)];h+=np.histogram(d,b)[0]
rc=(b[1:]+b[:-1])/2;gr=h/len(O)/(512*511/2)*L**3/(4*np.pi*rc**2*.01);i=gr.argmax();m=i+gr[i:i+12].argmin();n=512/L**3
print('gOO peak',rc[i],gr[i],'min',rc[m],'coord',(gr[:m]*4*np.pi*rc[:m]**2*.01*n).sum())
V=(M[2:,0::3]-M[:-2,0::3])/(10e-3);ac=[(V[:-k or None]*V[k:]).sum(-1).mean() for k in range(0,100,2)];ac=np.array(ac)/ac[0];print('O VACF first zero fs',5*2*np.argmax(ac<0))
u=M[:,1::3]-M[:,0::3];u/=np.linalg.norm(u,axis=-1,keepdims=True);om=np.linalg.norm(u[1:]-u[:-1],axis=-1);du=u[2:]-u[:-2];c=[(du[:-k or None]*du[k:]).sum(-1).mean() for k in range(0,40)];print('OH reorientation reversal: first zero fs',5*np.argmax(np.array(c)<0))
