import table as L,lab;from eng import *;from PIL import Image;import time
S=Image.new('RGB',(960,1620))
cam=Cam((0,9.2,-7.2),(0,0,-.1),44)
for i,(l,sw,on,wi) in enumerate(((2.6,-9,0,0),(5.,.5,.5,0),(60,99,1,1))):
    n=L.Needles(lambda t:l,0,.1)
    a=time.time();lab.begin();L.draw(cam,1.,1.,l,sw,on,wi,n(0));finish();S.paste(Image.fromarray(read()).resize((960,540)),(0,540*i));print(time.time()-a)
S.save('/tmp/t.jpg')
