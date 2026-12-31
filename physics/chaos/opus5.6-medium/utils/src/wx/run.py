import xarray as xr,sys,numpy as np,pickle,neuralgcm,jax,time,os
import os
RES=os.environ.get('RES','2_8')
# run.py ic outname days pert(K) [lat lon]
ic,out,days,pert=sys.argv[1],sys.argv[2],int(sys.argv[3]),float(sys.argv[4]);la,lo=(float(sys.argv[5]),float(sys.argv[6])) if len(sys.argv)>5 else (-3.,300.)
m=neuralgcm.PressureLevelModel.from_checkpoint(pickle.load(open(f'deterministic_{RES}_deg.pkl','rb')))
e=xr.open_dataset(ic).load()
if pert:
    # smooth random temperature error everywhere (spherical-harmonic noise, total wavenumbers 5-25, about 1,600-8,000 km), rms = pert kelvin, same at all heights
    from scipy.special import sph_harm_y
    r=np.random.default_rng(1);th=np.radians(90-e.latitude.values)[None,:];ph=np.radians(e.longitude.values)[:,None];n=np.zeros((ph.shape[0],th.shape[1]))
    for l in range(5,26):
        for q in range(l+1): Y=sph_harm_y(l,q,th,ph);n+=(r.normal()*Y.real+r.normal()*Y.imag*(q>0))*(1 if q==0 else 2**.5)/(2*l+1)**.5
    w=np.cos(np.radians(e.latitude.values));n*=pert/np.sqrt((n**2*w).mean()/w.mean());a=e.temperature.transpose('time','level','longitude','latitude').values+n[None,None].astype('f4')
    e['temperature']=(('time','level','longitude','latitude'),a);print('rms',pert,'largest',abs(n).max());np.save('pert.npy',n)
inp=m.inputs_from_xarray(e.isel(time=0));f=m.forcings_from_xarray(e.isel(time=0));af=m.forcings_from_xarray(e.head(time=1))
P=e.level.values.astype(float)*100;dp=np.gradient(P)/9.81
import jax.numpy as jnp
L=list(e.level.values.astype(int));i850,i500,i1000=L.index(850),L.index(500),L.index(1000)
def post(s,_=None):
    o=m.decode(s,f)
    w=jnp.asarray(dp,'f4')[:,None,None]
    q=o['specific_humidity'];c=o['specific_cloud_ice_water_content']+o['specific_cloud_liquid_water_content']
    return jnp.stack([(q*w).sum(0),(c*w).sum(0)*1000,o['temperature'][i850],o['temperature'][i1000],o['geopotential'][i500]/9.81,o['geopotential'][i1000]/9.81,o['u_component_of_wind'][i850],o['v_component_of_wind'][i850]])
enc,adv,P_=jax.jit(m.encode),jax.jit(m.advance),jax.jit(post)
s=enc(inp,f,jax.random.key(0));A=[];t=time.time()
for h in range(days*24+1):
    if h%3==0:A.append(np.asarray(P_(s),'f4'))
    if h%24==0:print(h//24,round(time.time()-t,1),flush=True);t=time.time()
    if h%120==0 or h==days*24:np.save(out,np.stack(A))
    s=adv(s,f)
