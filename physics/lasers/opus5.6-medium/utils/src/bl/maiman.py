from lib import *
al=mat('al',(.86,.87,.9),.16,1,bump=(300,.05,2));alb=mat('alb',(.75,.76,.78),.34,1);blk=mat('blk',(.02,.02,.022),.35,coat=.3)
wood=mat('wood',r=.42,noise=(3,(.06,.03,.016),(.16,.085,.04),(1,9,9)),coat=.25)
ruby=mat('ruby',(.95,.09,.13),.02,0,1,1.76);silver=mat('sil',(.96,.95,.93),.06,1)
RE=mat('rubyglow',(.95,.03,.05),.05,0,.85,1.76,em=(1,.03,.03),es=3)
glass=mat('glass',(1,1,1),.0,0,1,1.46);XE=mat('xe',(.9,.95,1),.05,0,.9,1.2,em=(.82,.92,1),es=1)
cube((0,0,-3.3),(60,60,.4),wood)
# half reflector shell (open to camera), axis x
def shell(r0,r1,L,a0,a1,M,n=80):
    v=[];f=[]
    for i in range(n+1):
        a=a0+(a1-a0)*i/n
        for r in(r0,r1):
            for x in(-L/2,L/2):v.append((x,-r*math.cos(a),r*math.sin(a)))
    for i in range(n):
        k=4*i;m=k+4;f+=[(k,k+1,m+1,m),(k+2,m+2,m+3,k+3),(k,m,m+2,k+2),(k+1,k+3,m+3,m+1)]
    f+=[(0,2,3,1),(4*n,4*n+1,4*n+3,4*n+2)];o=mesh('sh',v,f,M,False);bevel(o,.02,2);return o
shell(1.75,2.0,5.2,math.radians(78),math.radians(330),al)
for s in(-1,1):
    lathe([(.62,0),(2.12,0),(2.12,.28*s),(.62,.28*s),(.62,0)],(2.6*s,0,0),alb,'x').modifiers.new('e','EDGE_SPLIT').split_angle=.6
    for k in range(6):
        a=k*math.pi/3+.3;cyl((2.93*s,1.8*math.cos(a),1.8*math.sin(a)),.1,.12,blk,(0,math.pi/2,0),.015,6)
    cube((2.6*s,0,-2.6),(.5,1.6,1.4),alb,bv=.05)
cyl((0,0,0),.5,1.9,ruby,(0,math.pi/2,0),.02);core=cyl((0,0,0),.44,1.8,RE,(0,math.pi/2,0),.02)
for s in(-1,1):cyl((s*.965,0,0),.49,.02,silver,(0,math.pi/2,0))
cyl((-1.9,0,0),.2,1.8,alb,(0,math.pi/2,0));lathe([(.36,0),(.52,0),(.52,1.7),(.36,1.7)],(.98,0,0),alb,'x')
def helix(R,turn=4.0,L=2.5,n=420):return [(-L/2+L*i/n,R*math.cos(2*math.pi*turn*i/n),R*math.sin(2*math.pi*turn*i/n)) for i in range(n+1)]
h=helix(1.08);tube(h,.2,glass);inn=tube(h,.125,XE)
for p,s in((h[0],-1),(h[-1],1)):tube([p,(p[0]+s*.25,p[1]*1.02,p[2]-.0),(p[0]+s*.4,-1.2,-1.5),(p[0]+s*.4,-1.6,-3.0),(p[0]+s*2.2,-2.6,-3.02),(p[0]+s*9,-3.2,-3.02)],.07,blk);
amb=[light('AREA',(-6,-7,7),900,(.75,.85,1),4,(0,0,0)),light('AREA',(8,-3,5),500,(1,.75,.5),3,(0,0,0)),light('AREA',(0,6,6),500,(.6,.75,1),5,(0,0,0))]
def E(M,e):M.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=e
camera((4.6,-12.2,3.9),(1.15,0,-.3),56,4,(0,-.6,0))
print('P',proj((-.97,0,0)),proj((.97,0,0)),proj((3,0,0)),proj((12,0,0)),flush=True)
E(XE,0);E(RE,0);core.hide_render=True;bg((.02,.025,.035),1);render('mai_amb')
show(amb,0);bg((0,0,0),0);E(XE,40);render('mai_flash');E(XE,0);core.hide_render=False;E(RE,6);render('mai_ruby')
