# Ice Ih slab (TIP4P/Ice, 250 K); water molecules arrive from above one after another.
import numpy as np, openmm as mm, sys, time; sys.path.insert(0,'src')
from liquid import water_system, with_m
rng=np.random.default_rng(5); a=.4500; c=.7333; nx,ny,nz=8,5,4
b=np.array([[0,0,0],[.5,.5,0],[0,1/3,.0],[.5,5/6,0]]); u=.0625
cell=[]
for x,y in((0,0),(.5,.5)):
    cell+=[(x,y,u),(x,y+1/3,-u),(x,y,.5-u),(x,y+1/3,.5+u)]
cell=np.array(cell)%1; B=np.array([a*nx,a*3**.5*ny,c*nz])
O=np.concatenate([(cell+[i,j,k])*[a,a*3**.5,c] for i in range(nx) for j in range(ny) for k in range(nz)])
d=O[:,None]-O[None]; d-=B*np.round(d/B); r=np.linalg.norm(d,axis=-1); nb=(r<.31)&(r>.01); print('coord',np.unique(nb.sum(1)))
n=len(O); I,Jj=np.where(np.triu(nb)); m=len(I); flip=rng.integers(0,2,m)
out=np.bincount(np.where(flip,Jj,I),minlength=n); cost=lambda o:abs(o-2)
while (out!=2).any():
    e=rng.integers(m); s,t=(Jj[e],I[e]) if flip[e] else (I[e],Jj[e]); D=out[s]-out[t]
    if D>1 or (D==1): flip[e]^=1; out[s]-=1; out[t]+=1
don=np.where(flip,Jj,I); acc=np.where(flip,I,Jj); R=.09572; th=np.radians(52.26); pos=np.zeros((n,3,3)); pos[:,0]=O
for i in range(n):
    v=[O[acc[e]]-O[i] for e in np.where(don==i)[0]]; v=[(w-B*np.round(w/B)) for w in v]; v=[w/np.linalg.norm(w) for w in v]
    p=v[0]+v[1];p/=np.linalg.norm(p);q=v[0]-v[1];q/=np.linalg.norm(q); pos[i,1]=O[i]+R*(np.cos(th)*p+np.sin(th)*q);pos[i,2]=O[i]+R*(np.cos(th)*p-np.sin(th)*q)
pos[:,:,2]+=.03; NX=7; top=O[:,2].max()
from scipy.spatial.transform import Rotation as Ro
t=np.array([[0,0,0],[R*np.sin(th),0,R*np.cos(th)],[-R*np.sin(th),0,R*np.cos(th)]])
xy=np.array([[.5,.5],[.62,.42],[.38,.6],[.55,.66],[.3,.35],[.7,.62],[.45,.3]])*B[:2]
ex=np.stack([Ro.random(random_state=k).apply(t)+[*xy[k],top+1.3+1.6*k] for k in range(NX)])
al=np.concatenate([pos,ex]); N=len(al); P=(106.1,.31668,.5897,.01577); Lz=B[2]+14
s=water_system(N,[B[0],B[1],Lz],*P); fr=mm.CustomExternalForce('.5*k*periodicdistance(x,y,z,x0,y0,z0)^2');fr.addGlobalParameter('k',2000)
for q in('x0','y0','z0'): fr.addPerParticleParameter(q)
for i in np.where(O[:,2]<.35)[0]: fr.addParticle(int(i)*4,pos[i,0])
s.addForce(fr)
it=mm.LangevinMiddleIntegrator(250,2,.002); it.setRandomNumberSeed(2)
C=mm.Context(s,it,mm.Platform.getPlatform('CPU'),{'Threads':'4'}); C.setPositions(with_m(al,P[3])); mm.LocalEnergyMinimizer.minimize(C,20,100)
# equilibrate with arrivals held back: re-place them afterwards
C.setVelocitiesToTemperature(250,1); it.step(3000)
st=C.getState(getPositions=True,getVelocities=True); p=st.getPositions(asNumpy=True)._value.copy(); v=st.getVelocities(asNumpy=True)._value.copy()
p[4*n:]=with_m(ex,P[3]); v[4*n:]=0
for k in range(NX): v[4*(n+k):4*(n+k)+3]=[.05*rng.normal(),.05*rng.normal(),-.5]
C.setPositions(p); C.setVelocities(v); it.setFriction(.05); idx=np.array([k for k in range(4*N) if k%4!=3]); F=4500
o=np.lib.format.open_memmap('sim/ice.npy','w+',np.float32,(F,N,3,3)); T0=time.time()
for f in range(F):
    it.step(4); o[f]=C.getState(getPositions=True).getPositions(asNumpy=True)._value[idx].reshape(N,3,3)
    if f%500==0: print(f,time.time()-T0,flush=True)
o.flush(); np.save('sim/ice_box.npy',np.array([*B,Lz,n])); print('done',flush=True)
