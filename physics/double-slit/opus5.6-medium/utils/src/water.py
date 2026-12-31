# linear wave equation, c=1, hard (Neumann) walls, paddle source; records a transient run then uses it directly
import root,numpy as np,numba as nb
h=.0625;NX,NZ=768,800;x=(np.arange(NX)-NX/2+.5)*h;z=np.arange(NZ)*h-14   # x +-24, z -14..36
lam=1.;om=2*np.pi/lam;dt=.04
solid=np.zeros((NZ,NX),bool);wall=(abs(z)<.5)
op=(abs(abs(x)-4.39/2)<.5);solid[np.ix_(wall,~op)]=True
dl=np.clip(1-(24-abs(x))/4,0,1)**2;db=np.clip(1-(36-z)/2.,0,1)**2
damp=(dl[None]+db[:,None])*3.
@nb.njit(parallel=True,fastmath=True)
def step(u,v,solid,damp,dt,h,src):
    NZ,NX=u.shape;r=dt/(h*h)
    for i in nb.prange(NZ):
        for j in range(NX):
            if solid[i,j]: continue
            l=0.;c=u[i,j]
            for a,b in((1,0),(-1,0),(0,1),(0,-1)):
                p=i+a;q=j+b
                if 0<=p<NZ and 0<=q<NX and not solid[p,q]: l+=u[p,q]-c
            v[i,j]=(v[i,j]+r*l)*(1-damp[i,j]*dt)
    for i in nb.prange(NZ):
        for j in range(NX): u[i,j]+=dt*v[i,j]
    # matched line source with absorber behind it
    i0=32
    for j in range(NX): v[i0,j]+=dt*src
    for i in range(i0-1):
        for j in range(NX): v[i,j]*=(1-.12*((i0-i)/i0)**2)
nb.set_num_threads(2)
u=np.zeros((NZ,NX));v=u*0;T=66.;n=int(T/dt);ev=4  # frame every .16 time units
F=np.lib.format.open_memmap('cache/water.npy','w+',np.float16,(n//ev+1,NZ,NX));e2=np.zeros(NX);iz=np.argmin(abs(z-33.8))
for q in range(n):
    if q%ev==0: F[q//ev]=u
    step(u,v,solid,damp,dt,h,np.sin(om*q*dt)*min(1,q*dt/2)*2*om/h)
    if q*dt>56: e2+=u[iz]**2
np.save('cache/water_e2.npy',np.stack([x,e2]));print(F.shape,'incident amp',abs(u[60:180,384]).max(),'far',abs(u[600:700]).max())
