# Evaporation path by microscopic reversibility: a thermal vapour molecule condenses under energy-conserving dynamics; at equilibrium
# the time-reversed trajectory is an equally probable evaporation event (the basis of path-sampling studies of evaporation).
import sys,time,numpy as np,openmm as mm; sys.path.insert(0,'src'); from liquid import *
D=np.load('sim/liquid.npy',mmap_mode='r'); ohh=np.array(D[16980],float); n=len(ohh); P=(93.2,.31589,.5564,.01546); s=water_system(n,[3.6,3.6,10.],*P); rng=np.random.default_rng(5); kT=.0083144626*363
it=mm.LangevinMiddleIntegrator(363,2,.002); it.setRandomNumberSeed(int(sys.argv[1])); c=mm.Context(s,it,mm.Platform.getPlatform('CPU'),{'Threads':'4'}); c.setPositions(with_m(ohh,P[3])); c.applyConstraints(1e-6); c.setVelocitiesToTemperature(363,5); it.step(2000)
st=c.getState(getPositions=True,getVelocities=True); p=st.getPositions(asNumpy=True)._value.copy().reshape(n,4,3); v=st.getVelocities(asNumpy=True)._value.copy().reshape(n,4,3)
me=int(np.argmax(p[:,0,2])); p[me]+=np.array([1.8,1.8,8.6])-p[me,0]; vz=-np.sqrt(-2*kT/18.015*np.log(rng.uniform())); vc=(v[me,0]*15.999+v[me,1]*1.008+v[me,2]*1.008)/18.015; new=np.array([*(rng.normal(size=2)*np.sqrt(kT/18.015)),vz]); v[me,:3]+=new-vc
c.setPositions(p.reshape(-1,3)); c.setVelocities(v.reshape(-1,3)); it2=None
# energy-conserving, time-reversible velocity Verlet for the recorded part
vv=mm.VerletIntegrator(.002); c2=mm.Context(s,vv,mm.Platform.getPlatform('CPU'),{'Threads':'4'}); c2.setPositions(p.reshape(-1,3)); c2.setVelocities(v.reshape(-1,3)); idx=np.array([k for k in range(4*n) if k%4!=3]); B=[];t=time.time(); E=[]
for f in range(4200):
    vv.step(4); g=c2.getState(getPositions=True,getEnergy=f%500==0); B.append(g.getPositions(asNumpy=True)._value[idx].reshape(n,3,3).astype(np.float32))
    if f%500==0: E.append(g.getPotentialEnergy()._value+g.getKineticEnergy()._value); print(f,round(time.time()-t),'E',round(E[-1],1),'z',B[-1][me,0,2],flush=True)
np.save('sim/liquid_rev.npy',np.stack(B[::-1])); print('done',me,flush=True)
