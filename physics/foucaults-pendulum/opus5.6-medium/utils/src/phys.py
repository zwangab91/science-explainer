"""Foucault's pendulum from first principles: the full equations of motion of a ball on a wire, seen from the turning floor.
x east, y north, z up. Forces: gravity (plumb-line g), wire, Coriolis. No small-angle step, no precession put in by hand."""
import numpy as np,json
from numba import njit
OM=7.2921159e-5;SID=2*np.pi/OM;R2=np.pi/180
@njit
def acc(r,v,L,g,wy,wz):
    # r from hook; Coriolis -2 w x v, w=(0,wy,wz); wire keeps |r|=L
    ax=-2*(wy*v[2]-wz*v[1]);ay=-2*(wz*v[0]);az=-2*(-wy*v[0])-g
    lam=(ax*r[0]+ay*r[1]+az*r[2]+v[0]**2+v[1]**2+v[2]**2)/(L*L)
    return np.array([ax-lam*r[0],ay-lam*r[1],az-lam*r[2]])
@njit
def run(L,g,lat,x0,T,dt):
    wy=OM*np.cos(lat);wz=OM*np.sin(lat);r=np.array([x0,0.,-np.sqrt(L*L-x0*x0)]);v=np.zeros(3);n=int(T/dt);out=np.zeros((n,3))
    for i in range(n):
        out[i]=r
        k1=acc(r,v,L,g,wy,wz);r2=r+dt/2*v;v2=v+dt/2*k1;k2=acc(r2,v2,L,g,wy,wz);r3=r+dt/2*v2;v3=v+dt/2*k2;k3=acc(r3,v3,L,g,wy,wz);r4=r+dt*v3;v4=v+dt*k3;k4=acc(r4,v4,L,g,wy,wz)
        r=r+dt/6*(v+2*v2+2*v3+v4);v=v+dt/6*(k1+2*k2+2*k3+k4);r=r*(L/np.sqrt((r*r).sum()))
    return out
def analyse(name,L,g,latd,x0,hrs=1.):
    dt=.01;o=run(L,g,latd*R2,x0,hrs*3600,dt);rr=np.hypot(o[:,0],o[:,1]);i=np.where((rr[1:-1]>rr[:-2])&(rr[1:-1]>=rr[2:]))[0]+1
    a=np.unwrap(2*np.arctan2(o[i,1],o[i,0]))/2;t=i*dt;T=(t[-1]-t[0])/(len(t)-1)*2;rate=np.polyfit(t,a,1)[0]*3600/R2;j=np.where((rr[1:-1]<rr[:-2])&(rr[1:-1]<=rr[2:]))[0]+1
    p,q=o[j-1],o[j+1];ms=abs(p[:,0]*q[:,1]-p[:,1]*q[:,0])/np.hypot(q[:,0]-p[:,0],q[:,1]-p[:,1])   # closest approach between time steps
    th=-OM*np.sin(latd*R2)*3600/R2
    d=dict(name=name,period=round(T,3),deg_per_hour=round(rate,4),theory=round(th,4),full_turn_h=round(360/abs(rate),2) if abs(rate)>1e-2 else None,shift_per_swing_mm=round(abs(rate)*R2/3600*T*x0*1000,3),miss_centre_mm=round(ms.mean()*1000,3));print(d);return d
if __name__=='__main__':
    P=48.8462;out=[analyse('Pantheon, 6 m swing',67,9.809,P,3.),analyse('Pantheon, 2.5 m half swing',67,9.809,P,2.5),analyse('North Pole',67,9.832,90,3.),analyse('Equator',67,9.780,0,3.),analyse('South Pole 2001, 33 m',33,9.82,-90,1.)]
    s=np.sin(P*R2);print('floor speed km/h',OM*6378137*np.cos(P*R2)/np.sqrt(1-.00669438*s*s)*3.6,'sidereal h',SID/3600,'full turn Paris h',SID/3600/s,'turn per 24 h',OM*86400*s/R2,'per lap',360*s)
    # steering of a car driven round a circle of latitude: carry a direction without turning it (parallel transport) and compare
    for la in(0,P,80,85):
        n=20000;th=np.linspace(0,2*np.pi,n+1);c,z=np.cos(la*R2),np.sin(la*R2);p=np.stack([c*np.cos(th),c*np.sin(th),0*th+z],1);e=np.stack([-np.sin(th),np.cos(th),0*th],1);d=e[0].copy();tot=0;pa=0
        for k in range(1,n+1):
            d=d-p[k]*(d@p[k]);d/=np.linalg.norm(d);nn=np.cross(p[k],e[k]);a=np.arctan2(d@nn,d@e[k]);tot+=(a-pa+np.pi)%(2*np.pi)-np.pi;pa=a
        print('lat',la,'steering per lap',-tot/R2,'360 sin lat',360*z)
    json.dump(out,open('phys.json','w'),indent=1)
