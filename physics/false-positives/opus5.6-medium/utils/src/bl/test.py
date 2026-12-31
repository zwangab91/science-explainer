# 1 unit = 10 cm. A test cassette on a wooden table in morning light.
from lib import *
wood=mat('wood',r=.42,noise=(1.6,(.23,.12,.055),(.42,.25,.13),(.6,9,9)),coat=.15)
pl=mat('pl',(.86,.87,.88),.32,coat=.25);strip=mat('strip',(.9,.89,.86),.85);well=mat('well',(.78,.78,.77),.5);pap=mat('pap',(.80,.78,.73),.85);ink=mat('ink',(.10,.11,.13),.8)
mug=mat('mug',(.10,.21,.28),.25,coat=.6);cof=mat('cof',(.05,.022,.01),.08);wall=mat('wall',(.46,.44,.42),.9,bump=(14,.1,4));lin=mat('lin',(.55,.52,.47),.95,bump=(90,.25,2));lf=mat('lf',(.07,.17,.06),.45,coat=.2);pot=mat('pot',(.62,.33,.2),.8)
T=.042;cube((0,2,-.1+T),(30,14,.2),wood);cube((0,8.6,8),(40,.4,20),wall)
# body with a window and a well cut through
b=cube((0,0,.05),(.72,.21,.10),pl);bevel(b,.012,12)
def cut(loc,size,bv):
    c=cube(loc,size,None,bv=bv);c.modifiers['b'].segments=14;[setattr(p,'use_smooth',False) for p in c.data.polygons];c.hide_render=True;m=b.modifiers.new('x','BOOLEAN');m.object=c;m.operation='DIFFERENCE';return c
cut((.03,0,.118),(.19,.062,.06),.012)
c=cyl((-.21,0,.095),.034,.06,None,v=64);c.scale=(1.25,1,1);c.hide_render=True;m=b.modifiers.new('x','BOOLEAN');m.object=c
for p in b.data.polygons:p.use_smooth=False
cube((.03,0,.0895),(.21,.08,.004),strip);c=cyl((-.21,0,.0665),.032,.004,well);c.scale=(1.25,1,1)
for x in(.27,.285,.30,.315,.33):cube((x,0,.101),(.005,.13,.006),pl,bv=.002)
# printed C and T marks
def txt(s,loc,size):
    bpy.ops.object.text_add(location=loc);o=bpy.context.object;o.data.body=s;o.data.size=size;o.data.align_x='CENTER';o.data.align_y='CENTER';o.data.extrude=.0004;o.data.materials.append(ink);return o
txt('C',(.075,.056,.1004),.030);txt('T',(-.005,.056,.1004),.030)
# leaflet, folded cloth, mug, plant
random.seed(3)
g=[];o=cube((1.15,.75,.006+T),(1.25,1.7,.006),pap,(0,0,-.32))
import math as M
for i in range(17):
    y=.68-i*.075;w=(.95 if i%6 else .5)*(1-.2*random.random());x=-.5+w/2
    if i%6==5:continue
    q=(1.15+x*M.cos(-.32)-y*M.sin(-.32),.75+x*M.sin(-.32)+y*M.cos(-.32),.0098+T);cube(q,(w,.018 if i else .05,.0006),ink,(0,0,-.32))
lathe([(.0,.02),(.36,.02),(.40,.06),(.42,.2),(.42,.9),(.405,.93),(.385,.9),(.385,.15),(.0,.12)],(-1.25,1.35,T),mug);cyl((-1.25,1.35,.70),.384,.02,cof)
tube([(-1.25-.40-.0,1.35,.74),(-1.25-.58,1.35,.76),(-1.25-.68,1.35,.62),(-1.25-.68,1.35,.42),(-1.25-.58,1.35,.28),(-1.25-.40,1.35,.26)],.05,mug)
lathe([(.0,.0),(.5,.0),(.66,1.0),(.70,1.02),(.70,1.14),(.62,1.14),(.6,1.0),(.0,1.0)],(1.9,4.6,T),pot)
for i in range(46):
    a=random.random()*6.28;t=.25+random.random()*1.0;L=1.0+random.random()*.9;v=[];n=9
    for k in range(n+1):
        u=k/n;r=L*M.sin(t)*u;z=1.0+L*M.cos(t)*u*1.3-.5*u*u*L*M.sin(t);w=.13*M.sin(M.pi*min(1,.06+u*.94))**.8
        for s in(-1,1):v.append((1.9+r*M.cos(a)-s*w*M.sin(a),4.6+r*M.sin(a)+s*w*M.cos(a),z+.03*abs(s)))
    mesh('leaf',v,[(2*k,2*k+1,2*k+3,2*k+2) for k in range(n)],lf)
# morning window from the left, with bars that throw soft shadows
light('AREA',(-7,4.5,5.2),900,(1,.83,.62),2.2,(0,.3,0));light('AREA',(3,-5,7),260,(.62,.76,1),6,(0,.5,0));bg((.05,.06,.08),1)
for x in(-.35,.35):cube((-5.4+x*1.2,3.6+x*1.6,4.0),(.10,.10,4),wall)
for cam,nm in(((-.50,-1.75,1.25),'test_wide'),((-.045,-.50,.70),'test_macro')):
    if nm=='test_wide':camera(cam,(.12,.36,.10),44,5,(0,0,.08))
    else:camera(cam,(.015,.0,.07),58,9,(.03,0,.07))
    print(nm,'strip corners (x0y0,x1y0,x1y1,x0y1)',[proj((.03+sx*.093,sy*.029,.0917)) for sx,sy in((-1,-1),(1,-1),(1,1),(-1,1))],'C',proj((.075,0,.0917)),'T',proj((-.005,0,.0917)),flush=True)
    render(nm)
