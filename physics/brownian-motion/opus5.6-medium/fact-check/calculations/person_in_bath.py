import numpy as np
k=1.380649e-23;T=310.;
for T,eta,name in((293.15,1.0e-3,'20C'),(310.,0.69e-3,'37C')):
  m=70.;rho=1000.;a=(3*m/(4*np.pi*985))**(1/3)
  for ms,l in((m,'bare'),(1.5*m,'with added mass')):
    v=np.sqrt(k*T/ms);tau=ms/(6*np.pi*eta*a);D=k*T/(6*np.pi*eta*a)
    f=np.sqrt(2*D*1.);ex=np.sqrt(2*D*(1-tau*(1-np.exp(-1/tau))))
    print(name,l,'a=%.3f tau=%.2f h  v1d=%.2e m/s; 1 s: exact1D %.2e mm, 2D %.2e, 3D %.2e; film formula %.2e mm ratio %.0f'%(a,tau/3600,v,ex*1e3,ex*1e3*2**.5,ex*1e3*3**.5,f*1e3,f/ex))
