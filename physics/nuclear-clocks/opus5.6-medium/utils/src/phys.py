# Every number shown or spoken in the film, worked out here. Writes results.json and cache/servo.npz
import numpy as np,json
h=6.62607015e-34;e=1.602176634e-19;c=299792458.;yr=365.25*86400;R={}
nu=2020407384335e3;R['nu_THz']=nu/1e12;R['E_eV']=h*nu/e;R['lambda_nm']=c/nu*1e9
# stair and towers: one stair 0.18 m = 8.356 eV
st=.18;R['tower_2919keV_m']=29190/R['E_eV']*st;R['eiffels']=R['tower_2919keV_m']/330
R['K']=5900;R['dE_Coulomb_eV']=5900*R['E_eV'];R['cancel_tower_m']=5900*st
# search range 2019 (8.28 +- 0.17 eV) against a 100 kHz wide line
R['range2019_THz']=.34*e/h/1e12;R['range_over_line']=.34*e/h/1e5;R['seconds_as_years']=R['range_over_line']/yr
R['range2023_THz']=.048*e/h/1e12
# stadium: thorium atom radius 1.80 angstrom (metal), sharp nuclear radius from rms 5.756 fm
rn=5.756e-15*np.sqrt(5/3);R['nuc_radius_fm']=rn*1e15;R['atom_over_nucleus']=1.80e-10/rn;R['pea_mm']=250e3/R['atom_over_nucleus']
# magnetic grip: nuclear moment 0.366 mu_N against an electron's 1 mu_B
R['moment_ratio']=1836.15/.366
# pendulum: steel rod, 11.5e-6 per kelvin, 10 K warmer
R['pendulum_s_per_day']=.5*11.5e-6*10*86400
Y=lambda y:1/(y*yr);R['years_day_to_day_5e-13']=Y(1/ (1/5e-13/yr)/yr*1) if 0 else 1/5e-13/yr;R['years_two_crystals_2.8e-13']=1/2.8e-13/yr
R['years_1955_300']=1/(300*yr);R['best_5.5e-19_Gyr']=1/5.5e-19/yr/1e9;R['30Gyr_frac']=1/(30e9*yr);R['two_Lu_clocks_5.7e-19_Gyr']=1/5.7e-19/yr/1e9;R['Lu_estimate_1.2e-19_Gyr']=1/1.2e-19/yr/1e9;R['improvement']=1/5.7e-19/yr/300
R['vienna_1day_avg']=3e-12/np.sqrt(86400);R['beijing_1day_extrapolated']=5e-13/np.sqrt(86400)
R['th_activity_1.4ug_kBq']=1.4e-6/229.03*6.022e23*np.log(2)/(7916*yr)/1e3
# servo, Vienna numbers: 65 pW on the detector, 10 % efficiency, 0.75 % dip, 100 kHz wide, one check every 20 s, cavity drift 0.2 Hz/s at 1187 nm (x8)
G=1e5;A=.0075;rate=65e-12*.10/(h*nu);T=20.;d=G/np.sqrt(3)/2;L=lambda f:A/(1+(2*f/G)**2);slope=2*(L(-d+1)-L(-d-1))/2*1.
rg=np.random.default_rng(7);n=int(23*3600/T);free=1.6*T*np.arange(n);x=0.;corr=0.;lock=[]
for i in range(n):
    off=free[i]+corr
    lo=rg.poisson(rate*T/2*(1-L(off-d)))/(rate*T/2);hi=rg.poisson(rate*T/2*(1-L(off+d)))/(rate*T/2)
    err=(hi-lo)/slope          # laser too high -> low side darker -> hi-lo > 0 -> steer down
    lock.append(off);corr-=err
lock=np.array(lock);np.savez('cache/servo.npz',free=free,lock=lock,T=T)
def adev(y,m): k=len(y)//m;b=y[:k*m].reshape(k,m).mean(1);return np.sqrt(.5*np.mean(np.diff(b)**2))
R['servo_drift_kHz_per_day']=1.6*86400/1e3;R['servo_rms_kHz']=lock[5:].std()/1e3;R['servo_adev_coeff']=float(np.mean([adev(lock[5:]/nu,m)*np.sqrt(m*T) for m in(8,16,32,64)]));R['servo_rate_Mcps']=rate/1e6
json.dump(R,open('results.json','w'),indent=1)
for k,v in R.items():print(f'{k:28s}{v:.6g}')
