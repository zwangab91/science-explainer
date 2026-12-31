from bl import *
import time
W=int(os.environ.get('RW',1920));SPP=int(os.environ.get('SPP',48))
s=reset(W,W*9//16,SPP,5)
Z0=1.75  # pole-tip height above table; nail length 6 -> table z=-4.6
LN=4.5;TBL=Z0-LN-1.15
nm=bpy.data.materials.new('nail');nm.use_nodes=True;nt=nm.node_tree;b=nt.nodes['Principled BSDF']
b.inputs['Base Color'].default_value=(.42,.43,.46,1);b.inputs['Metallic'].default_value=1;b.inputs['Roughness'].default_value=.3
tc=nt.nodes.new('ShaderNodeTexCoord');no=nt.nodes.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=9
mp=nt.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1,1,.12)
nt.links.new(tc.outputs['Object'],mp.inputs[0]);nt.links.new(mp.outputs[0],no.inputs[0])
rr=nt.nodes.new('ShaderNodeMapRange');rr.inputs['To Min'].default_value=.2;rr.inputs['To Max'].default_value=.46;nt.links.new(no.outputs[0],rr.inputs[0]);nt.links.new(rr.outputs[0],b.inputs['Roughness'])
sx=nt.nodes.new('ShaderNodeSeparateXYZ');nt.links.new(tc.outputs['Object'],sx.inputs[0])
gr=nt.nodes.new('ShaderNodeMapRange');gr.interpolation_type='SMOOTHERSTEP';nt.links.new(sx.outputs[2],gr.inputs[0])
mu=nt.nodes.new('ShaderNodeMath');mu.operation='MULTIPLY';nt.links.new(gr.outputs[0],mu.inputs[0]);nt.links.new(mu.outputs[0],b.inputs['Emission Strength'])
def glow(k,col=(1,1,1),lo=-.3,hi=-2.6):
    mu.inputs[1].default_value=k;b.inputs['Emission Color'].default_value=(*col,1)
    gr.inputs['From Min'].default_value=lo;gr.inputs['From Max'].default_value=hi
N=nail(nm,LN,.2);_e=N.modifiers.new('e','EDGE_SPLIT');_e.split_angle=math.radians(38);N.rotation_mode='QUATERNION'
# horseshoe
red=mat('red',(.55,.012,.015),0,.28,Coat_Weight=1.0,Coat_Roughness=.08);st=mat('st',(.62,.63,.66),1,.24)
def shoe(R=2.1,w=.62,d=.62,leg=3.0,tip=.55):
    pts=[(-R,0),(-R,tip-.001),(-R,tip),(-R,leg)]+[(R*math.cos(a),leg+R*math.sin(a)) for a in np.linspace(math.pi,0,40)[1:-1]]+[(R,leg),(R,tip),(R,tip-.001),(R,0)]
    v=[];f=[];mi=[]
    for i,(x,z) in enumerate(pts):
        if z<=leg:n=(1,0) if x<0 else(-1,0)
        else:l=math.hypot(x,z-leg);n=(-x/l,-(z-leg)/l)
        for q,dd in((-w,-d),(w,-d),(w,d),(-w,d)):v.append((x+n[0]*q,dd,z+n[1]*q))
    for i in range(len(pts)-1):
        for j in range(4):f.append((i*4+j,i*4+(j+1)%4,i*4+4+(j+1)%4,i*4+4+j));mi.append(1 if pts[i][1]<tip and pts[i+1][1]<=tip else 0)
    e=len(v)-4;f+= [(0,1,2,3),(e+3,e+2,e+1,e)];mi+=[1,1]
    o=mesh('shoe',v,f,red,False);o.data.materials.append(st);o.data.polygons.foreach_set('material_index',mi)
    bm=__import__('bmesh').new();bm.from_mesh(o.data);__import__('bmesh').ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(o.data)
    m=o.modifiers.new('b','BEVEL');m.width=.09;m.segments=4;m.limit_method='ANGLE';m.angle_limit=math.radians(40)
    return o
H=shoe();H.location=(2.1,0,Z0)
tm=mat('tab',(.05,.045,.045),0,.3)
mesh('t',[(-60,-40,TBL),(60,-40,TBL),(60,34,TBL),(-60,34,TBL)],[(0,1,2,3)],tm)
Ls=[area((-7,-6,7),(0,0,0),4,900,(1,.84,.66)),area((9,5,5),(1,0,0),5,1100,(.32,.52,1),2),area((-6,7,3),(0,0,0),2,500,(.4,.6,1),7),area((2,-9,-1),(0,0,-1),5,90,(.8,.88,1))]
Ls+=[area((-4,-13,5.5),(1.5,0,3),4,420,(1,.93,.85)),area((1,1,9),(1,0,TBL),3,650,(1,.8,.6)),area((0,16,16),(2,34,1),9,2200,(.12,.25,.6))]
mesh('back',[(-60,34,-20),(60,34,-20),(60,34,40),(-60,34,40)],[(0,1,2,3)],mat('bk',(.05,.06,.08),0,.9))
P=[l.data.energy for l in Ls]
def lights(k):
    for l,p in zip(Ls,P):l.data.energy=p*k
    bpy.context.scene.world.node_tree.nodes['Background'].inputs[1].default_value=k
C=cam((-3.4,-17.2,1.9),(1.2,0,-.42),46,2.0,17.6)
from mathutils import Quaternion
HANG=(Vector((0,0,Z0-.0)),Quaternion((1,0,0,0)))
# lying pose: axis along x-ish, head to the right
def lyingq():
    return Vector((1,-.35,0)).normalized().to_track_quat('Z','Y')
LQ=lyingq();LIE=(Vector((3.5,-1.6,TBL+.18)),LQ)
def pose(p,q):N.location=p;N.rotation_quaternion=q
def fall(tt):
    """tt seconds since release"""
    g=42.;tipgap=(Z0-LN)-TBL
    t1=math.sqrt(2*tipgap/g)
    if tt<t1:pose(Vector((0,0,Z0-.5*g*tt*tt)),HANG[1]);return
    u=tt-t1;v=g*t1*.28;t2=2*v/g
    h=max(0,v*u-.5*g*u*u) if u<t2 else 0
    # topple: angle grows exponentially
    T=.78;x=min(1,u/T);th=math.pi/2*(math.sinh(3.2*x)/math.sinh(3.2))
    if u>T:
        w=u-T;th=math.pi/2-abs(math.sin(w*15))*.075*math.exp(-w*6)
    d=Vector((1,-.35,0)).normalized();ax=(d*math.sin(th)+Vector((0,0,1))*math.cos(th)).normalized()
    tip=Vector((-2.4*smooth(u/T)*0,0,TBL+h+.17*math.sin(th)))-d*(1.5*smooth(u/T))
    pose(tip+ax*LN,Vector(ax).to_track_quat('Z','Y'))
def resting():fall(5.)
def snap(x):
    """x 0..1 from lying to hanging, accelerating"""
    resting();p0=N.location.copy();q0=N.rotation_quaternion.copy();e=x**2.4
    pose(p0.lerp(HANG[0],e)+Vector((0,0,.5*math.sin(math.pi*min(1,e)))),q0.slerp(HANG[1],min(1,x**1.8)))
