import sys,lab,cone,ring;from eng import *;from PIL import Image;import time
S=Image.new('RGB',(1920,1620));k=0
def put(f):
    global k
    a=time.time();lab.begin();f();finish();S.paste(Image.fromarray(read()).resize((960,540)),(k%2*960,k//2*540));k+=1;print(round(time.time()-a,2))
c=Cam((0,6.6,-4.6),(0,.45,-.1),40)
put(lambda:cone.draw(c,1,0,1.,1,.5,wg=1))
put(lambda:cone.draw(c,1,0,.75,1,1.,psa=1.0,arr=1,ants=1,trail=1))
put(lambda:cone.draw(c,1,0,.75,1,1.,psa=2.2,arr=1,ants=1,trail=1))
put(lambda:ring.draw(Cam((-2.6,2.6,-5.2),(0,.1,0),38),1,0))
put(lambda:ring.draw(Cam((-5.2,4.6,-4.2),(0,0,.6),42),1,0,op=0,sheet=1))
put(lambda:ring.draw(Cam((0.,0,-16),(0,0,0),20),1,0,op=0,pl=1,hole=1))
S.save('/tmp/t.jpg')
