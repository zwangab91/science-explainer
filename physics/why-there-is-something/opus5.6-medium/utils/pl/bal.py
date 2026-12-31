# brass balance with one gold and one blue ball; renders tilt frames. metres*10
import bpy,math,sys
from mathutils import Vector
W,H,spp,TH,i0,i1,NT=map(int,sys.argv[1:8])
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene
S.render.engine='CYCLES';c=S.cycles;c.device='CPU';c.samples=spp;c.use_denoising=True;c.max_bounces=8;c.caustics_refractive=False;c.caustics_reflective=False;c.sample_clamp_indirect=4;c.use_adaptive_sampling=True;c.adaptive_threshold=.03
S.render.resolution_x=W;S.render.resolution_y=H;S.render.threads_mode='FIXED';S.render.threads=TH;S.render.image_settings.file_format='OPEN_EXR';S.render.image_settings.color_depth='16'
def mat(n,col,rough,metal=0,tr=0):
    m=bpy.data.materials.new(n);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*col,1);b.inputs['Roughness'].default_value=rough;b.inputs['Metallic'].default_value=metal;b.inputs['Transmission Weight'].default_value=tr;return m
BR=mat('brass',(.80,.52,.20),.22,1);GO=mat('gold',(1.,.52,.12),.18,0,.35);BL=mat('blue',(.10,.32,1.),.18,0,.35);DK=mat('base',(.03,.018,.012),.3);FL=mat('fl',(.03,.035,.05),.25)
def cyl(p,q,r,m,v=48,r2=None):
    p,q=Vector(p),Vector(q);bpy.ops.mesh.primitive_cone_add(vertices=v,radius1=r,radius2=r if r2 is None else r2,depth=(q-p).length,location=(p+q)/2);o=bpy.context.object;o.rotation_euler=(q-p).to_track_quat('Z','Y').to_euler();o.data.materials.append(m)
    for f in o.data.polygons:f.use_smooth=len(f.vertices)==4
    bv=o.modifiers.new('b','BEVEL');bv.width=min(.02,r*.3);bv.segments=3;bv.limit_method='ANGLE';return o
def ball(p,r,m):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=64,ring_count=32,radius=r,location=p);o=bpy.context.object;o.data.materials.append(m)
    for f in o.data.polygons:f.use_smooth=True
    return o
PV=Vector((0,0,3.3));L=1.75;DROP=1.75
cyl((0,0,0),(0,0,.18),.95,DK,96);cyl((0,0,.18),(0,0,.30),.55,BR,96,.42);cyl((0,0,.3),(0,0,3.42),.075,BR);ball((0,0,3.52),.13,BR)
bpy.ops.mesh.primitive_plane_add(size=300);bpy.context.object.data.materials.append(FL)
def dyn(a):
    ob=[];d=Vector((math.cos(a),0,math.sin(a)));y=Vector((0,-.13,0))
    ob.append(cyl(PV+y-d*L,PV+y,.035,BR,32,.075));ob.append(cyl(PV+y,PV+y+d*L,.075,BR,32,.035));ob.append(cyl(PV+y*1.7,PV-y*.2,.11,BR))
    n=Vector((-math.sin(a),0,math.cos(a)));ob.append(cyl(PV+y*1.9,PV+y*1.9-n*.9,.022,BR,24,.006))
    for sg,m in((-1,GO),(1,BL)):
        e=PV+y+d*L*sg;ob.append(ball(e,.06,BR));pn=e-Vector((0,0,DROP))
        for k in range(3):
            t=2*math.pi*k/3+.5;ob.append(cyl(e,pn+Vector((.62*math.cos(t),.62*math.sin(t),.10)),.009,BR,12))
        # dish
        pr=[(.02,0),(.3,.012),(.5,.045),(.64,.11),(.655,.105),(.51,.03),(.3,-.006),(.02,-.02)];v=[];f=[];Nn=96
        for r,z in pr:
            for k in range(Nn): t=2*math.pi*k/Nn;v.append((r*math.cos(t),r*math.sin(t),z))
        for i in range(len(pr)-1):
            for k in range(Nn): f.append((i*Nn+k,i*Nn+(k+1)%Nn,(i+1)*Nn+(k+1)%Nn,(i+1)*Nn+k))
        me=bpy.data.meshes.new('d');me.from_pydata(v,[],f);me.update();o=bpy.data.objects.new('d',me);S.collection.objects.link(o);o.location=pn;me.materials.append(BR);ob.append(o)
        for p in me.polygons:p.use_smooth=True
        ob.append(ball(pn+Vector((0,0,.335)),.33,m))
    return ob
def area(loc,tgt,sx,sy,col,p):
    l=bpy.data.lights.new('a','AREA');l.shape='RECTANGLE';l.size=sx;l.size_y=sy;l.color=col;l.energy=p;o=bpy.data.objects.new('a',l);S.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler();o.visible_camera=False;return o
area((-6,-4,6),(0,0,2),3,4,(1,.86,.70),900);area((6,-1,4),(0,0,2),2,4,(.6,.75,1),600);area((0,6,7),(0,0,2),6,2,(.7,.82,1),700);area((0,-7,2.5),(0,0,2),5,1,(1,.95,.9),90)
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.010,.014,.028,1)
cam=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',cam);S.collection.objects.link(co);S.camera=co;cam.sensor_width=36
P=(0,-13,3.0);G=(0,0,1.95);cam.lens=75;co.location=P;d=Vector(G)-Vector(P);co.rotation_euler=d.to_track_quat('-Z','Y').to_euler();cam.dof.use_dof=True;cam.dof.focus_distance=d.length;cam.dof.aperture_fstop=.6
for i in range(i0,i1):
    a=math.radians(3.2*i/(NT-1)) # gold (left) side goes down
    ob=dyn(a);S.render.filepath=f'o/bal_{i:02d}.exr';bpy.ops.render.render(write_still=True)
    for o in ob: bpy.data.objects.remove(o,do_unlink=True)
