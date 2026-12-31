from math import *
d2r=pi/180
def jd(y,m,d,h):
    if m<=2:y-=1;m+=12
    A=y//100;B=2-A+A//4
    return int(365.25*(y+4716))+int(30.6001*(m+1))+d+B-1524.5+h/24
el={ # J2000 elements Standish 1800-2050 : a e I L varpi Omega + rates/cy
'earth':((1.00000261,0.01671123,-0.00001531,100.46457166,102.93768193,0),(0.00000562,-0.00004392,-0.01294668,35999.37244981,0.32327364,0)),
'venus':((0.72333566,0.00677672,3.39467605,181.97909950,131.60246718,76.67984255),(0.0000039,-0.00004107,-0.0007889,58517.81538729,0.00268329,-0.27769418)),
'mercury':((0.38709927,0.20563593,7.00497902,252.25032350,77.45779628,48.33076593),(0.00000037,0.00001906,-0.00594749,149472.67411175,0.16047689,-0.12534081)),
'jupiter':((5.20288700,0.04838624,1.30439695,34.39644051,14.72847983,100.47390909),(-0.00011607,-0.00013253,-0.00183714,3034.74612775,0.21252668,0.20469106)),
}
def helio(p,T):
    a,e,I,L,w,O=[x+y*T for x,y in zip(*el[p])]
    M=((L-w+180)%360-180)*d2r;E=M
    for _ in range(50):E=M+e*sin(E)
    x=a*(cos(E)-e);y=a*sqrt(1-e*e)*sin(E);om=(w-O)*d2r;O*=d2r;I*=d2r
    X=(cos(om)*cos(O)-sin(om)*sin(O)*cos(I))*x+(-sin(om)*cos(O)-cos(om)*sin(O)*cos(I))*y
    Y=(cos(om)*sin(O)+sin(om)*cos(O)*cos(I))*x+(-sin(om)*sin(O)+cos(om)*cos(O)*cos(I))*y
    Z=sin(om)*sin(I)*x+cos(om)*sin(I)*y
    return X,Y,Z
def eq(v):
    ob=23.43928*d2r;x,y,z=v;Y=cos(ob)*y-sin(ob)*z;Z=sin(ob)*y+cos(ob)*z
    r=sqrt(x*x+Y*Y+Z*Z);return degrees(atan2(Y,x))%360,degrees(asin(Z/r))
def altaz(ra,de,J,lat,lon):
    T=(J-2451545)/36525
    # precess J2000->date approx
    n=20.0431/3600*T*100; m=46.1244/3600*T*100 # deg
    ra2=ra+m+n*sin(ra*d2r)*tan(de*d2r);de2=de+n*cos(ra*d2r)
    g=(280.46061837+360.98564736629*(J-2451545))%360
    H=(g+lon-ra2)*d2r;la=lat*d2r;D=de2*d2r
    alt=asin(sin(la)*sin(D)+cos(la)*cos(D)*cos(H));az=atan2(-cos(D)*sin(H),sin(D)*cos(la)-cos(D)*sin(la)*cos(H))
    return degrees(alt),degrees(az)%360
stars={'Aldebaran':(68.980,16.509),'Betelgeuse':(88.793,7.407),'Rigel':(78.634,-8.202),'Pleiades':(56.75,24.12),'Capella':(79.172,45.998),'Bellatrix':(81.283,6.350),'Elnath':(81.573,28.608),'Procyon':(114.826,5.225),'Sirius':(101.287,-16.716),'kap1 Tau':(66.342,22.294),'gam Tau':(64.948,15.628)}
def sep(a,b):
    r1,d1,r2,d2=[x*d2r for x in (*a,*b)];return degrees(acos(sin(d1)*sin(d2)+cos(d1)*cos(d2)*cos(r1-r2)))
for site,lat,lon,h in (('Sobral',-3.69,-40.35,12+1/60),('Principe',1.61,7.4,14+15/60)):
    J=jd(1919,5,29,h);T=(J-2451545)/36525;E=helio('earth',T);sun=eq(tuple(-x for x in E))
    print(site,'Sun RA h',sun[0]/15,'dec',sun[1]); s=altaz(*sun,J,lat,lon);print('  Sun alt/az',s)
    objs=dict(stars)
    for p in('venus','mercury','jupiter'):
        P=helio(p,T);objs[p]=eq(tuple(a-b for a,b in zip(P,E)))
    for k,v in objs.items():
        a=altaz(*v,J,lat,lon);print(f"  {k:10s} alt {a[0]:6.1f} az {a[1]:6.1f}  right-of-sun(deg) {((a[1]-s[1]+180)%360-180)*cos(radians((a[0]+s[0])/2)):6.1f}  above {a[0]-s[0]:6.1f}  sep {sep(v,sun):5.1f}")
