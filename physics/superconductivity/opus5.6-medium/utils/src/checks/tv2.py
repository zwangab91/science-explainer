from phys import *
L,a=.022,.003
for Br,rho in((.5,5500),(.65,6000)):
  for Ri,ang in((.034,1.02),(.034,1.2),(.040,1.0)):
    M=Br/mu0;m=rho*np.pi*a*a*L;pr,z0=dish(Ri,.003,ang);b=Bowl(pr,40);h,F=equil(b,L,a,M,m,np.linspace(-.014,.016,31));q,x=magnet(L,a,M,h);o=[]
    for ax in(0,1):
        y=x.copy();y[:,ax]+=.002;b.solve(q,y);f=mu0*(q[:,None]*b.H(y)).sum(0);o.append(f[ax]/m/g)
    t=.1;y=x-[0,0,h];y=np.stack([y[:,0]*np.cos(t)-y[:,2]*np.sin(t),y[:,1],y[:,0]*np.sin(t)+y[:,2]*np.cos(t)],1);b.solve(q,y+[0,0,h]);f=mu0*q[:,None]*b.H(y+[0,0,h]);tq=(y[:,0]*f[:,2]-y[:,2]*f[:,0]).sum()/(m*g*L)
    b.solve(q,x);Hs=np.linalg.norm(b.H(b.c+b.n*1.2e-3,q,x),axis=1)*mu0*1e3
    print(Br,Ri,ang,'h %.2f clear %.2f'%(h*100,(h-(z0-Ri))*100),'side',np.round(o,3),'tilt-up torque(+up end) %.4f'%tq,'B',Hs.max())
