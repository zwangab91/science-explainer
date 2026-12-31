import numpy as np,math
kB=1.380649e-23;h=6.62607015e-34;c=299792458.;m=22.98977*1.66053907e-27;lam=589.158e-9;k=2*np.pi/lam;G=2*np.pi*9.795e6;hb=h/2/np.pi;vr=hb*k/m
print('CMB/240uK',2.725/240e-6,' /235uK',2.725/235e-6);print('mean speed 300K',math.sqrt(8*kB*300/np.pi/m),'at 293 K',math.sqrt(8*kB*293/np.pi/m))
print('recoil cm/s',vr*100,'hits',1000/vr,'min time ms',1000/(vr*G/2)*1e3,'T_D uK',hb*G/2/kB*1e6)
nu=c/lam;print('1e-7 off: linewidths',1e-7*nu/9.795e6,'absorption',1/(1+4*(1e-7*nu/9.795e6)**2),'doppler at 5.8 m/s rel',5.8/c,'max sat (s=1) broadened',2/(2+4*(1e-7*nu/9.795e6)**2))
print('ahead/behind at 5.8 m/s, detuned 1 width',(1+4*4)/1)
# boats
w=math.sqrt(9.81*9/2/np.pi);print('wave speed',w,'per s into, with',(w+1.55)/9,(w-1.55)/9)
# fountain
print('1 m toss flight s',2*math.sqrt(2/9.81),'x5.6',5.6*2*math.sqrt(2/9.81));print('1 s in 100 My',1/(1e8*3.15576e7),'NIST-F4 2.2e-16 -> My',1/2.2e-16/3.15576e7/1e6)
# drop test with the film's own atoms
RD=np.random.default_rng(31);DU=RD.normal(size=(2600,3));D0=RD.normal(size=(2600,3))*1.4
for T in(40e-6,240e-6):
    s=math.sqrt(kB*T/m);top=D0[:,1]+np.where(DU[:,1]>0,(s*DU[:,1])**2/2/9.81*1e3,0);print('T uK',T*1e6,'sigma m/s',s,'atoms of 2600 reaching 12 mm:',int((top>12).sum()),'highest mm',top.max(),'expected point source',2600*.5*math.erfc(math.sqrt(2*9.81*.012)/s/math.sqrt(2)))
    # with spread, large sample
    r=np.random.default_rng(1);y=r.normal(size=4000000)*1.4;v=r.normal(size=4000000)*s;print('  fraction incl. cloud size',((y+np.where(v>0,v*v/2/9.81*1e3,0))>12).mean(),' and for 15, 20 mm',[float(((y+np.where(v>0,v*v/2/9.81*1e3,0))>H).mean()) for H in(15,20)])
# own 3-D molasses with event sampling of a different kind (fixed small dt, Bernoulli)
r=np.random.default_rng(99);N=1500;s0=.05;v=r.normal(size=(N,3))*3.4;dt=6e-8;Ts=[]
for i in range(int(1.6e-3/dt)):
    kv=k*v/G;p=s0/2/(1+4*(-.5-kv)**2)*G*dt;q=s0/2/(1+4*(-.5+kv)**2)*G*dt;a=r.random((N,3))<p;b=r.random((N,3))<q;n=a.sum(1)+b.sum(1);v+=vr*(a.astype(float)-b);e=r.normal(size=(N,3));e/=np.linalg.norm(e,axis=1)[:,None];v+=vr*e*np.sqrt(n)[:,None]
    if i*dt in(0,) or i%2500==0: Ts.append((round(i*dt*1e6),round(m*(v**2).mean()/kB*1e6)))
print('my molasses (us, uK):',Ts)
# bowling: rolling ball hit by balls at 12 m/s
v=2.;n=0
while v>0: v-=.0027*(12+v)*1.85/(6*1.4);n+=1
print('head-on hits to stop a rolling 6 kg ball at 2 m/s',n,'one hit',.0027*14*1.85/8.4)
# turned atom from film seed
def one(v0,delta=-1.,s=.35,seed=1,tmax=80e-6):
    r=np.random.default_rng(seed);v=np.array([v0,0,0.]);t=0;x=0.;ev=[(0,v0,0)]
    L=lambda d:s/2/(1+4*d*d)
    while t<tmax:
        K=k*v[0]/G;a=L(delta-K);b=L(delta+K);t+=r.exponential(1/((a+b)*G));d=1 if r.random()<a/(a+b) else -1;z=r.normal(size=(1,3));z/=np.linalg.norm(z);v=v+vr*np.array([d,0,0])+vr*z[0];v[1:]=0;ev.append((t,v[0],d))
    return np.array(ev)
for v0,sd in((5.8,3),(-5.8,5)):
    E=one(v0,seed=sd);print(v0,[(i,round(abs(E[i,1]),2),int((E[1:i+1,2]>0).sum()),int((E[1:i+1,2]<0).sum())) for i in(25,38,65,88,105,138,145)])
