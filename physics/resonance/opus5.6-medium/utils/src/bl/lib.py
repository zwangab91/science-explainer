import bpy,math,sys,os,time,numpy as np
from mathutils import Vector as V
A=dict(x.split('=') for x in sys.argv[1:] if '=' in x);SMP=int(A.get('s',48));RX=int(A.get('w',1280));RY=RX*9//16
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene;sc.render.engine='CYCLES';c=sc.cycles;c.device='CPU';c.samples=SMP;c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.denoising_prefilter=A.get('pf','ACCURATE');c.denoising_quality=A.get('dq','HIGH');c.use_adaptive_sampling='na' not in A;c.adaptive_threshold=.04
c.max_bounces=12;c.diffuse_bounces=3;c.glossy_bounces=5;c.transmission_bounces=12;c.transparent_max_bounces=16;c.sample_clamp_indirect=5;c.caustics_refractive=False;c.caustics_reflective=False;c.blur_glossy=.5
sc.render.resolution_x=RX;sc.render.resolution_y=RY;sc.render.threads_mode='FIXED';sc.render.threads=int(A.get('t',4));sc.render.use_persistent_data=True
sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';sc.render.image_settings.file_format='JPEG';sc.render.image_settings.quality=95
sc.world=bpy.data.worlds.new('w');sc.world.use_nodes=True;WN=sc.world.node_tree;BG=WN.nodes['Background'];BG.inputs[0].default_value=(0,0,0,1)
def bg(col,s=1):BG.inputs[0].default_value=(*col,1);BG.inputs[1].default_value=s
def mat(n,col=(.8,.8,.8),r=.5,m=0,tr=0,ior=1.45,em=None,es=0,coat=0,bump=None,noise=None,tex=None,nrm=None,alpha=None):
    M=bpy.data.materials.new(n);M.use_nodes=True;N=M.node_tree;b=N.nodes['Principled BSDF'];I=b.inputs;L=N.links.new
    I['Base Color'].default_value=(*col,1);I['Roughness'].default_value=r;I['Metallic'].default_value=m;I['Transmission Weight'].default_value=tr;I['IOR'].default_value=ior;I['Coat Weight'].default_value=coat
    if em:I['Emission Color'].default_value=(*em,1);I['Emission Strength'].default_value=es
    def nz(s,sx,det=6):
        t=N.nodes.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=s;t.inputs['Detail'].default_value=det;tc=N.nodes.new('ShaderNodeTexCoord');mp=N.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=sx;L(tc.outputs['Object'],mp.inputs[0]);L(mp.outputs[0],t.inputs['Vector']);return t
    if bump:
        s,st,dist,sx=bump;t=nz(s,sx);B=N.nodes.new('ShaderNodeBump');B.inputs['Strength'].default_value=st;B.inputs['Distance'].default_value=dist;L(t.outputs[0],B.inputs['Height']);L(B.outputs[0],I['Normal'])
    if noise:
        s,c1,c2,sx=noise;t=nz(s,sx);r_=N.nodes.new('ShaderNodeValToRGB');e=r_.color_ramp.elements;e[0].position=.32;e[1].position=.68;e[0].color=(*c1,1);e[1].color=(*c2,1);L(t.outputs[0],r_.inputs[0]);L(r_.outputs[0],I['Base Color'])
    if tex:
        t=N.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(tex);L(t.outputs[0],I['Base Color'])
        if alpha:L(t.outputs[1],I['Alpha'])
    return M
def put(o,M,smooth=True):
    if M:o.data.materials.append(M)
    if smooth and o.type=='MESH':
        for p in o.data.polygons:p.use_smooth=True
    return o
def cube(loc,size,M,rot=(0,0,0),bv=0):
    bpy.ops.mesh.primitive_cube_add(size=1,location=loc,rotation=rot);o=bpy.context.object;o.scale=size;bpy.ops.object.transform_apply(location=False,rotation=False);put(o,M,False)
    if bv:b=o.modifiers.new('b','BEVEL');b.width=bv;b.segments=3
    return o
def rod(p,q,r,M,v=20):
    p,q=V(p),V(q);d=q-p;bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=d.length,location=(p+q)/2,vertices=v);o=put(bpy.context.object,M);o.rotation_mode='QUATERNION';o.rotation_quaternion=d.to_track_quat('Z','Y');e=o.modifiers.new('e','EDGE_SPLIT');e.split_angle=.7;return o
def sph(loc,r,M,seg=48,s=(1,1,1)):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r,location=loc,segments=seg,ring_count=seg//2);o=put(bpy.context.object,M);o.scale=s;return o
def mesh(n,v,f,M,smooth=True):
    m=bpy.data.meshes.new(n);m.from_pydata([tuple(map(float,q)) for q in v],[],[tuple(map(int,q)) for q in f]);m.update();o=bpy.data.objects.new(n,m);sc.collection.objects.link(o);return put(o,M,smooth)
def area(loc,to,sx,sy,col,p,vis=False):
    l=bpy.data.lights.new('a','AREA');l.shape='RECTANGLE';l.size=sx;l.size_y=sy;l.color=col;l.energy=p;o=bpy.data.objects.new('a',l);sc.collection.objects.link(o);o.location=loc;o.rotation_euler=(V(to)-V(loc)).to_track_quat('-Z','Y').to_euler();o.visible_camera=vis;return o
def sun(d,col,p,ang=.03):
    l=bpy.data.lights.new('s','SUN');l.color=col;l.energy=p;l.angle=ang;o=bpy.data.objects.new('s',l);sc.collection.objects.link(o);o.rotation_euler=V(d).to_track_quat('-Z','Y').to_euler();return o
def emit(loc,sx,sz,col,s,rot=(math.pi/2,0,0)):
    m=mat('e',(0,0,0),1,em=col,es=s);bpy.ops.mesh.primitive_plane_add(size=1,location=loc,rotation=rot);o=bpy.context.object;o.scale=(sx,sz,1);o.data.materials.append(m);return o
_c=bpy.data.cameras.new('c');cam=bpy.data.objects.new('c',_c);sc.collection.objects.link(cam);sc.camera=cam;_c.sensor_width=36;_c.clip_end=5000;_c.clip_start=.01
def look(p,to,lens,focus=None,f=None):
    cam.location=p;d=V(to)-V(p);cam.rotation_euler=d.to_track_quat('-Z','Y').to_euler();_c.lens=lens
    _c.dof.use_dof=bool(f)
    if f:_c.dof.focus_distance=focus or d.length;_c.dof.aperture_fstop=f
def render(p):
    if os.path.exists(p) and 'force' not in A:return
    t=time.time();sc.render.filepath=p;bpy.ops.render.render(write_still=True);print('R',p,round(time.time()-t,1),flush=True)
ROOT=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))+'/'   # the unpacked folder
