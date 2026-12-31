# REWRITTEN: exact critical temperature and magnetization of the flat Ising model
import math
Tc=2/math.log(1+math.sqrt(2));print('Tc %.4f; the held frame at 2.16 is %.1f%% below'%(Tc,100*(1-2.16/Tc)))
for f in (.90,.97,.99): print('%.0f%% of Tc: %.3f'%(100*f,(1-math.sinh(2/(f*Tc))**-4)**.125))
print('atoms',450*450)
