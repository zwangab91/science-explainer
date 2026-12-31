# laser cooling of sodium from first principles: photon-by-photon Monte Carlo
import numpy as np,json
kB=1.380649e-23;h=6.62607015e-34;c=299792458.;m=22.98977*1.66053907e-27;lam=589.158e-9;k=2*np.pi/lam;Gam=2*np.pi*9.795e6;hb=h/2/np.pi
vr=hb*k/m;R={}
R['v_recoil_cm_s']=vr*100;R['vrms_300K']=np.sqrt(3*kB*300/m);R['vmean_300K']=np.sqrt(8*kB*300/np.pi/m);R['hits_1000']=1000/vr;R['amax']=vr*Gam/2;R['stop_ms']=1000/R['amax']*1e3;R['stop_m']=1e6/2/R['amax'];R['T_D_uK']=hb*Gam/2/kB*1e6;R['T_rec_uK']=m*vr**2/kB*1e6;R['Gam/k']=Gam/k
R['miss_1e-7']=1/(1+4*(1e-7*c/lam*2*np.pi/Gam)**2)
for T in(240e-6,40e-6):
    s=np.sqrt(kB*T/m);from math import erfc,sqrt;R[f'sigma_{T*1e6:.0f}']=s;R[f'frac_above12mm_{T*1e6:.0f}']=.5*erfc(sqrt(2*9.81*.012)/s/sqrt(2))
def lor(d,s): return s/2/(1+4*d*d)          # scattering rate per beam /Gamma, low intensity
def sph(r,n): v=r.normal(size=(n,3));return v/np.linalg.norm(v,axis=1)[:,None]
def one(v0,delta=-1.,s=.35,seed=1,tmax=80e-6):   # one atom on a line, two beams; event list
    r=np.random.default_rng(seed);v=np.array([v0,0,0.]);t=0;x=0.;ev=[(0,v0,0,0,0,0,0)]
    while t<tmax:
        kv=k*v[0]/Gam;a=lor(delta-kv,s);b=lor(delta+kv,s) # a: beam travelling +x (from left), b: from right
        tot=(a+b)*Gam;dt=r.exponential(1/tot);t+=dt;x+=v[0]*dt;d=1 if r.random()<a/(a+b) else -1;n=sph(r,1)[0]
        v=v+vr*np.array([d,0,0])+vr*n;v[1:]*=0;ev.append((t,v[0],x,d,*n))
    return np.array(ev)
A=one(5.8,seed=3);B=one(-5.8,seed=5)
def nst(E): i=np.argmax(np.abs(E[:,1])<.3);return i,E[i,0]*1e6,(E[1:i,3]>0).sum(),(E[1:i,3]<0).sum()
R['one_right: hits,us,from left,from right']=[float(q) for q in nst(A)];R['one_left']=[float(q) for q in nst(B)]
# 400 atoms, six beams, delta=-Gamma/2
def moll(N=400,delta=-.5,s=.10,T=1.2e-3,seed=7,dt=2e-8,every=25):
    r=np.random.default_rng(seed);v=sph(r,N)*r.uniform(3.5,8,N)[:,None];x=r.normal(size=(N,3))*2.2e-4-v*2.5e-5;X=[];V=[];K=np.zeros(N);Kn=[]
    for i in range(int(T/dt)):
        if i%every==0: X.append(x.copy());V.append(v.copy());Kn.append(K.copy())
        kv=k*v/Gam;tot=1+0*6*s;pp=lor(delta-kv,s)*Gam*dt;pm=lor(delta+kv,s)*Gam*dt
        np_=r.poisson(pp);nm=r.poisson(pm);n=(np_+nm).sum(1);K+=n;v=v+vr*(np_-nm)
        w=n>0;q=sph(r,w.sum())*np.sqrt(n[w])[:,None];v[w]+=vr*q;x=x+v*dt
    return np.array(X),np.array(V),np.array(Kn),dt*every
X,V,Kn,DT=moll();Tt=m*(V**2).mean((1,2))/kB
R['molasses T(uK) at 0,20,50,100,200,300,600us']=[float(Tt[int(q*1e-6/DT)]*1e6) for q in(0,20,50,100,200,300,600)];R['molasses final uK (mean of last 0.6 ms)']=float(Tt[len(Tt)//2:].mean()*1e6);R['speed rms final m/s']=float(np.sqrt((V[len(V)//2:]**2).sum(2).mean()));R['speed rms start']=float(np.sqrt((V[0]**2).sum(1).mean()));R['hits per atom']=float(Kn[-1].mean())
# energy bookkeeping check: mean photon gain = kinetic energy lost (first 100 us)
np.savez_compressed('cache/mc.npz',A=A,B=B,X=X.astype('f4'),V=V.astype('f4'),K=Kn.astype('f4'),DT=DT,T=Tt)
# Sisyphus: textbook J=1/2 -> 3/2, lin-perp-lin (Dalibard & Cohen-Tannoudji 1989). units: k=1,m=1, energy recoil
def sis(seed=2,U0=120.,g=22.,v0=26.,T=6.,dt=2e-4):
    # U+-=U0/2*(-1... )  U±=-U0/2 (±)cos2z /... ; E in E_r, p in hbar k, z in 1/k, t in 1/(2 w_r)=m/(hbar k^2)
    r=np.random.default_rng(seed);z=0.;p=v0;s=1;o=[]
    for i in range(int(T/dt)):
        U=lambda z,s:-s*U0/2*np.cos(2*z)       # + sublevel deepest at z=0; E_r=1/2 in these units
        F=-s*U0*np.sin(2*z)
        p+=F*dt;z+=p*dt
        rate=2/9*g*(np.sin(z)**2 if s>0 else np.cos(z)**2)*1.
        j=0
        if r.random()<rate*dt: s=-s;j=1;p+=r.uniform(-1,1)+r.choice([-1,1])
        if i%10==0 or j:o.append((i*dt,z,p,s,U(z,s),j))
    return np.array(o)
S=sis(2,U0=120.,g=30.,v0=30.,T=4.);np.save('cache/sis.npy',S)
json.dump(R,open('results.json','w'),indent=1);print(json.dumps(R,indent=1))
