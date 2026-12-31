from math import *
import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'sky.py')).read().split("for site,lat")[0])
J=jd(1919,5,29,12+1/60);T=(J-2451545)/36525;E=helio('earth',T)
lam=atan2(-E[1],-E[0]);R=sqrt(sum(x*x for x in E));lam-=20.4898/3600*d2r/R # aberration of Sun
v=(R*cos(lam),R*sin(lam),0);ra,de=eq(v);rs=degrees(696000/149597870.7/R)
print('Sun J2000 RA/dec',ra/15,de,'semi-diam arcsec',rs*3600)
S={'11 (56 Tau)':(4,19,36.7,21,46,25),'4 (kap1)':(4,25,22.17,22,17,38),'3 (kap2)':(4,25,25.0,22,11,59),'6 (ups)':(4,26,18.46,22,48,49),'10 (72)':(4,27,17.4,22,59,47)}
obs={'11 (56 Tau)':(.19,.16),'4 (kap1)':(.11,.83),'3 (kap2)':(.20,1.00),'6 (ups)':(-.10,.57),'10 (72)':(.08,.35)}
for k,(h,m,s,d,mm,ss) in S.items():
    r=15*(h+m/60+s/3600);D=d+mm/60+ss/3600
    x=-(r-ra)*cos(de*d2r)/rs;y=(D-de)/rs;q=hypot(x,y);o=obs[k];print(k,'x,y,r (solar radii)',round(x,3),round(y,3),round(q,3),'GR',round(1.75/q,3),'radial obs',round((o[0]*x+o[1]*y)/q,3))
G=1.32712440018e20;c=299792458;print('GR limb',4*G/c**2/6.957e8*206264.8,'half',2*G/c**2/6.957e8*206264.8)
print('coin 24mm subtends 1.75 at km',.024/(1.75/206264.8)/1e3)
f=19.33*.3048;print('4-inch focal 19ft4in m',f,'1.02 arcsec on glass mm',f*1.02/206264.8*1e3,' 1.75 at limb',f*1.75/206264.8*1e3)
