import time,sys;from eng import *;from PIL import Image
import numpy as np
from physics import psi_out,psi_ode
lib.table(R12,R12,RS);A=np.linspace(.05,1.56,25);e=[abs(lib.q_sky(a)-psi_out(R12,RS,a)) for a in A];print('render table vs quadrature, max err deg',np.degrees(max(e)),'crit',np.degrees(lib.crit()),np.degrees(lib.q_sky(lib.crit())))
W,H=960,540;r=math.radians
def s(n,**k):
    t=time.time();o=raw(W=W,H=H,**k);t1=time.time();Image.fromarray(post(o)).save(f'/tmp/{n}.png');print(n,round(t1-t,2),round(time.time()-t1,2))
s('a',fig=1,cx=.6,cz=-3.2,cy=1.35,yaw=r(-9),pitch=r(9),fov=r(75))
s('b',fig=1,figh=r(150),cx=0,cz=-2.6,cy=1.3,yaw=0,pitch=r(-3),fov=r(48))
s('c',rs=1.,cy=1.7,pitch=r(10));s('d',cy=1.7,pitch=r(10),tint=1)
s('e',proj=1,pitch=r(89.9),fov=r(340),tint=1,dash=1)
s('f',mode=1,cy=60000.,fov=r(42),grid=.5,poles=1,ground=1.3)
t=time.time();o=city(W,H,-10.,11.,-52.,r(10),r(-2),r(60),0.,14.5,0.,12.,1.5,0.);print(time.time()-t);Image.fromarray(post(o)).save('/tmp/g.png')
im=[np.asarray(Image.open(f'/tmp/{c}.png')) for c in 'abcdefg']+[np.zeros((H,W,3),np.uint8)]
Image.fromarray(np.vstack([np.hstack(im[i:i+2]) for i in(0,2,4,6)])).save('/tmp/sheet.png')
