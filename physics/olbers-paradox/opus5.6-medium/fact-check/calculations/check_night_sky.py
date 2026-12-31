"""Where should bright stars sit in the lake view? Latitude 46 N, sidereal time 9 h, camera facing azimuth 252 (west-south-west).
Positions are printed as a share of picture width and height for the plain wide view, so they can be compared with a frame. Also finds the date and the sunset direction."""
import math
r=math.radians;lat=r(46);LST=135.;AZ=r(252);f=23/36
def loc(ra,de):
    H=r(LST-ra*15);d=r(de);up=math.sin(d)*math.sin(lat)+math.cos(d)*math.cos(lat)*math.cos(H)
    n=math.sin(d)*math.cos(lat)-math.cos(d)*math.sin(lat)*math.cos(H);e=-math.cos(d)*math.sin(H);return e,n,up
S=dict(Sirius=(6.752,-16.72),Rigel=(5.242,-8.20),Betelgeuse=(5.919,7.41),Alnilam=(5.604,-1.20),Aldebaran=(4.599,16.51),Pleiades=(3.79,24.1),Procyon=(7.655,5.22))
for k,(ra,de) in S.items():
    e,n,u=loc(ra,de);az=math.degrees(math.atan2(e,n))%360;alt=math.degrees(math.asin(u));fw=n*math.cos(AZ)+e*math.sin(AZ);rt=e*math.cos(AZ)-n*math.sin(AZ)
    print(f"{k:11s} azimuth {az:5.1f} altitude {alt:5.1f}  right of centre {f*rt/fw:+.3f} widths, above horizon {f*u/fw:.3f} widths")
for day,nm in((-10,"10 Mar"),(17,"6 Apr"),(40,"29 Apr")):
    L=r(day*360/365.25);de=math.degrees(math.asin(math.sin(r(23.44))*math.sin(L)));ra=(math.degrees(math.atan2(math.cos(r(23.44))*math.sin(L),math.cos(L)))/15)%24;e,n,u=loc(ra,de);print(f"{nm}: Sun altitude {math.degrees(math.asin(u)):.0f}, azimuth {math.degrees(math.atan2(e,n))%360:.0f}")
