import sys;sys.path.insert(0,__file__.rsplit('/',1)[0])
from lib import *
import numpy as np,time
# 100 x 100 porcelain cups of tea on a dark polished floor of tables. units: 1 = 10 cm
bg((.035,.05,.09),1)
por=mat('por',(.86,.85,.82),.18,coat=.6);tea=mat('tea',(.23,.055,.008),.06);gold=mat('gold',(.9,.55,.2),.22,1)
tab=mat('tab',(.05,.022,.011),.28,noise=(1.2,(.035,.015,.008),(.085,.038,.018),(.25,3,1)))
def cupmesh():
    cup=[(0,.10),(.20,.10),(.22,.0),(.25,.0),(.26,.09),(.36,.2),(.44,.42),(.475,.68),(.485,.70),(.47,.705),(.455,.69),(.42,.43),(.34,.23),(.22,.14),(0,.13)]
    sau=[(0,.02),(.3,.02),(.42,.03),(.72,.11),(.735,.125),(.72,.135),(.42,.06),(.30,.05),(0,.05)]
    o=lathe([(r,z+.045) for r,z in cup],(0,0,0),por,n=48);s=lathe(sau,(0,0,0),por,n=48)
    t=lathe([(.448,.6),(.44,.598),(0,.598)],(0,0,0),tea,n=48)
    h=tube([(.45+.21*math.sin(a),0,.42+.17*math.cos(a)) for a in np.linspace(.12,math.pi-.12,16)],.032,por)
    g=tube([(.478*math.cos(a),.478*math.sin(a),.748) for a in np.linspace(0,2*math.pi,49)[:-1]],.008,gold,True)
    bpy.ops.object.select_all(action='DESELECT')
    for q in(h,g):q.select_set(True)
    bpy.context.view_layer.objects.active=h;bpy.ops.object.convert(target='MESH')
    bpy.ops.object.select_all(action='DESELECT')
    for q in(o,s,t,h,g):q.select_set(True)
    bpy.context.view_layer.objects.active=o;bpy.ops.object.join();return bpy.context.object
c0=cupmesh();R=np.random.default_rng(4);SP=2.3;N=100
col=bpy.data.collections.new('cups');sc.collection.children.link(col)
for i in range(N):
    for j in range(N):
        o=bpy.data.objects.new('c',c0.data);o.location=((i-50)*SP+R.normal()*.03,j*SP+R.normal()*.03,0);o.rotation_euler=(0,0,R.uniform(-.5,.5)-.6);col.objects.link(o)
c0.hide_render=True
cube((0,100*SP/2,-.05),(4000,4000,.1),tab)
W=N*SP
# rows of hanging lamps (warm pools), one cool window wall far away
for i in range(-3,4):
    for j in range(0,7): light('AREA',(i*34,4+j*36,17),2600,(1,.72,.42),3.2)
light('AREA',(-150,120,60),90000,(.45,.62,1),90,to=(0,110,0))
