# Air at 1 atm, 290 K with water vapour: N2, O2 as rigid LJ dumbbells, water TIP4P/2005. NVE after thermalisation.
import numpy as np, openmm as mm, time; from scipy.spatial.transform import Rotation as Ro
rng=np.random.default_rng(1); L=28.; n=int(101325/(1.380649e-23*290)*(L*1e-9)**3); nw=30; no=int(.21*(n-nw)); kind=np.array([2]*nw+[1]*no+[0]*(n-nw-no)); print(n)
s=mm.System(); nb=mm.NonbondedForce(); nb.setNonbondedMethod(nb.CutoffPeriodic); nb.setCutoffDistance(1.2); nb.setUseSwitchingFunction(True); nb.setSwitchingDistance(1.0); nb.setReactionFieldDielectric(1)
pos=[];ids=[];g=int(np.ceil(n**(1/3))); G=rng.permutation(np.stack(np.meshgrid(*[np.arange(g)]*3),-1).reshape(-1,3))[:n]*(L/g)+rng.uniform(0,1,(n,3)); R_=Ro.random(n,random_state=2)
r=.09572;th=np.radians(52.26);dOM=.01546;a=dOM/(r*np.cos(th))
for i,k in enumerate(kind):
    if k==2:
        q=[s.addParticle(m) for m in(15.999,1.008,1.008,0)]; s.addConstraint(q[0],q[1],r);s.addConstraint(q[0],q[2],r);s.addConstraint(q[1],q[2],2*r*np.sin(th)); s.setVirtualSite(q[3],mm.ThreeParticleAverageSite(*q[:3],1-a,a/2,a/2))
        nb.addParticle(0,.31589,93.2*.0083144626);nb.addParticle(.5564,.1,0);nb.addParticle(.5564,.1,0);nb.addParticle(-1.1128,.1,0)
        for x in range(4):
            for y in range(x): nb.addException(q[x],q[y],0,.1,0)
        p=np.array([[0,0,0],[r*np.sin(th),0,r*np.cos(th)],[-r*np.sin(th),0,r*np.cos(th)],[0,0,dOM]]); ids.append([q[0],q[1],q[2]])
    else:
        d,sg,ep,m=((.1098,.331,36,14.007),(.1208,.305,54.4,15.999))[k]; q=[s.addParticle(m) for _ in(0,1)]; s.addConstraint(*q,d); nb.addException(*q,0,.1,0)if 0 else None
        for _ in(0,1): nb.addParticle(0,sg,ep*.0083144626)
        nb.addException(*q,0,.1,0); p=np.array([[-d/2,0,0],[d/2,0,0]]); ids.append([q[0],q[1],q[1]])
    pos.append(R_[i].apply(p)+G[i])
s.addForce(nb); s.setDefaultPeriodicBoxVectors(mm.Vec3(L,0,0),mm.Vec3(0,L,0),mm.Vec3(0,0,L)); it=mm.LangevinMiddleIntegrator(290,1,.002)
C=mm.Context(s,it,mm.Platform.getPlatform('CPU'),{'Threads':'4'}); C.setPositions(np.concatenate(pos)); mm.LocalEnergyMinimizer.minimize(C,50,50); C.setVelocitiesToTemperature(290,1); it.step(3000); it.setFriction(0)
ids=np.array(ids).ravel(); F=6000; o=np.lib.format.open_memmap('sim/gas.npy','w+',np.float32,(F,n,3,3)); t=time.time()
for f in range(F):
    it.step(25); o[f]=C.getState(getPositions=True).getPositions(asNumpy=True)._value[ids].reshape(n,3,3)
    if f%1000==0: print(f,time.time()-t,flush=True)
o.flush(); np.save('sim/gas_kind.npy',kind); print('done')
