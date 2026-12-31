# continue the hot-water slab at 363 K (freshly poured tea), recording everything until a molecule really evaporates
import sys,time,numpy as np,openmm as mm; sys.path.insert(0,'src'); from liquid import *
D=np.load('sim/liquid_langevin.npy',mmap_mode='r'); k0=int(sys.argv[1]); ohh=np.array(D[k0],float); n=len(ohh); P=(93.2,.31589,.5564,.01546); s=water_system(n,[3.6,3.6,10.],*P)
it=mm.LangevinMiddleIntegrator(363,2,.002); it.setRandomNumberSeed(11); c=mm.Context(s,it,mm.Platform.getPlatform('CPU'),{'Threads':'4'}); c.setPositions(with_m(ohh,P[3])); c.applyConstraints(1e-6); c.setVelocitiesToTemperature(363,5); it.step(3000)
st=c.getState(getPositions=True,getVelocities=True); it=mm.VerletIntegrator(.002); it.setConstraintTolerance(1e-6); c=mm.Context(s,it,mm.Platform.getPlatform('CPU'),{'Threads':'4'}); c.setPositions(st.getPositions()); c.setVelocities(st.getVelocities())
idx=np.array([k for k in range(4*n) if k%4!=3]); B=[]; ev=None; t=time.time()
while len(B)<40000:
    it.step(4); X=c.getState(getPositions=True).getPositions(asNumpy=True)._value[idx].reshape(n,3,3).astype(np.float32); B.append(X); f=len(B)
    if f%25==0 and ev is None:
        cm=X[:,0,2].mean(); d=X[:,0,2]-5; q=np.where((np.abs(d)>3.35)&(np.abs(d)<4.6))[0]
        for i in q:
            y=B[-min(f,1400)][i,0,2]-5; w=X[i,0,2]-B[-25][i,0,2]
            if f>2700 and abs(y)<2.7 and w*d[i]>0: ev=(f,int(i),float(np.sign(d[i]))); print('EVENT',ev,flush=True)
        if len(q) and ev is None: print('early',f,q,flush=True)
    if f%1000==0: g=c.getState(getEnergy=True); print(f,round(time.time()-t),'E',round(g.getPotentialEnergy()._value+g.getKineticEnergy()._value,1),flush=True)
    if ev and f>ev[0]+620: break
np.save('sim/liquid_ev.npy',np.stack(B)); print('done',ev,flush=True)
