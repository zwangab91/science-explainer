import bpy,math,sys
from mathutils import Vector
out,W,H,spp,TH=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]);A='/tmp/ref/sim/web/a/'
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene
S.render.engine='CYCLES';c=S.cycles;c.device='CPU';c.samples=spp;c.use_denoising=True;c.max_bounces=10;c.transmission_bounces=10;c.transparent_max_bounces=12;c.caustics_refractive=False;c.caustics_reflective=False;c.sample_clamp_indirect=4;c.use_adaptive_sampling=True;c.adaptive_threshold=.03
S.render.resolution_x=W;S.render.resolution_y=H;S.render.threads_mode='FIXED';S.render.threads=TH;S.render.image_settings.file_format='OPEN_EXR';S.render.image_settings.color_depth='16'
bpy.ops.import_scene.fbx(filepath=A+'maya.fbx');ob=list(bpy.context.selected_objects);ms=[o for o in ob if o.type=='MESH'];ar=[o for o in ob if o.type=='ARMATURE'][0]
bpy.ops.import_scene.fbx(filepath=A+'f_idle.fbx');ar2=[o for o in bpy.context.selected_objects if o.type=='ARMATURE'][0]
act=ar2.animation_data.action
print('BONES',[b.name for b in ar.pose.bones][:4],[b.name for b in ar2.pose.bones][:4])
S.frame_set(30);bpy.context.view_layer.update()
for b in ar.pose.bones: # retarget by name: copy local rotation
    s=ar2.pose.bones.get(b.name)
    if s: b.matrix_basis=s.matrix_basis.to_quaternion().to_matrix().to_4x4() if 'Bip01'!=b.name else b.matrix_basis
from mathutils import Matrix
def turn(name,ax,deg):
    b=ar.pose.bones[name];M=ar.matrix_world@b.matrix;p=M.translation.copy();R=Matrix.Translation(p)@Matrix.Rotation(math.radians(deg),4,ax)@Matrix.Translation(-p);b.matrix=ar.matrix_world.inverted()@(R@M);bpy.context.view_layer.update()
if act: ar.animation_data_clear()
turn('Bip01 L UpperArm','Y',38);turn('Bip01 R UpperArm','Y',-38);turn('Bip01 L Forearm','X',-14);turn('Bip01 R Forearm','X',-10)
turn('Bip01 Head','Z',22);turn('Bip01 Head','X',0)
for o in list(bpy.data.objects):
    if o is ar2 or o.parent is ar2: o.hide_render=True
for m in bpy.data.materials:
    n=m.name.lower();print('MAT',m.name)
    k='body' if 'body' in n else 'head' if 'head' in n else 'opacity' if 'opac' in n else None
    if not k: continue
    m.use_nodes=True;N=m.node_tree.nodes;L=m.node_tree.links;N.clear();b=N.new('ShaderNodeBsdfPrincipled');u=N.new('ShaderNodeOutputMaterial');L.new(b.outputs[0],u.inputs[0]);b.inputs['Roughness'].default_value=.6
    t=N.new('ShaderNodeTexImage');t.image=bpy.data.images.load(A+f'maya_{k}_color.'+('png' if k=='opacity' else 'jpg'));L.new(t.outputs[0],b.inputs['Base Color'])
    if k=='opacity': L.new(t.outputs[1],b.inputs['Alpha'])
    else:
        q=N.new('ShaderNodeTexImage');q.image=bpy.data.images.load(A+f'maya_{k}_normal.jpg');q.image.colorspace_settings.name='Non-Color';nm=N.new('ShaderNodeNormalMap');L.new(q.outputs[0],nm.inputs[1]);L.new(nm.outputs[0],b.inputs['Normal'])
bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get()
def bb():
    lo=Vector((9e9,)*3);hi=-lo
    for o in ms:
        e=o.evaluated_get(bpy.context.evaluated_depsgraph_get())
        for v in e.data.vertices:
            p=e.matrix_world@v.co
            for i in range(3):lo[i]=min(lo[i],p[i]);hi[i]=max(hi[i],p[i])
    return lo,hi
lo,hi=bb();print('BB',lo,hi)
rt=bpy.data.objects.new('rt',None);S.collection.objects.link(rt)
for o in ob:
    if o.parent is None:o.parent=rt
s=1.66/(hi.z-lo.z);rt.scale=(s,s,s);rt.rotation_euler=(0,0,math.radians(28));bpy.context.view_layer.update();lo,hi=bb();rt.location=(-1.45-(lo.x+hi.x)/2,.1-(lo.y+hi.y)/2,-lo.z);bpy.context.view_layer.update();print('BB',bb())
# box of space 1.6 m: thin edges + barely visible faces
a=1.6
m=bpy.data.materials.new('edge');m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];b.inputs['Emission Color'].default_value=(.45,.62,1,1);b.inputs['Emission Strength'].default_value=1.0;b.inputs['Base Color'].default_value=(.5,.6,.8,1)
def edge(p,q):
    p,q=Vector(p),Vector(q);bpy.ops.mesh.primitive_cylinder_add(radius=.0035,depth=(q-p).length,location=(p+q)/2);o=bpy.context.object;o.rotation_euler=(q-p).to_track_quat('Z','Y').to_euler();o.data.materials.append(m)
X=(-.55,-.55+a);Y=(-.8,.8);Z=(.01,.01+a)
for y in Y:
    for z in Z: edge((X[0],y,z),(X[1],y,z))
for x in X:
    for z in Z: edge((x,Y[0],z),(x,Y[1],z))
    for y in Y: edge((x,y,Z[0]),(x,y,Z[1]))
fm=bpy.data.materials.new('f');fm.use_nodes=True;b=fm.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(.03,.035,.05,1);b.inputs['Roughness'].default_value=.3
bpy.ops.mesh.primitive_plane_add(size=60);bpy.context.object.data.materials.append(fm)
def area(loc,tgt,sx,sy,col,p):
    l=bpy.data.lights.new('a','AREA');l.shape='RECTANGLE';l.size=sx;l.size_y=sy;l.color=col;l.energy=p;o=bpy.data.objects.new('a',l);S.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler();o.visible_camera=False;o.visible_glossy=False;return o
area((-3.6,-2.6,3),(-1.4,0,1),1,1.5,(1,.86,.70),150);area((.8,-.6,1.2),(-1.4,0,1),1.2,1.4,(.6,.75,1),45);area((-2.4,2.5,2.8),(-1.4,0,1.2),.8,1.4,(.65,.78,1),160)
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.008,.011,.022,1)
cam=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',cam);S.collection.objects.link(co);S.camera=co;cam.sensor_width=36
P=(0,-6.2,1.45);G=(-.05,0,.86);cam.lens=58;co.location=P;d=Vector(G)-Vector(P);co.rotation_euler=d.to_track_quat('-Z','Y').to_euler()
S.render.filepath=out;bpy.ops.render.render(write_still=True)
