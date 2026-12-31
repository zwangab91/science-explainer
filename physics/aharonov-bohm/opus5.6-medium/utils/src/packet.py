import sys;from sim import *
al=float(sys.argv[1]);ux,uz=links(al);a=np.zeros((nz,nx),'c8');b=a.copy();js=int((-1.0-Z0)*S);prof=np.exp(-(X/3.2)**8).astype('f4');src=(2*dt*np.sin(k)*prof*np.exp(1j*al*np.arctan2(X,CZ+1.0))).astype('c8')
v=np.sin(k);sg=1.0*S/v;t0=2.7*sg;Tend=t0+(8.4+1.0+2.2)*S/v;N=int(Tend/dt);F=130;out=[];nx_=0
for n in range(N):
    step(a,b,ux,uz,free,dmp,dt);ph=np.exp(-1j*w*n*dt-(n*dt-t0)**2/4/sg**2)
    a[js]+=src*ph;a[js-1]-=src*ph*np.exp(1j*k);a,b=b,a
    if n>=nx_*N/F:
        q_=b*np.exp(1j*w*n*dt);q_=(q_[::2,::2]+q_[1::2,::2]*1+q_[::2,1::2]+q_[1::2,1::2])/4 if 0 else q_[::2,::2]
        out.append(np.stack([q_.real,q_.imag],-1).astype('f2'));nx_+=1
np.save(f'cache/pk_{al:.2f}.npy',np.array(out));print(len(out),out[0].shape)
