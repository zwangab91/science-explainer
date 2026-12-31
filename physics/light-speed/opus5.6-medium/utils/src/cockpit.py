import os;ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import bpy,math,sys
from mathutils import Vector
S=bpy.context.scene
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene
def mat(n,col,met=0,ro=.5,em=None,es=0):
    m=bpy.data.materials.new(n);m.use_nodes=True;b=m.node_tree.nodes.get('Principled BSDF')
    b.inputs['Base Color'].default_value=(*col,1);b.inputs['Metallic'].default_value=met;b.inputs['Roughness'].default_value=ro
    if em:b.inputs['Emission Color'].default_value=(*em,1);b.inputs['Emission Strength'].default_value=es
    return m
hull=mat('hull',(.10,.11,.125),.7,.38);dark=mat('dark',(.03,.032,.036),.2,.55);seat=mat('seat',(.05,.05,.055),0,.6);suit=mat('suit',(.62,.60,.56),0,.55);helm=mat('helm',(.8,.8,.78),0,.18);rub=mat('rub',(.012,.012,.013),0,.7)
cy=mat('cy',(0,0,0),0,.5,(.25,.75,1),5);am=mat('am',(0,0,0),0,.5,(1,.5,.15),6);wh=mat('wh',(0,0,0),0,.5,(.8,.9,1),4);org=mat('org',(.75,.2,.04),0,.5)
def bev(o,w=.02,s=3):
    m=o.modifiers.new('b','BEVEL');m.width=w;m.segments=s;m.limit_method='ANGLE'
    for p in o.data.polygons:p.use_smooth=True
def beam(a,b,w,d,m,bv=.02):
    a=Vector(a);b=Vector(b);v=b-a;bpy.ops.mesh.primitive_cube_add(size=1,location=(a+b)/2);o=bpy.context.object
    o.scale=(w,d,v.length);o.rotation_mode='QUATERNION';o.rotation_quaternion=v.to_track_quat('Z','Y');bpy.ops.object.transform_apply(location=False,rotation=False,scale=True);bev(o,bv);o.data.materials.append(m);return o
def cube(l,s,m,rot=(0,0,0),bv=.015):
    bpy.ops.mesh.primitive_cube_add(size=1,location=l,rotation=rot);o=bpy.context.object;o.scale=s;bpy.ops.object.transform_apply(location=False,rotation=False,scale=True);bev(o,bv);o.data.materials.append(m);return o
# camera at origin looking +Y ; window plane y=3 ; half-width 3 at 90deg fov
# window outline (x,z): big hexagonal canopy
P=[(-2.05,-.78),(-2.95,.35),(-2.1,1.55),(2.1,1.55),(2.95,.35),(2.05,-.78)]
Y=3.0
for i in range(6):
    a=P[i];b=P[(i+1)%6];beam((a[0],Y,a[1]),(b[0],Y,b[1]),.17,.34,hull,.04);beam((a[0]*.965,Y-.2,a[1]*.955),(b[0]*.965,Y-.2,b[1]*.955),.05,.06,rub)
    bpy.ops.mesh.primitive_cylinder_add(radius=.17,depth=.42,location=(a[0],Y,a[1]),rotation=(math.pi/2,0,0),vertices=48);o=bpy.context.object;bev(o);o.data.materials.append(hull)
    # hull ribs back to camera
    beam((a[0],Y,a[1]),(a[0]*1.5,-.8,a[1]*1.6),.16,.16,hull,.03)
    # panels filling outside
    c=(a[0]*3.4,Y+.05,a[1]*3.4);d=(b[0]*3.4,Y+.05,b[1]*3.4)
    if i==5:continue
    me=bpy.data.meshes.new('p');me.from_pydata([(a[0],Y+.05,a[1]),(b[0],Y+.05,b[1]),(b[0]*1.6,-1,b[1]*1.7),(a[0]*1.6,-1,a[1]*1.7)],[],[(0,1,2,3)]);o=bpy.data.objects.new('p',me);S.collection.objects.link(o);me.materials.append(dark)
    L=(Vector(b)-Vector(a)).length;n=int(L/.42)
    for k in range(1,n):
        q=Vector(a).lerp(Vector(b),k/n);bpy.ops.mesh.primitive_cylinder_add(radius=.022,depth=.03,location=(q.x,Y-.18,q.y),rotation=(math.pi/2,0,0),vertices=12);bpy.context.object.data.materials.append(dark)
# dashboard
cube((0,2.55,-1.17),(4.6,.9,.42),dark,(math.radians(18),0,0),.06)
cube((0,2.18,-1.02),(4.5,.05,.03),hull)
import random;random.seed(4)
for sx in(-1,1):
    for i in range(3):
        x=sx*(.62+i*.55);o=cube((x,2.42,-.985),(.44,.30,.02),rub,(math.radians(22),0,0),.01)
        for r in range(5):
            w=random.uniform(.08,.34);cube((x-.17+w/2,2.33+r*.045,-.99+r*.0185),(w,.012,.008),random.choice([cy,cy,cy,wh]),(math.radians(22),0,0),.001)
    for i in range(9):cube((sx*(.40+i*.2),2.20,-.985),(.035,.02,.02),random.choice([am,cy,wh,am]),bv=.003)
cube((0,2.40,-.98),(.62,.36,.02),rub,(math.radians(22),0,0),.01)
bpy.ops.mesh.primitive_torus_add(major_radius=.13,minor_radius=.005,location=(0,2.38,-.965),rotation=(math.radians(22),0,0));bpy.context.object.data.materials.append(cy)
# pilot (left of centre, seen from behind)
px=-.98;py=1.75
def sph(l,s,m):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1,location=l,segments=64,ring_count=32);o=bpy.context.object;o.scale=s
    for p in o.data.polygons:p.use_smooth=True
    o.data.materials.append(m);return o
sph((px,py,-.40),(.185,.2,.205),helm);bpy.ops.mesh.primitive_torus_add(major_radius=.15,minor_radius=.028,location=(px,py,-.585));bpy.context.object.data.materials.append(org)
bpy.ops.mesh.primitive_torus_add(major_radius=.187,minor_radius=.012,location=(px,py,-.40),rotation=(0,math.pi/2,0));bpy.context.object.data.materials.append(org)
sph((px,py+.02,-.86),(.33,.19,.27),suit)
for s in(-1,1):sph((px+s*.29,py+.05,-.86),(.115,.125,.16),suit)
o=cube((px,py-.2,-.98),(.50,.12,.56),seat,(math.radians(-6),0,0),.09);o=cube((px,py-.22,-.66),(.24,.09,.10),seat,(0,0,0),.04)
for s in(-1,1):cube((px+s*.18,py-.27,-.95),(.025,.02,.5),org,(math.radians(-6),0,0),.005)
cam=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',cam);S.collection.objects.link(co);co.rotation_euler=(math.pi/2,0,0);cam.angle=2*math.atan(1.1);S.camera=co
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[1].default_value=0
def light(kind,loc,e,col,size=1,rot=None,name=''):
    l=bpy.data.lights.new(name,kind);l.energy=e;l.color=col;o=bpy.data.objects.new(name,l);o.location=loc;S.collection.objects.link(o)
    if kind=='AREA':l.size=size
    if kind=='SUN':l.angle=math.radians(1.5)
    if rot:o.rotation_euler=rot
    return o
inside=[light('AREA',(-1.2,.9,1.7),9,(1,.72,.45),.5,(0,0,0),'i1'),light('AREA',(1.6,1.2,1.5),5,(.55,.75,1),.4,(0,0,0),'i2'),light('AREA',(0,2.2,-.7),1.2,(.4,.8,1),1.4,(math.pi,0,0),'i3')]
soft=[light('AREA',(0,5.5,.5),260,(1,1,1),6,(-math.pi/2,0,0),'s')]
hard=[light('SUN',(0,9,0),5,(1,1,1),1,(-math.pi/2,0,0),'h')]
S.render.engine='CYCLES';S.cycles.samples=int(sys.argv[2]);S.cycles.use_denoising=True;S.cycles.max_bounces=4
S.render.film_transparent=True;S.render.resolution_x=int(sys.argv[1]);S.render.resolution_y=int(sys.argv[1])*9//16
S.render.image_settings.file_format='OPEN_EXR';S.render.image_settings.color_mode='RGBA';S.render.image_settings.color_depth='16'
S.view_settings.view_transform='Raw' if False else S.view_settings.view_transform
EM=[cy,am,wh]
for nm,on in(('in',inside),('soft',soft),('hard',hard)):
    for l in inside+soft+hard:l.hide_render=l not in on
    for m,e in zip(EM,(5,6,4)):m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=e if nm=='in' else 0
    S.render.filepath=ROOT+f'/out/cp_{nm}.exr';bpy.ops.render.render(write_still=True)
