from bl import *
gl=mat('gl',(1,1,1),0,0,1,1.45)[0]; bs=mat('br',(.82,.55,.25),.25,1)[0]; blk=mat('bk',(.02,.02,.02),.35)[0]
on=arg('on','1')=='1'
fil=mat('f',(.3,.3,.3),.5,em=(1,.62,.25),es=900 if on else 0)[0]
prof=[(.0,2.35),(.35,2.31),(.72,2.12),(.95,1.75),(1.0,1.40),(.92,1.02),(.70,.62),(.48,.30),(.40,.02),(.40,-.12)]
def smooth(p,n=3):
    for _ in range(n): p=[p[0]]+[q for a,b in zip(p,p[1:]) for q in(((a[0]*.75+b[0]*.25),(a[1]*.75+b[1]*.25)),((a[0]*.25+b[0]*.75),(a[1]*.25+b[1]*.75)))]+[p[-1]]
    return p
o=smooth(prof); inn=[(max(0,x-.025),z-(.025 if x<.5 and z>1 else 0)) for x,z in reversed(o)]
Z=1.15
lathe(o+inn,gl,(0,0,Z),128,0)
# screw base
b=[(0,-.95),(.12,-.95),(.2,-.86),(.40,-.78)]
for i in range(5): z=-.75+i*.13; b+=[(.40,z),(.435,z+.045),(.435,z+.075),(.40,z+.12)]
b+=[(.42,-.06),(.42,.05),(.39,.06)]
lathe(b,bs,(0,0,Z),96,30); lathe([(0,-1.15),(.62,-1.15),(.66,-1.05),(.66,-.55),(.52,-.42),(.45,-.42),(.45,-.9),(0,-.9)],blk,(0,0,Z),96)
rod((0,0,Z),(0,0,Z+.75),.07,gl)
for s in(-1,1): rod((s*.05,0,Z+.7),(s*.42,0,Z+1.45),.012,bs)
pts=[]
N=700
for i in range(N+1):
    u=i/N; x=-.42+.84*u; a=u*2*math.pi*46; pts.append((x+.0*math.sin(a),.035*math.cos(a),Z+1.45+.10*math.sin(math.pi*u)+.035*math.sin(a)))
cu=bpy.data.curves.new('c','CURVE'); cu.dimensions='3D'; cu.bevel_depth=.009; sp=cu.splines.new('POLY'); sp.points.add(N)
for p,q in zip(sp.points,pts): p.co=(*q,1)
ob=bpy.data.objects.new('c',cu); sc.collection.objects.link(ob); cu.materials.append(fil)
wd=wood('d',(.03,.013,.007),(.13,.06,.028),(.4,5,1),(.15,.35)); box((0,2,-.25),(30,16,.5),wd,.02)
box((0,8,4),(40,.3,20),mat('w',(.05,.055,.075),.9)[0],0)
if on:
    q=light((0,-.0,Z+1.62),None,.10,300,(1,.66,.32),kind='POINT'); q.visible_transmission=False; q.visible_glossy=False
light((-5,-2,5),(0,0,1.5),2,60,(.5,.65,1),4); light((5,3,4),(0,0,1.5),1.5,45,(.6,.7,1),3)
world((.3,.4,.7),.04)
cam((0,-9,2.5),(0,0,2.05),58,9,.6); render('hi/bulb_%s.exr'%('on' if on else 'off'))
