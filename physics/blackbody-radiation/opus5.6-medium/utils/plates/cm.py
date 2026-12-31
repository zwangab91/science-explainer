import bpy,sys,math,time,os,random
import bmesh
from mathutils import Vector,Matrix
def arg(k,d):
    for a in sys.argv:
        if a.startswith(k+'='): return a.split('=',1)[1]
    return d
RES=int(arg('res',270)); SPP=int(arg('spp',24)); OUT=arg('out','/tmp/o'); PASS=arg('pass','all').split(','); TH=int(arg('th',4))
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene
r=sc.render; r.engine='CYCLES'; cy=sc.cycles; cy.device='CPU'; cy.samples=SPP; cy.use_denoising=True; cy.denoiser='OPENIMAGEDENOISE'; cy.use_adaptive_sampling=True; cy.adaptive_threshold=.02
cy.max_bounces=12; cy.diffuse_bounces=6; cy.glossy_bounces=8; cy.transmission_bounces=10; cy.transparent_max_bounces=16; cy.caustics_refractive=False; cy.caustics_reflective=True; cy.sample_clamp_indirect=0; cy.blur_glossy=.5
r.resolution_y=RES; r.resolution_x=RES*16//9; r.use_persistent_data=True; r.threads_mode='FIXED'; r.threads=TH
sc.view_settings.view_transform='Raw'
r.image_settings.file_format='OPEN_EXR'; r.image_settings.color_mode='RGB'; r.image_settings.color_depth='32'
MATS={}
def mat(n,col,rough=.5,metal=0,trans=0,ior=1.45,coat=0,body=None,sss=0):
    m=bpy.data.materials.new(n); m.use_nodes=True; b=next(x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED')
    I=b.inputs; I['Base Color'].default_value=(*col,1); I['Roughness'].default_value=rough; I['Metallic'].default_value=metal; I['IOR'].default_value=ior
    if trans: I['Transmission Weight'].default_value=trans
    if coat: I['Coat Weight'].default_value=coat; I['Coat Roughness'].default_value=.05
    if sss: I['Subsurface Weight'].default_value=sss; I['Subsurface Radius'].default_value=(.01,.004,.002); 
    I['Emission Strength'].default_value=0
    MATS[n]=dict(m=m,b=b,body=body or n,col=col); return m
def nd(m,t,**k):
    n=m.node_tree.nodes.new(t)
    for a,v in k.items():
        try: n.inputs[a.replace('_',' ')].default_value=v
        except Exception: setattr(n,a,v)
    return n
def lk(m,a,b): m.node_tree.links.new(a,b)
def link(n,me,m,loc=(0,0,0)):
    o=bpy.data.objects.new(n,me); sc.collection.objects.link(o); me.materials.append(m); o.location=loc; return o
def lathe(prof,m,name,loc=(0,0,0),seg=128,ang=40):
    v=[];f=[];n=len(prof)
    for i in range(seg):
        a=2*math.pi*i/seg
        for p,z in prof: v.append((p*math.cos(a),p*math.sin(a),z))
    for i in range(seg):
        j=(i+1)%seg
        for k in range(n-1): f.append((i*n+k,j*n+k,j*n+k+1,i*n+k+1))
    me=bpy.data.meshes.new(name); me.from_pydata(v,[],f)
    bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-5); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); bm.free()
    for p in me.polygons: p.use_smooth=True
    o=link(name,me,m,loc); md=o.modifiers.new('e','EDGE_SPLIT'); md.split_angle=math.radians(ang); return o
def rnd(pts,rad=.03,n=5):
    out=[pts[0]]
    for a,b,c in zip(pts,pts[1:],pts[2:]):
        A,B,C=Vector(a),Vector(b),Vector(c); d1=(A-B);d2=(C-B); q=min(rad,d1.length*.45,d2.length*.45); p=B+d1.normalized()*q; s=B+d2.normalized()*q
        for i in range(n+1): t=i/n; w=(1-t)**2*p+2*t*(1-t)*B+t*t*s; out.append((w.x,w.y))
    return out+[pts[-1]]
def spl(pts,n=8):  # catmull-rom profile
    P=[pts[0]]+pts+[pts[-1]];out=[]
    for i in range(1,len(P)-2):
        a,b,c,d=[Vector(q) for q in P[i-1:i+3]]
        for j in range(n): t=j/n; out.append(tuple(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3)))
    return out+[pts[-1]]
def box(loc,size,m,bev=.02,rot=(0,0,0),sub=0):
    bpy.ops.mesh.primitive_cube_add(size=1,location=loc,rotation=rot); o=bpy.context.object; o.scale=size; bpy.ops.object.transform_apply(scale=True,location=False,rotation=False); o.data.materials.append(m)
    if bev: d=o.modifiers.new('b','BEVEL'); d.width=bev; d.segments=3
    return o
def tube(pts,rad,m,name='tube',res=8,taper=None):
    cu=bpy.data.curves.new(name,'CURVE'); cu.dimensions='3D'; cu.bevel_depth=rad; cu.bevel_resolution=res; cu.use_fill_caps=True; s=cu.splines.new('NURBS'); s.points.add(len(pts)-1); s.use_endpoint_u=True; s.order_u=4; s.resolution_u=16
    for i,p in enumerate(pts): s.points[i].co=(*p,1); s.points[i].radius=taper[i] if taper else 1
    o=bpy.data.objects.new(name,cu); sc.collection.objects.link(o); cu.materials.append(m); return o
LIGHTS=[]
def light(loc,look,size,p,col,sy=None,vis=False):
    bpy.ops.object.light_add(type='AREA',location=loc); o=bpy.context.object; o.data.energy=p; o.data.color=col; o.data.size=size
    if sy: o.data.shape='RECTANGLE'; o.data.size_y=sy
    o.rotation_mode='QUATERNION'; o.rotation_quaternion=(Vector(look)-Vector(loc)).to_track_quat('-Z','Y'); o.visible_camera=vis; LIGHTS.append(o); return o
def world(col,s=1):
    w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; b=next(x for x in w.node_tree.nodes if x.type=='BACKGROUND'); b.inputs[0].default_value=(*col,1); b.inputs[1].default_value=s; return b
def cam(p,l,f,ap=0,focus=None,shift=(0,0)):
    cd=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cd); sc.collection.objects.link(co); sc.camera=co; cd.clip_start=.001
    co.location=p; co.rotation_mode='QUATERNION'; co.rotation_quaternion=(Vector(l)-Vector(p)).to_track_quat('-Z','Y'); cd.lens=f; cd.shift_x,cd.shift_y=shift
    if ap: cd.dof.use_dof=True; cd.dof.aperture_fstop=ap; cd.dof.focus_distance=focus or (Vector(l)-Vector(p)).length
    return co
def wood(n='wood',body='table',dark=1):
    m=mat(n,(.1,.05,.02),.4,body=body); b=MATS[n]['b']; tc=nd(m,'ShaderNodeTexCoord'); mp=nd(m,'ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1.2,16,1); ns=nd(m,'ShaderNodeTexNoise',Scale=1.6,Detail=12.,Distortion=.6)
    cr=nd(m,'ShaderNodeValToRGB'); e=cr.color_ramp.elements; e[0].position=.3; e[0].color=(.04*dark,.018*dark,.008*dark,1); e[1].position=.72; e[1].color=(.26*dark,.125*dark,.055*dark,1)
    lk(m,tc.outputs['Object'],mp.inputs[0]); lk(m,mp.outputs[0],ns.inputs['Vector']); lk(m,ns.outputs[0],cr.inputs[0]); lk(m,cr.outputs[0],b.inputs['Base Color'])
    mr=nd(m,'ShaderNodeMapRange'); mr.inputs[3].default_value=.28; mr.inputs[4].default_value=.5; lk(m,ns.outputs[0],mr.inputs[0]); lk(m,mr.outputs[0],b.inputs['Roughness'])
    bp=nd(m,'ShaderNodeBump',Strength=.12,Distance=.01); lk(m,ns.outputs[0],bp.inputs['Height']); lk(m,bp.outputs[0],b.inputs['Normal']); return m
def shoot(name):
    sc.render.filepath=f'{OUT}_{name}.exr'; t=time.time(); bpy.ops.render.render(write_still=True); print('R',name,round(time.time()-t,1),flush=True)
