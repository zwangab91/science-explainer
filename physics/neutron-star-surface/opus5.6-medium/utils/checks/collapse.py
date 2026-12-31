# limits of the squeezed-star scene (units: rs = 2GM/c^2 = 1)
import math,numpy as np
RS=4134.675;B=math.sqrt(27)/2;x=9/8;a=math.asin(B/x*math.sqrt(1-1/x))
print('smallest self-supporting star (Buchdahl): %.2f km across; sky half-angle %.1f deg, %.1f%% of the sky'%(2*x*RS/1000,math.degrees(a),50*(1-math.cos(a))))
E=math.sqrt(1-1/x);print('ground falling from rest there: sky half-angle at the horizon %.1f deg'%math.degrees(math.atan2(B,.5*(1/E-E*B*B))))
r=np.linspace(1,x,2000001);r=(r[1:]+r[:-1])/2;print('fall time on the ground clock: %.1f microseconds'%(np.sum(1/np.sqrt(1/r-1/x))*(x-1)/2e6*RS/299.792458))
