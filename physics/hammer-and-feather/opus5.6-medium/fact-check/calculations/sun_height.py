# Where the Sun stood at the Apollo 15 site at the drop (low-precision Sun and Moon positions, good to about half a degree)
from math import *
from datetime import datetime,timedelta
def sunmoon(d):                                   # d = days since J2000
    r=radians;g=r(357.529+.98560028*d);L=280.459+.98564736*d;ls=L+1.915*sin(g)+.020*sin(2*g)
    Lm=218.316+13.176396*d;M=r(134.963+13.064993*d);F=r(93.272+13.229350*d);D=r(297.850+12.190749*d)
    lm=Lm+6.289*sin(M)+1.274*sin(2*D-M)+.658*sin(2*D)+.214*sin(2*M)-.186*sin(g)-.114*sin(2*F)
    return ls%360,lm%360,Lm%360
def site(t,lat=26.13,lon=3.63):
    d=(t-datetime(2000,1,1,12)).total_seconds()/86400;ls,lm,Lm=sunmoon(d)
    sub=(ls-Lm+180+180)%360-180                   # longitude on the Moon with the Sun overhead: mean Earth direction is longitude zero
    h=radians(lon-sub);la=radians(lat);el=degrees(asin(cos(la)*cos(h)));az=degrees(atan2(-sin(h),-sin(la)*cos(h)))%360
    return sub,el,az,(lm-ls)%360
for n,t in(('landing',datetime(1971,7,30,22,16)),('drop',datetime(1971,7,26,13,34)+timedelta(hours=167,minutes=22,seconds=35))):
    s,e,a,ph=site(t);print('%s %s UT: Sun overhead at longitude %+.1f, height %.1f deg, compass %.0f; Moon %.0f deg from the Sun (180 = full)'%(n,t,s,e,a,ph))
S=(-.80,-.62,.72);print('film: Sun height %.1f deg'%degrees(atan2(S[2],hypot(S[0],S[1]))))
