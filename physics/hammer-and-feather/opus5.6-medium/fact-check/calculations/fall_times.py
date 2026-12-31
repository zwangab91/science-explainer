# The Hammer and the Feather: independent check of the numbers on screen (simple drag law, not the film's own model)
from math import *
g=9.81;gm=1.625;rho=1.2
def t_drag(h,vt): return vt/g*acosh(exp(g*h/vt**2))          # exact fall time with drag proportional to speed squared
def t_vac(h,g=g): return sqrt(2*h/g)
m,L,w=.00119,.315,.05;A=.8*L*w                                # falcon feather measured in the Apollo journal: 31.5 cm, 1.19 g; 5 cm wide, 80% filled
print('no air, 1.15 m: %.3f s;  1.2 m: %.3f s;  Moon 1.13/1.18/1.2 m: %s s'%(t_vac(1.15),t_vac(1.2),', '.join('%.2f'%t_vac(h,gm) for h in(1.13,1.18,1.2))))
for Cd in(1.0,1.3,1.6):
    v=sqrt(2*m*g/(rho*Cd*A));print('feather, drag coefficient %.1f: steady %.2f m/s; 1.15 m in full air %.2f s, a tenth %.2f, a hundredth %.3f'%(Cd,v,t_drag(1.15,v),t_drag(1.15,v*sqrt(10)),t_drag(1.15,v*10)))
M=1.32;Ah=.39*.03+.15*.03
for Cd in(.8,1.1,1.4):
    v=sqrt(2*M*g/(rho*Cd*Ah));print('hammer, drag coefficient %.1f: top speed %.0f m/s; 1.15 m %.4f s (%.1f ms later than in no air); air push at 9.1 m/s = %.1f%% of weight'%(Cd,v,t_drag(1.15,v),(t_drag(1.15,v)-t_vac(1.15))*1e3,(9.1/v)**2*100))
Mm=7.346e22;rp=.8409e-15
for h in(1.13,1.2):print('Moon moves %.2e m = %.2e of a proton width (%.2f m fall)'%(M/Mm*h,M/Mm*h/(2*rp),h))
print('mass ratio %.0f with 1.19 g, %.0f with the 30 g printed in the report; gravity ratio %.3f'%(M/.00119,M/.03,1.62/9.81))
from datetime import datetime,timedelta
print('drop at',datetime(1971,7,26,13,34)+timedelta(hours=167,minutes=22,seconds=35),'UT')
p=.0624*.080;vb=sqrt(2*p*g/(rho*.6*pi*.035**2));print('paper ball 7 cm: %.2f s for 1.2 m; flat sheet at least %.2f s if it stayed level'%(t_drag(1.2,vb),t_drag(1.2,sqrt(2*p*g/(rho*1.2*.0624)))))
