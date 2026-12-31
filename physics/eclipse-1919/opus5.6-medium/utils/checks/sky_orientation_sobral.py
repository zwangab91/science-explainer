import math
# own spherical trig; 1919 coords. GMST by formula
from math import *
JD=2422107.5+1/1440 # 1919-05-29 12:01 UT
import datetime
JD=(datetime.datetime(1919,5,29,12,1)-datetime.datetime(2000,1,1,12)).total_seconds()/86400+2451545
d=JD-2451545;T=d/36525
gmst=(280.46061837+360.98564736629*d)%360
g=radians((357.529+.98560028*d)%360);q=280.459+.98564736*d
L=radians(q+1.915*sin(g)+.02*sin(2*g));e=radians(23.439+.013*.8)
sun=(degrees(atan2(cos(e)*sin(L),cos(L)))%360,degrees(asin(sin(e)*sin(L))))
def prec(ra,de):
  m=(3.07496+.00186*T)/3600*15;n=20.0431/3600;y=T*100
  return ra+(m+n*sin(radians(ra))*tan(radians(de)))*y, de+n*cos(radians(ra))*y
S={'Sun':sun,'Aldebaran':prec(68.980,16.509),'Betelgeuse':prec(88.793,7.407),'Rigel':prec(78.634,-8.202)}
la,lo=radians(-3.69),-40.35
def aa(r,dc):
  H=radians(gmst+lo-r);dc=radians(dc)
  return degrees(asin(sin(la)*sin(dc)+cos(la)*cos(dc)*cos(H))),degrees(atan2(-cos(dc)*sin(H),sin(dc)*cos(la)-cos(dc)*cos(H)*sin(la)))%360,H,dc
for k,v in S.items(): print(k,[round(x,2) for x in v],[round(x,1) for x in aa(*v)[:2]])
a,A,H,dc=aa(*sun)
print('parallactic q (zenith from N toward E)',degrees(atan2(sin(H),tan(la)*cos(dc)-sin(dc)*cos(H))))
