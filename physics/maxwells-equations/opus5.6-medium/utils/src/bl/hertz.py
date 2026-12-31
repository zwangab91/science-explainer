# 1 unit = 10 cm. Hertz: spark oscillator far end of a hall, loop receiver near the camera
from lib import *
import json
wood=mat('wood',r=.38,coat=.25,noise=(2.2,(.10,.045,.02),(.30,.15,.07),(.35,7,7)),bump=(26,.06,4));dark=mat('dark',r=.35,coat=.4,noise=(3,(.045,.018,.009),(.13,.055,.025),(6,6,.6)))
brass=mat('brass',(.83,.55,.20),.18,1);cu=mat('cu',(.90,.42,.22),.22,1);zinc=mat('zinc',(.62,.65,.68),.33,1,bump=(6,.25,5));plast=mat('pl',r=.9,noise=(.35,(.20,.19,.165),(.27,.255,.22),(1,1,1)));glass=mat('glass',(.95,.99,.97),.02,0,1,1.47);ebon=mat('eb',(.012,.012,.013),.5);green=mat('gr',(.028,.036,.034),.8)
fl=mat('fl',r=.32,coat=.2,noise=(1.4,(.09,.045,.022),(.21,.115,.058),(.22,5,1)),bump=(20,.05,4))
for i in range(46):cube((-46+2.05*i,40,-8.1),(2.02,150,.2),fl,bv=.02)
cube((0,82,14),(120,.5,46),plast);cube((0,81.6,-3.5),(120,.4,9),dark);
for i in range(22):cube((-42+4*i,81.35,-3.6),(3.2,.2,6.6),wood,bv=.12)
cube((0,81.3,1.1),(120,.7,.35),dark,bv=.06);cube((8,81.4,12),(30,.3,14),green);cube((8,81.3,4.9),(31,.6,.6),wood,bv=.1);cube((8,81.3,19.1),(31,.6,.6),wood,bv=.1)
cube((-30,40,14),(.5,90,46),plast)
# far table with the oscillator
O=(-7.5,58,0)
def table(c,w,d,h=.0):
    cube((c[0],c[1],h-.2),(w,d,.4),wood,bv=.06)
    for sx in(-1,1):
        for sy in(-1,1):cube((c[0]+sx*(w/2-.5),c[1]+sy*(d/2-.5),(h-8.2)/2-.1),(.6,.6,8-.2+h),dark,bv=.05)
table(O,26,9)
for s in(-1,1):
    cyl((O[0]+s*5.2,O[1],2.6),.22,5.2,glass);cyl((O[0]+s*5.2,O[1],.12),.7,.24,dark,bv=.04);cyl((O[0]+s*5.2,O[1],5.3),.3,.5,ebon,bv=.04)
    cyl((O[0]+s*5.4,O[1],5.6),.09,9.6,brass,(0,math.pi/2,0));sph((O[0]+s*.62,O[1],5.6),.42,brass);sph((O[0]+s*10.6,O[1],5.6),1.5,zinc)
cyl((O[0]+1.5,O[1]+2.4,1.5),1.1,5.6,ebon,(0,math.pi/2,0),bv=.08)
for s in(-1,1):cyl((O[0]+1.5+s*3.0,O[1]+2.4,1.5),1.5,.3,wood,(0,math.pi/2,0),bv=.05);tube([(O[0]+1.5+s*2.6,O[1]+2.4,2.6),(O[0]+1.5+s*2.3,O[1]+2.0,4.0),(O[0]+s*1.2,O[1]+.4,5.4),(O[0]+s*1.1,O[1],5.6)],.05,cu)
cube((O[0]+1.5,O[1]+2.4,.1),(7.4,3,.2),dark,bv=.05)
# near table and receiver loop : loop plane holds the spark direction (x) so the electric field drives it
R=(6.2,6,0);table(R,15,7)
cube((R[0],R[1],.15),(3,2.4,.3),dark,bv=.06);cyl((R[0],R[1],1.2),.16,2.1,dark);cube((R[0],R[1],2.35),(.7,.5,.35),dark,bv=.06)
rr=2.3;cz=2.3+rr;ga=math.pi/2
pts=[(R[0]+rr*math.cos(ga+.055+(2*math.pi-.11)*i/160),R[1],cz+rr*math.sin(ga+.055+(2*math.pi-.11)*i/160)) for i in range(161)];tube(pts,.075,cu)
S2=(R[0],R[1],cz+rr)
for s in(-1,1):sph((R[0]+s*.115,R[1],cz+rr),.10,brass,seg=32)
S1=(O[0],O[1],5.6)
cam=A.get('cam','w')
if cam=='w':camera((2.5,-13.5,8.6),(1.2,30,1.5),33,4.5,(R[0],R[1],5))
else:camera((R[0]-1.6,-1.2,7.6),(R[0]-.25,R[1],cz+rr-.55),58,4,S2)
json.dump(dict(s1=proj(S1),s2=proj(S2),r1=[proj((S1[0]+dx,S1[1],S1[2])) for dx in(-.2,.2)],r2=[proj((S2[0]+dx,S2[1],S2[2])) for dx in(-.015,.015)],C=dict(loc=list(sc.camera.location),rot=[list(r) for r in sc.camera.matrix_world.to_3x3()],lens=sc.camera.data.lens),S1=S1,S2=S2),open(BL+f'/../a/hz_{cam}.json','w'))
a=light('AREA',(-20,10,26),0,(.42,.58,1),14,(4,34,-4));b=light('AREA',(26,30,24),0,(.45,.6,1),12,(-4,50,0));s1=light('POINT',(S1[0],S1[1]-.5,S1[2]),0,(.62,.72,1),.15);s2=light('POINT',(S2[0],S2[1]-.12,S2[2]+.02),0,(.62,.72,1),.03)
def go(x,y,z):a.data.energy=x;b.data.energy=x*.5;s1.data.energy=y;s2.data.energy=z
go(16000,0,0);render(f'hz_{cam}_a');go(0,60000,0);render(f'hz_{cam}_s1');go(0,0,300);render(f'hz_{cam}_s2')
