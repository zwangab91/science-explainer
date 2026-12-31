import numpy as np
from astropy.time import Time
from astropy.coordinates import *
import astropy.units as u
from astropy.utils import iers; iers.conf.auto_download=False; iers.conf.iers_degraded_accuracy='ignore'
t=Time('1919-05-29T12:01:00'); L=EarthLocation(lat=-3.69*u.deg,lon=-40.35*u.deg)
fr=AltAz(obstime=t,location=L)
s=get_body('sun',t,L).transform_to(fr); print('sun',s.alt.deg,s.az.deg)
E=get_body('sun',t,L)
RS=946.65/3600
for b in ['mercury','venus','mars','jupiter','saturn']:
  p=get_body(b,t,L);a=p.transform_to(fr);h=p.hcrs.distance.au if 0 else None
  sep=p.separation(E).deg; pa=E.position_angle(p).deg
  # heliocentric r, phase
  from astropy.coordinates import get_body_barycentric as g
  P=g(b,t)-g('sun',t);G=g(b,t)-g('earth',t);r=P.norm().to(u.au).value;d=G.norm().to(u.au).value
  i=np.degrees(np.arccos((P.dot(G)/(P.norm()*G.norm())).value))
  V={'mercury':-.613+.06328*i-.0016336*i*i+3.3644e-5*i**3-3.4265e-7*i**4+1.6893e-9*i**5-3.0334e-12*i**6,'venus':-4.384-.001044*i+3.687e-4*i*i-2.814e-6*i**3+8.938e-9*i**4,'mars':-1.601+.02267*i-.0001302*i*i,'jupiter':-9.395-.00037*i,'saturn':-8.95}[b]+5*np.log10(r*d)
  X=np.tan(np.radians(sep))/np.radians(RS)
  print(b,'alt %.1f az %.1f sep %.2f pa %.1f mag %.2f  x %.1f y %.1f'%(a.alt.deg,a.az.deg,sep,pa,V,-X*np.sin(np.radians(pa)),X*np.cos(np.radians(pa))))
