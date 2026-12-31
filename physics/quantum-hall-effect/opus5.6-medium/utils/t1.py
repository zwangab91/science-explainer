import time;from marb import *
def S(n,f):
    begin();t=time.time();f();finish();flush();Image.fromarray(read()).resize((960,540)).save(n);print(n,time.time()-t)
S('t1.png',lambda:lab(Cam((-.75,.75,1.1),(0,.06,0),34),A=(1,0,0,0)))
S('t2.png',lambda:lab(Cam((-1.2,2.0,4.0),(0,.7,-.2),40),A=(1,1,1,0)))
S('t3.png',lambda:lab(Cam((0,2.6,3.6),(0,0,.1),40),A=(3,0,0,0)))
S('t4.png',lambda:lab(Cam((.1,1.3,3.1),(.65,.3,-.1),36),A=(1,0,0,1)))
for i,a in enumerate([(0,0,0,0,0),(1,0,0,0,0),(0,1,0,0,0),(0,0,.35,0,.3),(0,0,.8,0,.8),(0,0,1,.3,1),(0,0,1,1,1)]): S(f'd{i}.png',lambda:don(Cam((-1.6,2.6,5.2),(0,.9,0),32),A=a))
ims=[Image.open(f'{n}.png') for n in ['t1','t2','t3','t4','d0','d1','d2','d3','d4','d5','d6']];W_=Image.new('RGB',(960*3,540*4))
for i,m in enumerate(ims): W_.paste(m,(i%3*960,i//3*540))
W_.resize((1920,1440)).save('sheet.png')
