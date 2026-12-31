# four gold grains on the glass floor of the empty box. units: millimetres
import bpy,math,sys,random
from mathutils import Vector,noise
out,W,H,spp,TH,mode=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]),sys.argv[6]
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene
S.render.engine='CYCLES';c=S.cycles;c.device='CPU';c.samples=spp;c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.max_bounces=12;c.transmission_bounces=12;c.caustics_refractive=False;c.caustics_reflective=False;c.sample_clamp_indirect=6;c.use_adaptive_sampling=True;c.adaptive_threshold=.02
S.render.resolution_x=W;S.render.resolution_y=H;S.render.threads_mode='FIXED';S.render.threads=TH;S.render.image_settings.file_format='OPEN_EXR';S.render.image_settings.color_depth='16'
def mat(n): m=bpy.data.materials.new(n);m.use_nodes=True;return m,m.node_tree.nodes,m.node_tree.links,m.node_tree.nodes['Principled BSDF']
random.seed(4)
gm,N,K,b=mat('grain');b.inputs['Base Color'].default_value=(1.,.60,.20,1);b.inputs['Transmission Weight'].default_value=.72;b.inputs['Roughness'].default_value=.16;b.inputs['IOR'].default_value=1.54
ns=N.new('ShaderNodeTexNoise');ns.inputs['Scale'].default_value=9;ns.inputs['Detail'].default_value=6;tc=N.new('ShaderNodeTexCoord');K.new(tc.outputs['Object'],ns.inputs['Vector']);bp=N.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.35;bp.inputs['Distance'].default_value=.02;K.new(ns.outputs[0],bp.inputs['Height']);K.new(bp.outputs[0],b.inputs['Normal'])
b.inputs['Emission Color'].default_value=(1.,.55,.15,1);b.inputs['Emission Strength'].default_value=.05
for k,(x,y) in enumerate([(-.86,.05),(-.18,-.28),(.38,.34),(1.02,-.12)]):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=6,radius=.25,location=(x,y,0));o=bpy.context.object;o.data.materials.append(gm)
    ax=Vector([random.gauss(0,1) for _ in range(3)]).normalized();cuts=[(Vector([random.gauss(0,1) for _ in range(3)]).normalized(),random.uniform(.17,.225)) for _ in range(9)]
    mn=9
    for v in o.data.vertices:
        p=v.co.copy()
        for n,d in cuts:
            q=p.dot(n)
            if q>d: p-=n*(q-d)*.93
        p*=1+.10*noise.noise(p*7+Vector((k*9,0,0)))+.03*noise.noise(p*24);p+=ax*p.dot(ax)*.18
        v.co=p;mn=min(mn,p.z)
    for p in o.data.polygons:p.use_smooth=True
    o.location.z=-mn
fm,N,K,b=mat('floor');b.inputs['Base Color'].default_value=(.012,.013,.017,1);b.inputs['Roughness'].default_value=.12;b.inputs['Specular IOR Level'].default_value=.6
ns=N.new('ShaderNodeTexNoise');ns.inputs['Scale'].default_value=1.4;ns.inputs['Detail'].default_value=8;mr=N.new('ShaderNodeMapRange');mr.inputs[3].default_value=.05;mr.inputs[4].default_value=.22;K.new(ns.outputs[0],mr.inputs[0]);K.new(mr.outputs[0],b.inputs['Roughness'])
bpy.ops.mesh.primitive_plane_add(size=400);bpy.context.object.data.materials.append(fm)
def area(loc,tgt,sx,sy,col,p):
    l=bpy.data.lights.new('a','AREA');l.shape='RECTANGLE';l.size=sx;l.size_y=sy;l.color=col;l.energy=p;o=bpy.data.objects.new('a',l);S.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler();o.visible_camera=False;return o
area((-2.2,6,4.2),(0,0,.2),2.2,1.6,(1,.80,.55),900);area((5,3,3),(0,0,.2),1.5,3,(.55,.72,1),420);area((0,-4,5),(0,0,.2),4,2,(1,.93,.85),110)
for i in range(16): # soft bokeh from far glints
    l=bpy.data.meshes;bpy.ops.mesh.primitive_uv_sphere_add(radius=.12,location=(random.uniform(-16,16),random.uniform(22,34),random.uniform(.5,9)));o=bpy.context.object;m,N,K,b=mat('e');b.inputs['Emission Color'].default_value=random.choice([(1,.7,.35,1),(.4,.6,1,1)]);b.inputs['Emission Strength'].default_value=random.uniform(6,22);o.data.materials.append(m)
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.010,.013,.022,1)
cam=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',cam);S.collection.objects.link(co);S.camera=co;cam.sensor_width=36
P=(0,-7.2,2.0);G=(.05,0,.32);cam.lens=74;co.location=P;d=Vector(G)-Vector(P);co.rotation_euler=d.to_track_quat('-Z','Y').to_euler();cam.dof.use_dof=True;cam.dof.focus_distance=d.length-.1;cam.dof.aperture_fstop=.10
S.render.filepath=out;bpy.ops.render.render(write_still=True)
