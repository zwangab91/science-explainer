import time;from space import *;from PIL import Image
o=[];
def sh(): finish();o.append(np.array(Image.fromarray(read()).resize((960,540))))
P=cam((0,1.2,14),(0,0,0),28)
t=time.time();bg(0);space(P,[('up',(-1.05,.7,0),1),('up',(1.15,.55,.2),1),('down',(0,-1.15,.1),1)],[((0,0,0),2.9,(1.,.45,.25),1.)]);sh();print(time.time()-t)
bg(0);P=cam((0,2.5,24),(0,0,0),28);c=pk(207)*.52;top=-1.6
space(P,[('mu',(-5,-1.55+1.3,0),1.3)],[],[((-5,2.6,0),(5,2.6,0),.10),((0,-4.5,-.3),(0,3.0,-.3),.16),((-5,2.6,0),(-5,-1.6,-1.9),.03),((5,2.6,0),(5,-1.6,-1.9),.03),('d',(-5,-1.6,0),2.2),('d',(5,-1.6,0),2.2)])
c=c+np.array([5,-1.6-c[:,1].min()+.26,0]);balls(P,c,.26,(1.,.62,.05),aoc(c-c.mean(0),2));sh()
PL(fb,t=0.,k=.6);sh()
SUN(fb,t=3.,r=.36,k=1.,c0=(0.,0.));sh()
CELL(fb,z=5.,k=1.,t=0.);sh()
bg(0);P=cam((0,0,14),(0,0,0),28);n=pk(197)*.5;col=np.where((np.arange(197)%197<79)[:,None],(1.,.30,.16),(.30,.48,.95));edots(P,CARB,2.2,(1.,.55,.08),.5,.02,0);sh()
bg(0);balls(P,n,.25,col,aoc(n,1.7));sh()
from table import *
table((-6,30,52),(-4,9,-3),38,[(k,slot(k),MR) for k in KIND]);sh()
Image.fromarray(np.concatenate([np.concatenate(o[i:i+2],1) for i in range(0,8,2)])).save('/tmp/b.png')
