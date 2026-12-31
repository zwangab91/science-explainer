# The film's shadow path (cache/ecl.npy) against Fred Espenak's published central line for 16 July 2186 (EclipseWise). Run: python3 eclipse_path.py PATH
import numpy as np,sys
E=np.load(sys.argv[1].rstrip('/')+'/src/film/cache/ecl.npy')
for t,la,lo in((14,4+20/60,-73-27.3/60),(14.5,7+20.4/60,-60-35.9/60),(15,7+45.7/60,-50-32.4/60),(15.5,6+15.1/60,-41-10/60),(16,2+44.2/60,-31-1.7/60),(16.5,-3-49.7/60,-17-8.1/60)):
    a,b=np.interp(t,E[:,0],E[:,1]),np.interp(t,E[:,0],E[:,2]);print('%5.2f UT  film %+6.2f %+7.2f   published %+6.2f %+7.2f   apart %3.0f km'%(t,a,b,la,lo,111.2*np.hypot(a-la,(b-lo)*np.cos(np.radians(la)))))
