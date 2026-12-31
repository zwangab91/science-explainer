import bpy,math,random,sys,os,numpy as np
from mathutils import Vector
GOLD=(1.0,0.50,0.09);BLUE=(0.03,0.16,0.95)
def reset(w=1920,h=1080,spp=24,bounces=4):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s=bpy.context.scene;s.render.engine='CYCLES';c=s.cycles
    c.device='CPU';c.samples=spp;c.use_adaptive_sampling=True;c.adaptive_threshold=0.05
    c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE'
    try:c.denoising_prefilter='FAST';c.denoising_quality='BALANCED'
    except Exception as e:print(e)
    c.max_bounces=bounces;c.diffuse_bounces=1;c.glossy_bounces=3;c.transmission_bounces=bounces;c.caustics_reflective=False;c.caustics_refractive=False
    c.sample_clamp_indirect=4
    s.render.use_persistent_data=True
    s.render.resolution_x=w;s.render.resolution_y=h;s.render.fps=24
    s.view_settings.view_transform='AgX'
    try:s.view_settings.look='AgX - Medium High Contrast'
    except Exception as e:print(e)
    s.render.image_settings.file_format='JPEG';s.render.image_settings.quality=96
    w_=bpy.data.worlds.new('w');s.world=w_;w_.use_nodes=True
    w_.node_tree.nodes['Background'].inputs[0].default_value=(0.004,0.006,0.014,1)
    return s
def mat(name,col,metal=0,rough=.4,emit=None,es=0,**k):
    m=bpy.data.materials.new(name);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value=(*col,1);b.inputs['Metallic'].default_value=metal;b.inputs['Roughness'].default_value=rough
    if emit:b.inputs['Emission Color'].default_value=(*emit,1);b.inputs['Emission Strength'].default_value=es
    for a,v in k.items():b.inputs[a.replace('_',' ')].default_value=v
    return m
def area(loc,tgt,size,power,col=(1,1,1),size_y=None):
    l=bpy.data.lights.new('a','AREA');l.energy=power;l.color=col;l.size=size
    if size_y:l.shape='RECTANGLE';l.size_y=size_y
    o=bpy.data.objects.new('a',l);bpy.context.collection.objects.link(o);o.location=loc
    o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler();return o
def cam(loc,tgt,lens=50,fstop=None,focus=None):
    c=bpy.data.cameras.new('c');c.lens=lens;o=bpy.data.objects.new('c',c);bpy.context.collection.objects.link(o)
    bpy.context.scene.camera=o;aim(o,loc,tgt)
    if fstop:c.dof.use_dof=True;c.dof.aperture_fstop=fstop;c.dof.focus_distance=focus or (Vector(tgt)-Vector(loc)).length
    return o
def aim(o,loc,tgt):
    o.location=loc;o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
def mesh(name,v,f,m=None,smooth=True):
    me=bpy.data.meshes.new(name);me.from_pydata(v,[],f);me.update()
    if smooth:me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    o=bpy.data.objects.new(name,me);bpy.context.collection.objects.link(o)
    if m:me.materials.append(m)
    return o
def lathe(name,prof,n=48,m=None):
    """prof: list of (r,z)"""
    v=[];f=[]
    for r,z in prof:
        for i in range(n):a=2*math.pi*i/n;v.append((r*math.cos(a),r*math.sin(a),z))
    for j in range(len(prof)-1):
        for i in range(n):
            f.append((j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i))
    return mesh(name,v,f,m)
def nail(m,L=6.0,r=.17):
    # head at top z=0, tip at -L
    p=[(0,0),(.42,0),(.47,-.02),(.49,-.06),(.47,-.10),(.40,-.13),(r+.05,-.2),(r,-.28)]
    for g in range(4):
        z=-.45-.12*g;p+=[(r,z),(r-.018,z-.02),(r-.018,z-.05),(r,z-.07)]
    p+=[(r,-1.2),(r,-L+.7),(r*.93,-L+.62),(.02,-L+.02),(0,-L)]
    return lathe('nail',p,64,m)
def setin(m,n,v):m.node_tree.nodes['Principled BSDF'].inputs[n].default_value=v
def smooth(x):x=min(1,max(0,x));return x*x*(3-2*x)
def render(path):
    bpy.context.scene.render.filepath=path;bpy.ops.render.render(write_still=True)
