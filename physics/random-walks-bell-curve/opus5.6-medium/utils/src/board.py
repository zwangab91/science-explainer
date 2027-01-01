"""The brass peg board. Units: mm. Board face at z=0, balls roll in a plane at z=2."""
import numpy as np
from rl import *
P,DY,PR,ROWS,BW,WH=3.6,3.6*.8660254,.7,28,3,45;YB=-ROWS*DY-112;BT=-ROWS*DY-4;BZ=2.;BR=.55;OW=2.3
peg=lathe([(0,4.6),(.35,4.52),(.58,4.33),(.7,4.05),(.7,0)],44);ROTX=rot((1,0,0),np.pi/2)
TO=64
MATS=[mat(3,(.055,.028,.016),.38,.5,-1,.035),mat(1,(.93,.68,.34),.22),mat(1,(.62,.64,.68),.10),mat(3,(.13,.055,.024),.30,.8,-1,.03),mat(1,(.93,.68,.34),.30),mat(5,(.020,.048,.085),.9,.15,-1,3.),mat(1,(1.,.42,.10),.12),mat(3,(.10,.05,.026),.35,.7,-1,.02)]
def B(cx,cy,cz,sx,sy,sz,r,ma): return inst(rbox(sx,sy,sz,r),ma,M((cx,cy,cz)))
def seg(x0,y0,x1,y1,th,ma):
    L=np.hypot(x1-x0,y1-y0);a=np.arctan2(y1-y0,x1-x0);return inst(rbox(L/2+th,th,2.1,.12),ma,M(((x0+x1)/2,(y0+y1)/2,2.1),rot((0,0,1),a)))
def build():
    I=[B(0,(TO+YB)/2-6,-2,WH+9,(TO-YB)/2+14,2,.6,5)]
    for k in range(ROWS):
        for x in np.arange(-60+(k%2)*P/2,61,P):
            if abs(x)<WH-1.2:I.append(inst(peg,1,M((x,-k*DY,0),ROTX)))
    d=rbox(.15,(BT-YB)/2,2.1,.1)
    for x in np.arange(-WH+BW,WH-.5,BW):I.append(inst(d,4,M((x,(BT+YB)/2,2.1))))
    I+=[seg(-WH,34,-OW,7,.3,4),seg(WH,34,OW,7,.3,4),seg(-OW,7,-OW,4.2,.3,4),seg(OW,7,OW,4.2,.3,4)]
    fw=4.5;h=(TO-YB)/2+14;cy=(TO+YB)/2-6
    I+=[B(-WH-fw-.0,cy,1.5,fw,h,6,1.2,3),B(WH+fw,cy,1.5,fw,h,6,1.2,3),B(0,YB-fw,1.7,WH+2*fw,fw,6.2,1.2,3),B(0,TO+fw+2,1.7,WH+2*fw,fw,6.2,1.2,3)]
    # table
    I.append(B(0,YB-2*fw-10,0,900,10,400,1,7))
    return merge(I)
