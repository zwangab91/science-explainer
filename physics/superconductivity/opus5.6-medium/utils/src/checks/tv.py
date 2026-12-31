import numpy as np,phys as P
from phys import *
# sphere R=1cm in field of a point charge far away ~ uniform: surface tangential max = 1.5 H0
u=np.linspace(0,np.pi,25);pr=np.array([(max(.01*np.sin(a),1e-6),-.01*np.cos(a)) for a in u]);b=Bowl(pr,30)
q=np.array([1.]);x=np.array([[0,0,1.]]);b.solve(q,x);H0=1/(4*np.pi)
print('sphere: H tangential at equator /H0',[np.linalg.norm(b.H(np.array([[.01+e,0,0]]),q,x))/H0 for e in(2e-4,5e-4,1e-3)],'expect',[1+.5*(.01/(.01+e))**3 for e in(2e-4,5e-4,1e-3)])
b=Bowl(cup(.013,.015,.026,.002),28)
for up in(1,0):
  h,F=equil(b,.015,.003,.44/mu0,.003,np.linspace(-.004,.02,25),up);print('Osorio cup, axis up' if up else 'axis level',h*100,'cm: centre; bottom end',h*100-.75)
for Br in(.38,.25):
  L,a=.020,.003;m=5000*np.pi*a*a*L
  for Ri,ang in((.034,1.02),(.030,1.2),(.026,1.4)):
    pr,z0=dish(Ri,.003,ang);b=Bowl(pr,40);hs=np.linspace(-.016,.016,33);h,F=equil(b,L,a,Br/mu0,m,hs);q,x=magnet(L,a,Br/mu0,h);o=[]
    if np.isnan(h): print(Br,Ri,ang,'no',F.max());continue
    for ax in(0,1):
        y=x.copy();y[:,ax]+=.002;b.solve(q,y);f=mu0*(q[:,None]*b.H(y)).sum(0);o.append(f[ax]/m/g)
    b.solve(q,x);Hs=np.linalg.norm(b.H(b.c+b.n*1.2e-3,q,x),axis=1)*mu0*1e3
    print(Br,Ri,ang,'m %.1f g h %.2f cm above brim, clearance to bottom %.2f'%(m*1e3,h*100,(h-(z0-Ri))*100),'side',np.round(o,3),'Bmax mT',Hs.max())
