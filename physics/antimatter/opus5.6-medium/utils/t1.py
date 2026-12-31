import time
from stairs import *
fb.use();fb.clear();seti(0,2)
cam=Cam((0,5.2,9.5),(0,.4,1.0),38);t=time.time();stairs(cam,0,occ1=30,hs=.4,hero=(1.72,GP+RB,-1.2));finish();a=read();print(time.time()-t);Image.fromarray(a).resize((960,540)).save('/tmp/a.png')
fb.use();fb.clear();seti(-1,0)
cam=Cam((4,4.5,9.5),(0,-1.2,2.0),38);stairs(cam,0,hero=(0,-2*HS+RB+.3,2.6),landing=1.);finish();Image.fromarray(read()).resize((960,540)).save('/tmp/b.png')
