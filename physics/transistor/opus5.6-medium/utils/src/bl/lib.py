import bpy,math,random,numpy as np,os,sys
from mathutils import Vector
def reset(w=1920,h=1080,spp=16):
    bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene;s.render.engine='CYCLES';c=s.cycles;c.device='CPU';c.samples=spp;c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE'
    c.use_adaptive_sampling=False;c.max_bounces=6;c.diffuse_bounces=2;c.glossy_bounces=3;c.transmission_bounces=5;c.caustics_reflective=False;c.caustics_refractive=False;c.sample_clamp_indirect=4
    s.render.resolution_x=w;s.render.resolution_y=h;s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast';s.render.image_settings.file_format='JPEG';s.render.image_settings.quality=95;s.render.use_persistent_data=True;s.render.fps=24;s.render.threads_mode='FIXED';s.render.threads=int(os.environ.get('TH','4'))
    s.world=bpy.data.worlds.new('w');s.world.use_nodes=True
    return s
def mat(n,c=(.8,.8,.8),r=.4,m=0,t=0,ior=1.45,em=None,es=0,coat=0):
    M=bpy.data.materials.new(n);M.use_nodes=True;b=M.node_tree.nodes['Principled BSDF'];I=b.inputs
    I['Base Color'].default_value=(*c,1);I['Roughness'].default_value=r;I['Metallic'].default_value=m;I['Transmission Weight'].default_value=t;I['IOR'].default_value=ior;I['Coat Weight'].default_value=coat
    if em:I['Emission Color'].default_value=(*em,1);I['Emission Strength'].default_value=es
    return M
def cam(loc,tgt,lens=50,f=2.8,focus=None):
    c=bpy.data.cameras.new('c');o=bpy.data.objects.new('c',c);bpy.context.scene.collection.objects.link(o);bpy.context.scene.camera=o;c.lens=lens;c.dof.use_dof=f>0
    if f>0:c.dof.aperture_fstop=f
    c.clip_start=.001;return o
def aim(o,loc,tgt,foc=None,roll=0):
    o.location=loc;d=(Vector(tgt)-Vector(loc));o.rotation_mode='QUATERNION';o.rotation_quaternion=d.to_track_quat('-Z','Y');o.data.dof.focus_distance=foc or d.length
def area(loc,tgt,size,e,col=(1,1,1)):
    l=bpy.data.lights.new('a','AREA');l.energy=e;l.size=size;l.color=col;o=bpy.data.objects.new('a',l);bpy.context.scene.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler();return o
def sky(el=12,strength=.25,rot=0):
    s=bpy.context.scene.world.node_tree;n=s.nodes.new('ShaderNodeTexSky');bg=s.nodes['Background'];n.sun_elevation=math.radians(el);n.sun_rotation=math.radians(rot);n.sun_disc=False
    s.links.new(n.outputs[0],bg.inputs[0]);bg.inputs[1].default_value=strength;return n
def sun(el,rot,e,col=(1,.75,.5),ang=1.5):
    l=bpy.data.lights.new('s','SUN');l.energy=e;l.color=col;l.angle=math.radians(ang);o=bpy.data.objects.new('s',l);bpy.context.scene.collection.objects.link(o);a=math.radians(rot);d=Vector((-math.cos(math.radians(el))*math.sin(a),-math.cos(math.radians(el))*math.cos(a),-math.sin(math.radians(el))));o.rotation_euler=d.to_track_quat('-Z','Y').to_euler();return o
def grains(n=14,seed=1,sub=3,rough=.18):
    "irregular rounded quartz-like grains, unit radius"
    from mathutils import noise
    R=random.Random(seed);out=[]
    for k in range(n):
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=sub,radius=1);o=bpy.context.object;sc=Vector((R.uniform(.75,1.2),R.uniform(.7,1.05),R.uniform(.6,.95)));of=Vector((R.uniform(0,99),)*3)
        cuts=[(Vector((R.gauss(0,1),R.gauss(0,1),R.gauss(0,1))).normalized(),R.uniform(.62,.9)) for _ in range(9)]
        for v in o.data.vertices:
            p=v.co.normalized();r=1.
            for c,d in cuts:
                q=p.dot(c)
                if q*r>d:r=r*.25+.75*d/q
            r*=1+.10*noise.noise(p*1.7+of)+.03*noise.noise(p*5+of);v.co=Vector((p.x*sc.x,p.y*sc.y,p.z*sc.z))*r
        for f in o.data.polygons:f.use_smooth=True
        out.append(o);o.hide_render=True;o.location=(0,0,-500)
    return out
def sandmats():
    P=[((.86,.70,.48),.5,.35),((.93,.84,.70),.35,.6),((.72,.50,.28),.5,.2),((.97,.93,.86),.2,.85),((.55,.34,.2),.5,.1),((.80,.62,.42),.5,.3),((.25,.2,.18),.4,0)];return [mat(f'sand{i}',c,r,0,t) for i,(c,r,t) in enumerate(P)]
def instance(coll,meshes,mats,pts,wm=(30,22,14,14,7,12,2),seed=3,emit=None):
    R=random.Random(seed);cache={}
    for x,y,z,r in pts:
        g=R.randrange(len(meshes));m=R.choices(range(len(mats)),wm)[0];k=(g,m)
        if k not in cache:me=meshes[g].data.copy();me.materials.clear();me.materials.append(mats[m]);cache[k]=me
        o=bpy.data.objects.new('g',cache[k]);o.location=(x,y,z);o.scale=(r,r,r);o.rotation_euler=(R.uniform(0,6.28),R.uniform(0,6.28),R.uniform(0,6.28));coll.objects.link(o)
