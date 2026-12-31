import json,numpy as np
from scipy.integrate import solve_ivp,quad
from scipy.optimize import brentq
from astropy.time import Time
from astropy.coordinates import get_body,get_sun,PrecessedGeocentric,GCRS
from astropy.utils import iers;iers.conf.auto_download=False;iers.conf.iers_degraded_accuracy='ignore'
as_=np.degrees(1)*3600
GM=1.32712440018e20;c=299792458.;R=6.957e8;m=GM/c**2
print('== deflection at the limb')
print('GR first order 4GM/c2R',4*m/R*as_,' Newton',2*m/R*as_)
# exact null geodesic: u''+u=3m u^2 ; first integral, r0=R
u0=1/R;f=lambda s:2/np.sqrt(1-2*m*u0*(1+ (1-s*s)**1+0)) # placeholder not used
b=1/np.sqrt(u0**2*(1-2*m*u0))
# dphi/du = 1/sqrt(1/b^2-u^2+2mu^3), u=u0(1-s^2)
g=lambda s:2*u0*s/np.sqrt(1/b**2-(u0*(1-s*s))**2+2*m*(u0*(1-s*s))**3) if s>0 else 2*u0*0
I=quad(g,1e-9,1,epsabs=1e-13,epsrel=1e-13,limit=500)[0];print('exact Schwarzschild',(2*I-np.pi)*as_)
# spatial part alone: geodesic of the 2D slice dr^2/(1-2m/r)+r^2dphi^2: dphi/dr = r0/(r^2 sqrt((1-2m/r)(1-r0^2/r^2)))
h=lambda s:(lambda u:2*s/np.sqrt((1-2*m*u0*u)*(1-u*u)))(1-s*s)
I=quad(h,1e-9,1,epsabs=1e-13,epsrel=1e-13,limit=500)[0];print('curved space (Flamm sheet) alone',(2*I-np.pi)*as_)
print('coin 23.25-24.26 mm at',.02325/(1.751/as_),.02426/(1.751/as_),'m')
print('4-inch plate scale um per arcsec',19*304.8e3/as_,' biggest obs shift um',1.02*19*304.8e3/as_)
def sunat(ut):
    t=Time('1919-05-29T'+ut,scale='tt')+20.7/86400
    s=get_sun(t);return s.ra.rad,s.dec.rad,959.63/s.distance.au
ra0,de0,_=sunat('13:08:00')
def rel(ut):
    a,d,r=sunat(ut);return np.array([-np.cos(d)*np.sin(a-ra0),np.sin(d-de0)])*as_/r
sb=rel('12:01:00');rate=rel('13:00:00')-rel('12:00:00');print('Sun motion R/h',rate)
S=json.load(open('web/stars1919.json'));out=[[round(x-sb[0],4),round(y-sb[1],4),mg,n] for x,y,mg,n in S];json.dump(out,open('web/sobral.json','w'))
P=np.array([o[:2] for o in out])
# Dyson et al 1920 sec 22: (star, obs RA, calc RA, obs Dec, calc Dec); RA east-positive
D={11:(-.19,-.32,.16,.02),5:(-.29,-.31,-.46,-.43),4:(-.11,-.10,.83,.74),3:(-.20,-.12,1.00,.87),6:(.10,.04,.57,.40),10:(-.08,.09,.35,.32),2:(.95,.85,-.27,-.09)}
res=[];num=den=0
for k,(ox,cx,oy,cy) in D.items():
    cv=np.array([-cx,cy]);d=1.751/np.hypot(*cv);q=cv/np.hypot(*cv)*d  # position implied by Dyson's calc shift
    i=np.argmin(np.hypot(*(P-q).T)+.25*np.array([o[2] for o in out])/5);p=P[i];r=np.hypot(*p);e=p/r;ov=np.array([-ox,oy]);rad=ov@e
    num+=(ov@e)/r;den+=1/r**2
    res.append(dict(no=k,name=out[i][3],m=out[i][2],x=p[0],y=p[1],r=r,obs=[-ox,oy],rad=rad,gr=1.751/r));print(k,out[i][3],out[i][2],'r=%.2f paper-implied %.2f | radial obs %.2f  ours %.2f  paper %.2f'%(r,d,rad,1.751/r,np.hypot(cx,cy)))
print('least-squares limb deflection from the seven stars',num/den)
json.dump(res,open('web/seven.json','w'))
E=lambda k:sum((r['rad']-k/r['r'])**2 for r in res);print('sum sq resid none/newton/einstein',E(0),E(.8755),E(1.751))
# eclipse central line
W=[];a=6378.137;fl=1/298.257;tt0=Time('1919-05-29T11:20:00',scale='tt')
for k in range(0,221,2):
    t=tt0+k/1440;te=t+20.7/86400
    pf=PrecessedGeocentric(equinox=te,obstime=te)
    s=get_body('sun',te).transform_to(pf).cartesian.xyz.to_value('km');mo=get_body('moon',te).transform_to(pf).cartesian.xyz.to_value('km')
    d=mo-s;d/=np.linalg.norm(d);z=np.array([1,1,1/(1-fl)]);M=mo*z;d2=d*z
    A=d2@d2;B=M@d2;C=M@M-a*a;q=B*B-A*C
    if q<0:continue
    p=(M+d2*(-B-np.sqrt(q))/A)/z
    jd=t.jd-2451545.;g=np.radians((280.46061837+360.98564736629*jd)%360)
    lon=(np.degrees(np.arctan2(p[1],p[0])-g)+540)%360-180;lat=np.degrees(np.arctan(p[2]/np.hypot(p[0],p[1])/(1-fl)**2))
    sl=np.degrees(np.arctan2(s[1],s[0])-g);sl=(sl+540)%360-180;sd=np.degrees(np.arcsin(s[2]/np.linalg.norm(s)))
    W.append([680+k,round(lat,3),round(lon,3),round(sd,3),round(sl,3)])
json.dump(W,open('web/path.json','w'))
print('central line');[print('%d:%02d'%divmod(w[0],60),w[1:]) for w in W if w[0] in(690,720,780,790,810,840,870,886)]
