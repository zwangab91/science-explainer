# TIP4P/2005 water against a restrained resin-like wall, 293 K. Saves O,H,H every 1/24 ps (1 s of film = 1 ps)
import sys;sys.path.insert(0,'/root/ref/mol/src')
import numpy as np,openmm as mm,time
from scipy.spatial.transform import Rotation as Ro
from liquid import geom,with_m
Lx,Ly,Lz=3.4,3.2,6.2;wall=1.0;P=(93.2,.31589,.5564,.01546);F=int(sys.argv[1])
rng=np.random.default_rng(4)
# wall: disordered solid of united-atom carbons (sigma .37 nm), relaxed below
nw=int(38*Lx*Ly*wall);W=rng.random((nw,3))*[Lx,Ly,wall]
th=Lz-wall-.25;nm_=int(33.3*Lx*Ly*(th-.15));g=np.array([int(np.ceil(Lx/.29)),int(np.ceil(Ly/.29))]);nz=int(np.ceil(nm_/g.prod()))
pts=np.stack(np.meshgrid(np.arange(g[0])/g[0]*Lx,np.arange(g[1])/g[1]*Ly,wall+.25+np.arange(nz)/nz*(th-.1),indexing='ij'),-1).reshape(-1,3);pts=pts[rng.permutation(len(pts))[:nm_]]
ohh=pts[:,None]+geom(Ro.random(nm_,random_state=1).as_matrix())
def build(kr,W0):
    s=mm.System();nb=mm.NonbondedForce();nb.setNonbondedMethod(nb.PME);nb.setCutoffDistance(.85);nb.setEwaldErrorTolerance(1e-3);nb.setUseSwitchingFunction(True);nb.setSwitchingDistance(.75)
    r=.09572;t=np.radians(104.52);hh=2*r*np.sin(t/2);a=P[3]/(r*np.cos(t/2));eps=P[0]*.0083144626;q=P[2]
    for i in range(nm_):
        o,h1,h2,m=[s.addParticle(x) for x in(15.999,1.008,1.008,0)]
        s.addConstraint(o,h1,r);s.addConstraint(o,h2,r);s.addConstraint(h1,h2,hh);s.setVirtualSite(m,mm.ThreeParticleAverageSite(o,h1,h2,1-a,a/2,a/2))
        nb.addParticle(0,P[1],eps)
        for c in(q,q,-2*q):nb.addParticle(c,.1,0)
        for x,y in((o,h1),(o,h2),(o,m),(h1,h2),(h1,m),(h2,m)):nb.addException(x,y,0,.1,0)
    f=mm.CustomExternalForce('kr*periodicdistance(x,y,z,x0,y0,z0)^2');f.addGlobalParameter('kr',kr);[f.addPerParticleParameter(c) for c in('x0','y0','z0')]
    for w in W0:
        i=s.addParticle(14.);nb.addParticle(0,.36,.60);f.addParticle(i,list(w))
    s.addForce(nb);s.addForce(f);s.setDefaultPeriodicBoxVectors(mm.Vec3(Lx,0,0),mm.Vec3(0,Ly,0),mm.Vec3(0,0,Lz));return s
def relax(W):
    s=mm.System();nb=mm.NonbondedForce();nb.setNonbondedMethod(nb.CutoffPeriodic);nb.setCutoffDistance(.9)
    e=mm.CustomExternalForce('5000*(max(0,z-1.0)^2+max(0,-z)^2)')
    for _ in W:e.addParticle(s.addParticle(14.));nb.addParticle(0,.33,.6)
    s.addForce(nb);s.addForce(e);s.setDefaultPeriodicBoxVectors(mm.Vec3(Lx,0,0),mm.Vec3(0,Ly,0),mm.Vec3(0,0,Lz))
    c=mm.Context(s,mm.LangevinMiddleIntegrator(400,5,.001),mm.Platform.getPlatform('CPU'));c.setPositions(W);mm.LocalEnergyMinimizer.minimize(c,10,2000);c.getIntegrator().step(3000);return np.array(c.getState(getPositions=True).getPositions(asNumpy=True)._value)
W=relax(W);s=build(3000.,W);it=mm.LangevinMiddleIntegrator(293.15,5,.002)
c=mm.Context(s,it,mm.Platform.getPlatform('CPU'));c.setPositions(np.concatenate([with_m(ohh,P[3]),W]));mm.LocalEnergyMinimizer.minimize(c,50,300);c.setVelocitiesToTemperature(293,2)
t=time.time();it.setStepSize(.001);it.step(3000);it.setStepSize(.002);it.step(9000);print('n',nm_,nw,'eq',time.time()-t,flush=True)
it.setFriction(.2);it.setStepSize(1/24/21);ix=np.array([j for j in range(4*nm_) if j%4!=3]);O=np.empty((F,nm_,3,3),'f4');C=np.empty((F,nw,3),'f4')
for f in range(F):
    it.step(21);x=c.getState(getPositions=True).getPositions(asNumpy=True)._value;O[f]=x[ix].reshape(nm_,3,3);C[f]=x[4*nm_:]
np.savez('sim/water.npz',O=O,C=C,L=[Lx,Ly,Lz]);h=np.histogram(O[...,0,2],np.linspace(0,Lz,32))[0]/F/(Lx*Ly*Lz/31);print('density/nm3',np.round(h,1),'time',time.time()-t)
