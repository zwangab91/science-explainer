from openmm import *;from openmm.app import *;from openmm.unit import *;import numpy as np
ff=ForceField('amber14/tip3pfb.xml');m=Modeller(Topology(),[]*nanometer);m.addSolvent(ff,boxSize=Vec3(5.6,3.2,2.4)*nanometer,neutralize=False)
s=ff.createSystem(m.topology,nonbondedMethod=PME,nonbondedCutoff=.9*nanometer,constraints=None,rigidWater=True);s.addForce(MonteCarloBarostat(1*bar,288*kelvin,20))
i=LangevinMiddleIntegrator(288*kelvin,2/picosecond,.002*picoseconds);S=Simulation(m.topology,s,i,Platform.getPlatformByName('CPU'),{'Threads':'2'});S.context.setPositions(m.positions);S.minimizeEnergy(maxIterations=200);S.step(6000)
P=[]
for k in range(260):
    S.step(5);P.append(S.context.getState(getPositions=True).getPositions(asNumpy=True).value_in_unit(nanometer).astype('f4'))
b=S.context.getState().getPeriodicBoxVectors(asNumpy=True).value_in_unit(nanometer);P=np.array(P);print(P.shape,b.diagonal(),'density',P.shape[1]/3*18.015/6.022e23/(np.prod(b.diagonal())*1e-21))
np.savez('sim/md.npz',P=P,b=b.diagonal())
