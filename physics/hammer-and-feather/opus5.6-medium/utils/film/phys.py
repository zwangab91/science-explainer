"""Falling bodies with air. Hammer/ball: quadratic drag. Feather/paper: quasi-steady falling-plate model
(form of Andersen, Pesavento & Wang, J. Fluid Mech. 541, 2005) with finite-plate drag (Cd 1.3 broadside, 0.1 edge-on)."""
import numpy as np
g=9.81;gM=1.625;RHO=1.20
def drag_fall(m,A,Cd,h,rho=RHO,g=g,dt=1e-4):
    v=y=t=0.;T=[(0,0,0)]
    while y<h: v+=(g-.5*rho*Cd*A*v*v/m)*dt;y+=v*dt;t+=dt;T.append((t,y,v))
    return np.array(T)
def plate(m,l,s,h,th0,rho=RHO,g=g,dt=1e-4,om0=0.,CT=1.0,tmax=20):
    a=l/2;M=m/s;I=M*l*l/12;m11=.02*np.pi*rho*a*a;m22=np.pi*rho*a*a;Ia=np.pi*rho*a**4/8
    x=y=0.;u=v=0.;th=th0;om=om0;t=0;o=[]
    A,B,CR,mu=.7,.6,np.pi*.5,.2
    while -y<h and t<tmax:
        V=np.hypot(u,v)+1e-9;G=-CT*l*u*v/V+CR*l*l*om*.5
        k=.5*rho*l*(A-B*(u*u-v*v)/V**2)*V
        du=((M+m22)*om*v-rho*G*v-M*g*np.sin(th)-k*u)/(M+m11)
        dv=(-(M+m11)*om*u+rho*G*u-M*g*np.cos(th)-k*v)/(M+m22)
        do=((m11-m22)*u*v-np.pi*rho*a**4*(V/l*mu+mu*abs(om))*om)/(I+Ia)
        u+=du*dt;v+=dv*dt;om+=do*dt;th+=om*dt
        vx=u*np.cos(th)-v*np.sin(th);vy=u*np.sin(th)+v*np.cos(th);x+=vx*dt;y+=vy*dt;t+=dt;o.append((t,x,-y,th,-vy))
    return np.array(o)
HAM=dict(m=1.32,A=.39*.03+.15*.03,Cd=1.1)     # side-on
FE=dict(m=.00119,l=.050,s=.315*.8)            # measured falcon primary 31.5 cm, 1.19 g (ALSJ); mean chord 5 cm, 80% of rectangle
PA=dict(m=.080*.0624,l=.210,s=.297)
BALL=dict(m=.080*.0624,A=np.pi*.035**2,Cd=.6)
if __name__=='__main__':
    for n,h in(('1.15',1.15),('1.5',1.5)):
        print(n,'vac',np.sqrt(2*h/g),'hammer',drag_fall(**HAM,h=h)[-1],'ball',drag_fall(**BALL,h=h)[-1])
        for th in(.1,.3,.6): 
            r=plate(**FE,h=h,th0=th);q=plate(**PA,h=h,th0=th*.5);print('  feather',th,r[-1],'x',r[:,1].min(),r[:,1].max(),'th',r[:,3].min(),r[:,3].max(),'| paper',q[-1],q[:,1].min(),q[:,1].max(),q[:,3].min(),q[:,3].max())
    for f in(1,.1,.01,0): r=plate(**FE,h=1.15,th0=.25,rho=max(RHO*f,1e-9));print('air',f,r[-1],'hammer',drag_fall(**HAM,h=1.15,rho=RHO*f)[-1])
    print('moon',np.sqrt(2*1.15/gM),gM*np.sqrt(2*1.15/gM),'shift/proton',1.32/7.346e22*1.15/(2*.8414e-15),'ratio',1.32/.00119,'g ratio',g/gM)
    print('feather terminal broadside',np.sqrt(2*FE['m']*g/(RHO*1.3*FE['l']*FE['s'])))
