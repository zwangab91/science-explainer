# where the Moon's shadow axis meets the Earth, 16 July 2186
import ephem,math,numpy as np
DT=246.3/86400
def at(h): # UT hours -> lat,lon of shadow axis, or None
    d=ephem.Date('2186/7/16')+h/24; tt=ephem.Date(d+DT-ephem.delta_t(d)/86400*0)
    # ephem adds its own delta T; correct for the difference
    dt0=ephem.delta_t(ephem.Date(d));dd=ephem.Date(d+(246.3-dt0)/86400)
    m=ephem.Moon();s=ephem.Sun();m.compute(dd,epoch=dd);s.compute(dd,epoch=dd)
    AU=149597870.7
    def v(b,R): return R*np.array([math.cos(b.g_dec)*math.cos(b.g_ra),math.cos(b.g_dec)*math.sin(b.g_ra),math.sin(b.g_dec)])
    M=v(m,m.earth_distance*AU);S=v(s,s.earth_distance*AU);u=(M-S)/np.linalg.norm(M-S)
    f=1/298.257;Z=np.array([1,1,1/(1-f)]);o=M*Z;w=u*Z;R=6378.137
    a=w@w;b=o@w;c=o@o-R*R;D=b*b-a*c
    if D<0:return None
    P=M+u*(-b-math.sqrt(D))/a
    # sidereal time at Greenwich, true UT
    g=ephem.Observer();g.lon='0';g.lat='0';g.date=d;th=float(g.sidereal_time())
    lon=(math.degrees(math.atan2(P[1],P[0])-th)+180)%360-180;lat=math.degrees(math.atan(P[2]/math.hypot(P[0],P[1])/(1-f)**2))
    sl=(math.degrees(float(s.g_ra)-th)+180)%360-180
    return lat,lon,math.degrees(float(s.g_dec)),sl
if __name__=='__main__':
    print(at(15+10/60+47.8/3600),'NASA/Espenak: 7.43 N, 48.19 W')
    T=np.arange(12.5,18,.02);r=[(t,)+at(t) for t in T if at(t)];np.save('cache/ecl.npy',np.array(r));print(r[0],r[-1])
