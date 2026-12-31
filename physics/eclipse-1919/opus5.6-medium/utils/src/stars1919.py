import csv,numpy as np,json
from astropy.time import Time
from astropy.coordinates import get_sun
from astropy.utils import iers; iers.conf.auto_download=False
s=get_sun(Time('1919-05-29T13:08:00',scale='tt'));ra0,de0=s.ra.rad,s.dec.rad
print('Sun J2000',s.ra.deg/15,s.dec.deg)
RS=959.63/s.distance.au  # solar angular radius, arcsec
print('solar radius arcmin',RS/60)
o=[]
for r in csv.DictReader(open('../models/hyg.csv')):
    ra=float(r['ra'])*np.pi/12;de=float(r['dec'])*np.pi/180
    c=np.sin(de0)*np.sin(de)+np.cos(de0)*np.cos(de)*np.cos(ra-ra0)
    if c<np.cos(np.radians(3)):continue
    xi=np.cos(de)*np.sin(ra-ra0)/c;et=(np.cos(de0)*np.sin(de)-np.sin(de0)*np.cos(de)*np.cos(ra-ra0))/c
    k=np.degrees(1)*3600/RS;m=float(r['mag'])
    o.append((m,-xi*k,et*k,r['hip'],r['hd'],r['bf'].strip() or r['proper']))
o.sort();print(len(o))
A=np.degrees(1)*3600/3000
for m,x,y,h,hd,n in o[:32]:print(f"{m:5.2f} east={-x:6.2f} north={y:6.2f} d={np.hypot(x,y):5.2f} Rsun  unit50' {-x*RS/3000:6.3f} {y*RS/3000:6.3f} HIP{h} HD{hd} {n} defl={1.751/np.hypot(x,y):.2f}")
json.dump([[round(x,4),round(y,4),m,n] for m,x,y,h,hd,n in o],open('web/stars1919.json','w'))
