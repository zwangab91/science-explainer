# Liquid-water slab with two free surfaces, TIP4P/2005, 353 K (hot tea). Saves O,H,H every 8 fs.
import numpy as np, openmm as mm, openmm.unit as u, sys, time
from openmm import app
def water_system(nmol, box, eps_k, sig, qH, dOM, cutoff=0.85, extra_mass=None):
    s=mm.System(); nb=mm.NonbondedForce(); nb.setNonbondedMethod(nb.PME); nb.setCutoffDistance(cutoff)
    nb.setEwaldErrorTolerance(1e-3);nb.setUseSwitchingFunction(True); nb.setSwitchingDistance(cutoff-0.1)
    eps=eps_k*0.0083144626; r=0.09572; th=np.radians(104.52); hh=2*r*np.sin(th/2); a=dOM/(r*np.cos(th/2))
    for i in range(nmol):
        o=s.addParticle(15.999);h1=s.addParticle(1.008);h2=s.addParticle(1.008);m=s.addParticle(0)
        s.addConstraint(o,h1,r);s.addConstraint(o,h2,r);s.addConstraint(h1,h2,hh)
        s.setVirtualSite(m,mm.ThreeParticleAverageSite(o,h1,h2,1-a,a/1,0) if False else mm.ThreeParticleAverageSite(o,h1,h2,1-2*(a/2),a/2,a/2))
        nb.addParticle(0,sig,eps);nb.addParticle(qH,.1,0);nb.addParticle(qH,.1,0);nb.addParticle(-2*qH,.1,0)
        for x,y in((o,h1),(o,h2),(o,m),(h1,h2),(h1,m),(h2,m)): nb.addException(x,y,0,.1,0)
    s.addForce(nb); s.setDefaultPeriodicBoxVectors(*[mm.Vec3(*v) for v in np.diag(box)])
    return s
def with_m(ohh,dOM):
    r=0.09572; th=np.radians(104.52); a=dOM/(r*np.cos(th/2))
    m=ohh[:,0]*(1-a)+a/2*(ohh[:,1]+ohh[:,2]); return np.concatenate([ohh,m[:,None]],1).reshape(-1,3)
def geom(R):  # rigid water in random orientations
    r=0.09572; t=np.radians(52.26); b=np.array([[0,0,0],[r*np.sin(t),0,r*np.cos(t)],[-r*np.sin(t),0,r*np.cos(t)]])
    return np.einsum('nij,kj->nki',R,b)
if __name__=='__main__':
    from scipy.spatial.transform import Rotation as Ro
    L=3.6; Lz=10.0; thick=4.2; n=int(32.5*L*L*thick)
    g=int(np.ceil(n**(1/3))); pts=np.stack(np.meshgrid(*[np.arange(g)]*3,indexing='ij'),-1).reshape(-1,3)[:n]*(L/g)
    pts=pts+np.array([0,0,Lz/2-L/2]); ohh=pts[:,None]+geom(Ro.random(n,random_state=1).as_matrix())
    P=(93.2,.31589,.5564,.01546); s=water_system(n,[L,L,Lz],*P)
    it=mm.LangevinMiddleIntegrator(353,5,.002); it.setRandomNumberSeed(3)
    c=mm.Context(s,it,mm.Platform.getPlatform('CPU'),{'Threads':sys.argv[1]}); c.setPositions(with_m(ohh,P[3]))
    mm.LocalEnergyMinimizer.minimize(c,50,200); c.setVelocitiesToTemperature(353,2)
    print('n',n,flush=True); t=time.time(); it.step(10000); print('20ps eq',time.time()-t,flush=True)
    it.setFriction(.1); idx=np.array([k for k in range(4*n) if k%4!=3])
    F=int(sys.argv[2]); out=np.lib.format.open_memmap('sim/liquid.npy','w+',np.float32,(F,n,3,3))
    for f in range(F):
        it.step(4); out[f]=c.getState(getPositions=True).getPositions(asNumpy=True)._value[idx].reshape(n,3,3)
        if f%500==0: print(f,time.time()-t,flush=True)
    out.flush(); print('done',flush=True)
