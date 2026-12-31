import lab as L;from eng import *;from PIL import Image;import time
def go(n,cam,**k):
    a=time.time();L.begin();L.draw(cam,**k);finish();Image.fromarray(read()).resize((960,540)).save(f'/tmp/L{n}.jpg',quality=90);print(n,time.time()-a)
L.live(5.,lambda t:0.)
go(0,Cam((-3.6,3.2,-4.4),(.2,-.25,4.2),40),al=0,ph=1.,on=1.)
go(1,Cam((-1.2,8.2,-3.4),(0,0,3.9),44),al=0.,ph=1.,on=1.,ytop=.3)
go(2,Cam((-3.2,1.9,3.4),(0,.8,.95),34),al=0,ph=1.,on=1.)
