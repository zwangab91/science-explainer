import bpy,math,sys
from mathutils import Vector
out,mode,samp,W,H=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5])
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene
S.render.engine='CYCLES';c=S.cycles;c.device='CPU';c.samples=samp;c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.max_bounces=14;c.transmission_bounces=14;c.glossy_bounces=8;c.caustics_refractive=True;c.caustics_reflective=False;c.sample_clamp_indirect=6;c.use_adaptive_sampling=True;c.adaptive_threshold=.03;c.blur_glossy=.6
S.render.resolution_x=W;S.render.resolution_y=H;S.render.threads_mode='FIXED';S.render.threads=4;S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.render.image_settings.file_format='JPEG';S.render.image_settings.quality=96
def mat(n): m=bpy.data.materials.new(n);m.use_nodes=True;return m,m.node_tree.nodes,m.node_tree.links
def lathe(name,prof,mt,seg=160,smooth=True):
    v=[];f=[]
    for r,z in prof:
        for k in range(seg): a=2*math.pi*k/seg;v.append((r*math.cos(a),r*math.sin(a),z))
    n=len(prof)
    for i in range(n-1):
        for k in range(seg): f.append((i*seg+k,i*seg+(k+1)%seg,(i+1)*seg+(k+1)%seg,(i+1)*seg+k))
    f.append(tuple(range(seg))[::-1]);f.append(tuple((n-1)*seg+k for k in range(seg)))
    me=bpy.data.meshes.new(name);me.from_pydata(v,[],f);me.validate();me.update();o=bpy.data.objects.new(name,me);S.collection.objects.link(o);me.materials.append(mt)
    for p in me.polygons:p.use_smooth=len(p.vertices)==4 and smooth
    return o
def arc(cx,cz,r,a0,a1,n=10): return [(cx+r*math.cos(math.radians(a0+(a1-a0)*i/n)),cz+r*math.sin(math.radians(a0+(a1-a0)*i/n))) for i in range(n+1)]
gm,N,K=mat('glass');b=N['Principled BSDF'];b.inputs['Transmission Weight'].default_value=1;b.inputs['Roughness'].default_value=0;b.inputs['IOR'].default_value=1.5;b.inputs['Base Color'].default_value=(.97,.99,.985,1)
wm,N,K=mat('water');b=N['Principled BSDF'];b.inputs['Transmission Weight'].default_value=1;b.inputs['Roughness'].default_value=0;b.inputs['IOR'].default_value=1.333;b.inputs['Base Color'].default_value=(.97,.99,1,1)
# tumbler, cm: outer wall with slight flare, thick base
def ro(z): return 3.35+.055*z
Hh=12.;t=.22
outer=[(0.01,0)]+[(3.0,0)]+arc(3.0,.35,.35,-90,0,8)+[(ro(z),z) for z in [.8+i*(Hh-.8)/24 for i in range(25)]]
rim=[(ro(Hh)-t/2+t/2*math.cos(a),Hh+t/2*math.sin(a)) for a in [math.pi*i/8 for i in range(1,8)]]
inner=[(ro(z)-t,z) for z in [Hh-i*(Hh-1.7)/24 for i in range(25)]]+arc(ro(1.7)-t-.6,1.7,.6,0,-90,8)+[(.01,1.1)]
g=lathe('glass',outer+rim+inner,gm)
# water overlaps slightly into the glass (standard nested-dielectric trick)
L=float(sys.argv[6]);e=.012
wat=[(.01,1.1-e)]+arc(ro(1.7)-t-.6,1.7,.6+e,-90,0,8)+[(ro(z)-t+e,z) for z in [1.7+i*(L-1.7)/20 for i in range(21)]]+[(ro(L)-t-.02,L+.06),(ro(L)-t-.12,L+.012),(ro(L)-t-.35,L-.01),(.01,L-.012)]
lathe('water',wat,wm)
# table: dark walnut planks
tm,N,K=mat('wood');b=N['Principled BSDF'];co=N.new('ShaderNodeTexCoord');mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(.018,.32,.3);ns=N.new('ShaderNodeTexNoise');ns.inputs['Scale'].default_value=3;ns.inputs['Detail'].default_value=9;ns.inputs['Distortion'].default_value=1.2
cr=N.new('ShaderNodeValToRGB');cr.color_ramp.elements[0].position=.32;cr.color_ramp.elements[0].color=(.022,.010,.005,1);cr.color_ramp.elements[1].position=.72;cr.color_ramp.elements[1].color=(.16,.078,.036,1)
K.new(co.outputs['Object'],mp.inputs[0]);K.new(mp.outputs[0],ns.inputs['Vector']);K.new(ns.outputs[0],cr.inputs[0]);K.new(cr.outputs[0],b.inputs['Base Color'])
rr=N.new('ShaderNodeMapRange');rr.inputs[3].default_value=.24;rr.inputs[4].default_value=.42;K.new(ns.outputs[0],rr.inputs[0]);K.new(rr.outputs[0],b.inputs['Roughness']);bp=N.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.12;bp.inputs['Distance'].default_value=.05;K.new(ns.outputs[0],bp.inputs['Height']);K.new(bp.outputs[0],b.inputs['Normal'])
bpy.ops.mesh.primitive_plane_add(size=400);bpy.context.object.data.materials.append(tm)
# window behind, out of focus: dusk panes
def area(loc,rot,sx,sy,col,p,vis=True):
    l=bpy.data.lights.new('a','AREA');l.shape='RECTANGLE';l.size=sx;l.size_y=sy;l.color=col;l.energy=p;o=bpy.data.objects.new('a',l);S.collection.objects.link(o);o.location=loc;o.rotation_euler=rot;o.visible_camera=vis;return o
def emit(loc,sx,sz,col,s):
    m,N,K=mat('e');N.clear();em=N.new('ShaderNodeEmission');em.inputs[0].default_value=(*col,1);em.inputs[1].default_value=s;ou=N.new('ShaderNodeOutputMaterial');K.new(em.outputs[0],ou.inputs[0])
    bpy.ops.mesh.primitive_plane_add(size=1,location=loc,rotation=(math.pi/2,0,0));o=bpy.context.object;o.scale=(sx,sz,1);o.data.materials.append(m);return o
m,N,K=mat('sky');N.clear();tc=N.new('ShaderNodeTexCoord');sp=N.new('ShaderNodeSeparateXYZ');cr=N.new('ShaderNodeValToRGB');el=cr.color_ramp.elements
el[0].position=0;el[0].color=(.95,.36,.12,1);el[1].position=1;el[1].color=(.010,.022,.085,1)
for p_,c_ in((.12,(.75,.33,.20,1)),(.30,(.24,.20,.32,1)),(.55,(.05,.09,.27,1))): e_=el.new(p_);e_.color=c_
em=N.new('ShaderNodeEmission');em.inputs[1].default_value=1.5;ou=N.new('ShaderNodeOutputMaterial');K.new(tc.outputs['Generated'],sp.inputs[0]);K.new(sp.outputs['Y'],cr.inputs[0]);K.new(cr.outputs[0],em.inputs[0]);K.new(em.outputs[0],ou.inputs[0])
bpy.ops.mesh.primitive_plane_add(size=1,location=(10,130,28),rotation=(math.pi/2,0,0));o=bpy.context.object;o.scale=(240,50,1);o.data.materials.append(m)
fm,N,K=mat('frame');N['Principled BSDF'].inputs['Base Color'].default_value=(.02,.018,.016,1)
def box(x,z,sx,sz):
    bpy.ops.mesh.primitive_cube_add(size=1,location=(x,108,z));o=bpy.context.object;o.scale=(sx,3,sz);o.data.materials.append(fm)
for x in(-62,-18,26,70): box(x,50,3.2,100)
box(4,1.5,240,6);box(4,46,240,2.6)
import random;random.seed(5)
for k in range(26): emit((random.uniform(-90,110),124,random.uniform(5,13)),.9,.9,random.choice([(1,.62,.25),(1,.8,.5),(.8,.9,1)]),random.uniform(6,26))
area((26,30,34),(math.radians(-52),0,math.radians(140)),9,9,(1,.80,.56),16000)
area((-30,-12,22),(math.radians(62),0,math.radians(-68)),16,16,(.55,.72,1),5000)
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.010,.013,.022,1)
cam=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',cam);S.collection.objects.link(co);S.camera=co;cam.sensor_width=36
P=((-3,-50,13.2),(0,0,6.6),64*float(mode),.9)
co.location=P[0];cam.lens=P[2];d=Vector(P[1])-Vector(P[0]);co.rotation_euler=d.to_track_quat('-Z','Y').to_euler();cam.dof.use_dof=True;cam.dof.focus_distance=d.length-3;cam.dof.aperture_fstop=P[3]*0.08 if 0 else 2.0/100*P[3]*3
cam.dof.aperture_fstop=.07
S.render.filepath=out;bpy.ops.render.render(write_still=True)
