"""First-principles GPS relativity check with the real 31+1-satellite almanac (FAA archive, GPS week 2413).
Clock rate vs a clock on the geoid (weak field): dtau/dt-1 = -v^2/2c^2 - GM/(rc^2) + W0/c^2"""
import numpy as np, json
c=299792458.;GM=3.986004418e14;We=7.2921151467e-5;W0=62636856.0;RE=6378137.
A=np.loadtxt('alm.csv',delimiter=',');toa=405504.
e,inc,Od,sA,O0,w,M0=A[:,1:].T;a=sA**2;n=np.sqrt(GM/a**3)
def orb(t):
    t=np.asarray(t,float);M=M0+n*(t-toa);E=M.copy()
    for _ in range(12):E=E-(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    nu=np.arctan2(np.sqrt(1-e*e)*np.sin(E),np.cos(E)-e);r=a*(1-e*np.cos(E));u=nu+w
    Om=O0+(Od-We)*(t-toa)-We*toa;x,y=r*np.cos(u),r*np.sin(u)
    return np.stack([x*np.cos(Om)-y*np.cos(inc)*np.sin(Om),x*np.sin(Om)+y*np.cos(inc)*np.cos(Om),y*np.sin(inc)],1),E,r
rate=W0/c**2-1.5*GM/(a*c*c)            # secular
per=lambda E:-2*np.sqrt(GM*a)/c**2*e*np.sin(E)   # rate=-(2GM/c^2)(1/r-1/a) -> integral -(2/c^2)sqrt(GM a) e sinE: behind after perigee (IS-GPS-200 F<0)
if __name__=='__main__':
    am=26559710.;v2=GM/am
    print('orbit radius',am/1e3,'altitude',(am-RE)/1e3,'speed',np.sqrt(v2),'period h',2*np.pi*np.sqrt(am**3/GM)/3600)
    D=86400e6;gr=(W0-GM/am)/c**2;sr=-v2/2/c**2
    print('height part us/day',gr*D,'speed part (inertial frame)',sr*D,'net',(gr+sr)*D,'x1e-10',(gr+sr)*1e10,'km/day',(gr+sr)*86400*c/1e3)
    print('ground spin already in W0; factory MHz',10.23*(1-(gr+sr)))
    # numeric proper-time integration as an independent check for the most eccentric satellite
    k=6;ts=np.linspace(0,2*np.pi/n[k],200001);MM=n[k]*ts;E=MM.copy()
    for _ in range(12):E=E-(E-e[k]*np.sin(E)-MM)/(1-e[k]*np.cos(E))
    r=a[k]*(1-e[k]*np.cos(E));v2=GM*(2/r-1/a[k]);f=W0/c**2-v2/2/c**2-GM/r/c**2
    I=np.concatenate([[0],np.cumsum((f[1:]+f[:-1])/2*np.diff(ts))]);wob=I-rate[k]*ts
    fw=-2*np.sqrt(GM*a[k])/c**2*e[k]*np.sin(E);print('signed check: numeric minus formula, max ns',np.abs(wob-fw).max()*1e9,'quarter orbit after perigee',wob[50000]*1e9);assert np.abs(wob-fw).max()<1e-11
    print('PRN7 e',e[k],'wobble ns',wob.min()*1e9,wob.max()*1e9,'formula',2*np.sqrt(GM*a[k])/c**2*e[k]*1e9,'m',np.abs(wob).max()*c)
lat,lon=np.radians(40.758),np.radians(-73.9855)
N=RE/np.sqrt(1-.00669438*np.sin(lat)**2);P=np.array([N*np.cos(lat)*np.cos(lon),N*np.cos(lat)*np.sin(lon),N*(1-.00669438)*np.sin(lat)])
up=np.array([np.cos(lat)*np.cos(lon),np.cos(lat)*np.sin(lon),np.sin(lat)]);ea=np.array([-np.sin(lon),np.cos(lon),0]);no=np.cross(up,ea)
def flight(P,t,f):      # exact signal flight incl. earth rotation during flight; f(t_tx)-> sat pos ecef at tx
    tau=np.full(len(a),.075)
    for _ in range(5):
        S=f(t-tau);th=We*tau;R=np.stack([S[:,0]*np.cos(th)+S[:,1]*np.sin(th),-S[:,0]*np.sin(th)+S[:,1]*np.cos(th),S[:,2]],1);tau=np.linalg.norm(R-P,axis=1)/c
    return tau
def satpos(tt): return np.stack([orb(np.full(len(a),x) if np.ndim(x)==0 else x)[0][i] for i,x in enumerate(tt)]) if 0 else orb(tt)[0]
def solve(rho,stamp,vis,clock=True):
    """what a receiver does: evaluates broadcast orbits at the stamped time, finds position (+own clock)"""
    S=orb(stamp)[0];x=P+np.array([3e3,-2e3,1e3]);b=0.
    for _ in range(10):
        d=np.linalg.norm(S-x,axis=1);th=We*d/c
        Q=np.stack([S[:,0]*np.cos(th)+S[:,1]*np.sin(th),-S[:,0]*np.sin(th)+S[:,1]*np.cos(th),S[:,2]],1)
        d=np.linalg.norm(Q-x,axis=1);H=np.c_[(x-Q)/d[:,None],np.ones(len(d))];y=rho-d-b
        if not clock:H=H[:,:3]
        s=np.linalg.lstsq(H[vis],y[vis],rcond=None)[0];x=x+s[:3];b=b+(s[3] if clock else 0)
    q=x-P;return np.array([q@ea,q@no,q@up]),b
def fix(t,days,sec=True,ecc=True,clock=True,k3=False):
    tau=flight(P,t,lambda tt:orb(tt)[0]);tx=t-tau;S,E,_=orb(tx)
    off=(rate*days*86400 if sec else 0)+(per(E) if ecc else 0)
    los=S-P;el=np.degrees(np.arcsin(los@up/np.linalg.norm(los,axis=1)));vis=el>10
    if k3:vis=np.isin(np.arange(len(a)),np.argsort(-el)[:3])
    stamp=tx+off;return *solve(c*(t-stamp),stamp,vis,clock),vis.sum()
if __name__=='__main__':
    t=toa
    p=fix(t,0,False,False);print('control (no error) m',p[0].round(5),'sats',p[2])
    for d in(1,7,30,365):
        q,b,_=fix(t,d,True,False);print(d,'days common only: E,N,U m',q.round(3),'receiver clock us',-b/c*1e6)
    q,b,_=fix(t,1,True,False,clock=False);print('1 day, phone trusts own clock: km',q/1e3,'size',np.linalg.norm(q)/1e3)
    T=toa+np.arange(0,86400,120.);X=np.array([fix(x,0,False,True)[0] for x in T]);h=np.hypot(X[:,0],X[:,1])
    print('eccentric term ignored over a day: horizontal mean/95/max',h.mean(),np.percentile(h,95),h.max(),'vertical max',np.abs(X[:,2]).max(),'3D max',np.linalg.norm(X,axis=1).max())
    Y=np.array([fix(x,1+(x-toa)/86400,True,True)[0] for x in T[::6]]);h=np.hypot(Y[:,0],Y[:,1]);print('all relativity ignored, day 2, no uploads: horiz mean/max',h.mean(),h.max(),'vert max',np.abs(Y[:,2]).max())
    json.dump(dict(t=(T-toa).tolist(),e=X[:,0].round(3).tolist(),n=X[:,1].round(3).tolist(),u=X[:,2].round(3).tolist()),open('wander.json','w'))
    S,E,_=orb(toa);json.dump(dict(n=len(a)),open('n.json','w'))
    print('radius spread km',a.min()/1e3,a.max()/1e3,'speed',np.sqrt(GM/a.mean()))
