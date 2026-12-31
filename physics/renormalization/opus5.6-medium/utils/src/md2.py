# water confined between two smooth walls: about three molecular layers
from openmm import *;from openmm.app import *;from openmm.unit import *;import numpy as np
ff=ForceField('amber14/tip3pfb.xml');m=Modeller(Topology(),[]*nanometer);
z=np.load('sim/md.npz');q=z['P'][-1];b=z['b'];q=q.reshape(-1,3,3);q=q-np.floor(q[:,:1]/b)*b;sl=q[abs(q[:,0,2]-1.2)<.41]-[0,0,1.2-.465];t=Topology();ch=t.addChain()
for _ in sl:
    rr=t.addResidue('HOH',ch);aa=[t.addAtom(n,Element.getBySymbol(n[0]),rr) for n in('O','H1','H2')];t.addBond(aa[0],aa[1]);t.addBond(aa[0],aa[2])
m=Modeller(t,sl.reshape(-1,3)*nanometer);print(len(sl))
gap=1.2 # wall to wall (atom centres of wall); water-accessible about 0.9 nm
m.topology.setPeriodicBoxVectors([Vec3(float(b[0]),0,0),Vec3(0,float(b[1]),0),Vec3(0,0,4.)]*nanometer)
s=ff.createSystem(m.topology,nonbondedMethod=PME,nonbondedCutoff=.9*nanometer,constraints=None,rigidWater=True)
f=CustomExternalForce('e*(2/15*(s/a)^9-(s/a)^3)+e*(2/15*(s/b)^9-(s/b)^3);a=max(z-z0,0.05);b=max(z1-z,0.05)');f.addGlobalParameter('e',2.5);f.addGlobalParameter('s',.32);f.addGlobalParameter('z0',.465-gap/2);f.addGlobalParameter('z1',.465+gap/2)
for a in m.topology.atoms():
    if a.element.symbol=='O':f.addParticle(a.index,[])
s.addForce(f);i=LangevinMiddleIntegrator(288*kelvin,2/picosecond,.002*picoseconds);S=Simulation(m.topology,s,i,Platform.getPlatformByName('CPU'),{'Threads':'2'});S.context.setPositions(m.positions);S.minimizeEnergy(maxIterations=200);i.setStepSize(.0002*picoseconds);S.step(2000);i.setStepSize(.001*picoseconds);S.step(4000);i.setStepSize(.002*picoseconds);S.step(6000)
P=[]
for k in range(330):
    S.step(5);P.append(S.context.getState(getPositions=True).getPositions(asNumpy=True).value_in_unit(nanometer).astype('f4'))
P=np.array(P);h,e=np.histogram(P[:,::3,2],40,(-.2,1.13));print(h.tolist());print(P.shape);np.savez('sim/md2.npz',P=P,b=np.array([b[0],b[1],4.]))
