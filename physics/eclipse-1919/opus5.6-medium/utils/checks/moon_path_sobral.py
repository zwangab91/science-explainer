import numpy as np, warnings; warnings.filterwarnings('ignore')
from astropy.time import Time
from astropy.coordinates import *
import astropy.units as u
from astropy.utils import iers; iers.conf.auto_download=False; iers.conf.iers_degraded_accuracy='ignore'
L=EarthLocation(lat=-3.69*u.deg,lon=-40.35*u.deg)
for m in range(-70,80,10):
  t=Time('1919-05-29T12:01:00')+m*u.min
  fr=AltAz(obstime=t,location=L)
  s=get_body('sun',t,L);k=get_body('moon',t,L)
  sa=s.transform_to(fr);ka=k.transform_to(fr)
  f=946.65
  tq=s.transform_to(TETE(obstime=t,location=L));mq=k.transform_to(TETE(obstime=t,location=L))
  x=-(mq.ra-tq.ra).to(u.arcsec).value*np.cos(tq.dec.rad)/f;y=(mq.dec-tq.dec).to(u.arcsec).value/f
  print(m,'x(west) %.2f y(north) %.2f'%(x,y),'| az-right %.2f up %.2f'%((ka.az-sa.az).to(u.arcsec).value*np.cos(sa.alt.rad)/f,(ka.alt-sa.alt).to(u.arcsec).value/f))
