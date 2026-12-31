import bpy,sys,math,time,os,json,random,bmesh
from mathutils import Vector,noise
def arg(k,d):
    for a in sys.argv:
        if a.startswith(k+'='): return a.split('=',1)[1]
    return d
RX=int(arg('rx',960)); SPP=int(arg('spp',24)); TH=int(arg('th',2))
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene
r=sc.render; r.engine='CYCLES'; cy=sc.cycles; cy.device='CPU'; cy.samples=SPP; cy.use_denoising=True; cy.denoiser='OPENIMAGEDENOISE'; cy.use_adaptive_sampling=True; cy.adaptive_threshold=.02
cy.max_bounces=8; cy.transmission_bounces=8; cy.transparent_max_bounces=8; cy.caustics_refractive=False; cy.caustics_reflective=False; cy.sample_clamp_indirect=4; cy.blur_glossy=1
r.resolution_x=RX; r.resolution_y=RX*9//16; r.use_persistent_data=True; r.threads_mode='FIXED'; r.threads=TH
sc.view_settings.view_transform='Raw'; r.image_settings.file_format='OPEN_EXR'; r.image_settings.color_depth='16'
def nodes(m): return m.node_tree.nodes,m.node_tree.links
def mat(n,col,rough=.5,metal=0,trans=0,ior=1.45,em=None,es=0,sss=0,coat=0):
    m=bpy.data.materials.new(n); m.use_nodes=True; b=next(x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED')
    b.inputs['Base Color'].default_value=(*col,1); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal; b.inputs['IOR'].default_value=ior
    b.inputs['Transmission Weight'].default_value=trans; b.inputs['Subsurface Weight'].default_value=sss; b.inputs['Coat Weight'].default_value=coat
    if em: b.inputs['Emission Color'].default_value=(*em,1); b.inputs['Emission Strength'].default_value=es
    return m,b
def ramp(m,b,scale=(1,1,1),ns=4,det=8,c0=(0,0,0),c1=(1,1,1),p0=.35,p1=.65,dist=0,rough=None,bump=0,coord='Object'):
    N,K=nodes(m); tc=N.new('ShaderNodeTexCoord'); mp=N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=scale; t=N.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=ns; t.inputs['Detail'].default_value=det; t.inputs['Distortion'].default_value=dist
    cr=N.new('ShaderNodeValToRGB'); e=cr.color_ramp.elements; e[0].position=p0; e[0].color=(*c0,1); e[1].position=p1; e[1].color=(*c1,1)
    K.new(tc.outputs[coord],mp.inputs[0]); K.new(mp.outputs[0],t.inputs['Vector']); K.new(t.outputs[0],cr.inputs[0]); K.new(cr.outputs[0],b.inputs['Base Color'])
    if rough: mr=N.new('ShaderNodeMapRange'); mr.inputs[3].default_value,mr.inputs[4].default_value=rough; K.new(t.outputs[0],mr.inputs[0]); K.new(mr.outputs[0],b.inputs['Roughness'])
    if bump: bp=N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=bump; bp.inputs['Distance'].default_value=.02; K.new(t.outputs[0],bp.inputs['Height']); K.new(bp.outputs[0],b.inputs['Normal'])
    return t
def link(me,m,smooth=True,name='o'):
    bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-6); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); bm.free()
    for p in me.polygons: p.use_smooth=smooth
    o=bpy.data.objects.new(name,me); sc.collection.objects.link(o)
    if m: me.materials.append(m)
    return o
def lathe(prof,m,loc=(0,0,0),seg=96,split=40):
    v=[];f=[];n=len(prof)
    for i in range(seg):
        a=2*math.pi*i/seg
        for p,z in prof: v.append((p*math.cos(a),p*math.sin(a),z))
    for i in range(seg):
        j=(i+1)%seg
        for k in range(n-1): f.append((i*n+k,j*n+k,j*n+k+1,i*n+k+1))
    me=bpy.data.meshes.new('l'); me.from_pydata(v,[],f); o=link(me,m); o.location=loc
    if split: md=o.modifiers.new('e','EDGE_SPLIT'); md.split_angle=math.radians(split)
    return o
def box(loc,dim,m,bev=.01,rot=(0,0,0)):
    bpy.ops.mesh.primitive_cube_add(size=1,location=loc,rotation=rot); o=bpy.context.object; o.scale=dim; bpy.ops.object.transform_apply(location=False,rotation=False,scale=True); o.data.materials.append(m)
    if bev: d=o.modifiers.new('b','BEVEL'); d.width=bev; d.segments=3
    return o
def rod(a,b,rad,m,v=24):
    a=Vector(a);b=Vector(b);d=b-a; bpy.ops.mesh.primitive_cylinder_add(radius=rad,depth=d.length,location=(a+b)/2,vertices=v); o=bpy.context.object; o.rotation_mode='QUATERNION'; o.rotation_quaternion=d.to_track_quat('Z','Y'); o.data.materials.append(m)
    for p in o.data.polygons: p.use_smooth=len(p.vertices)==4
    return o
def torus(loc,R,rr,m,rot=(0,0,0),a=96,b=16):
    bpy.ops.mesh.primitive_torus_add(location=loc,rotation=rot,major_radius=R,minor_radius=rr,major_segments=a,minor_segments=b); o=bpy.context.object; o.data.materials.append(m); bpy.ops.object.shade_smooth(); return o
def ball(loc,rad,m,s=48):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=rad,location=loc,segments=s,ring_count=s//2); o=bpy.context.object; o.data.materials.append(m); bpy.ops.object.shade_smooth(); return o
def light(loc,look,size,p,col,sy=None,kind='AREA',hide=True):
    bpy.ops.object.light_add(type=kind,location=loc); o=bpy.context.object; o.data.energy=p; o.data.color=col
    if kind=='AREA':
        o.data.size=size
        if sy: o.data.shape='RECTANGLE'; o.data.size_y=sy
    else: o.data.shadow_soft_size=size
    if look: o.rotation_mode='QUATERNION'; o.rotation_quaternion=(Vector(look)-Vector(loc)).to_track_quat('-Z','Y')
    if hide: o.visible_camera=False
    return o
def world(col,s):
    w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; b=next(x for x in w.node_tree.nodes if x.type=='BACKGROUND'); b.inputs[0].default_value=(*col,1); b.inputs[1].default_value=s; return b
def cam(p,l,lens,f=None,fs=2.8):
    cd=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cd); sc.collection.objects.link(co); sc.camera=co; co.location=p; co.rotation_mode='QUATERNION'; co.rotation_quaternion=(Vector(l)-Vector(p)).to_track_quat('-Z','Y'); cd.lens=lens; cd.clip_end=500; cd.clip_start=.01
    if f: cd.dof.use_dof=True; cd.dof.focus_distance=f; cd.dof.aperture_fstop=fs
    return co
def proj(co,p):
    from bpy_extras.object_utils import world_to_camera_view as W
    bpy.context.view_layer.update(); q=W(sc,co,Vector(p)); return (q.x,1-q.y,q.z)
def wood(name,c0,c1,sc_=(.35,5,1),rough=(.25,.5),ns=1.6,bump=.12):
    m,b=mat(name,c0); ramp(m,b,sc_,ns,12,c0,c1,.3,.72,.6,rough,bump); return m
def render(f):
    f=os.path.abspath(f); r.filepath=f; t=time.time(); bpy.ops.render.render(write_still=True); print('R',f,round(time.time()-t,1),flush=True)
