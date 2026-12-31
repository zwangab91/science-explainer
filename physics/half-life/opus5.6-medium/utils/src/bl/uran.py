from lib import *
S=10. # scene unit = 0.1 mm*... 1 unit = 1 cm
slate=mat('sl',(.035,.037,.042),.42,bump=(9,.25,10),noise=(1.6,(.02,.022,.026),(.055,.057,.062),(1,1,1)))
ur=mat('u',(.20,.19,.18),.36,1,bump=(24,.55,8),noise=(7,(.10,.085,.07),(.30,.28,.26),(1,1,1)))
cube((0,0,-.25),(40,30,.5),slate)
o=cube((0,0,.187),(.374,.374,.374),ur,(0,0,.5),.018)
# pencil for scale: 0.7 cm wide hexagon
ye=mat('ye',(.80,.36,.03),.28,coat=.5);wd=mat('wd',(.62,.40,.22),.7,noise=(4,(.50,.30,.15),(.72,.5,.3),(1,1,9)));gr=mat('gr',(.03,.03,.034),.3,.4)
ang=.30;d=V((math.cos(ang),math.sin(ang),0));P0=V((-.62,-.42,.0))
def ax(s,r1,r2,s0,s1,M,v): 
    c=P0+d*(s0+s1)/2;o=cyl((c.x,c.y,.35),r1,abs(s1-s0),M,(0,math.pi/2,ang),0,v,r2);return o
for s0,s1,r1,r2,M,vv in((-9,-1.9,.40,.40,ye,6),(-1.9,-.32,.385,.085,wd,48),(-.32,0,.085,.012,gr,32)):
    c=P0+d*((s0+s1)/2);o=cyl((c.x,c.y,.35),r1,s1-s0,M,(0,math.pi/2,0),0,vv,r2);o.rotation_mode='XYZ';o.rotation_euler=(0,math.pi/2,ang)
camera((1.3,-5.4,2.0),(-.42,-.1,.22),62,5.6,(0,-.15,.2))
bg((.10,.13,.2),.06);light('AREA',(-4,3,5),75,(.62,.76,1),4,(0,0,0));light('AREA',(5,-1,4),60,(1,.75,.5),2,(0,0,0))
import json
json.dump(dict(cube=[proj((x,y,z)) for x in(-.187,.187) for y in(-.187,.187) for z in(0,.374)],c=proj((0,0,.187)),r=proj((.374,0,.187))),open(os.path.join(OUT,'uran.json'),'w'))
render('uran')
