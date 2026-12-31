import bpy,sys,math,time,os,json
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view
def arg(k,d):
    for a in sys.argv: 
        if a.startswith(k+'='): return a.split('=',1)[1]
    return d
RES=int(arg('res',1080)); SPP=int(arg('spp',48)); OUT=arg('out','o'); SHOT=arg('shot','wide'); ANG=[float(x) for x in arg('ang','0').split(',')]; TH=int(arg('th',4)); COLD=float(arg('fade','1'))
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene
r=sc.render; r.engine='CYCLES'; cy=sc.cycles; cy.device='CPU'; cy.samples=SPP; cy.use_denoising=True; cy.denoiser='OPENIMAGEDENOISE'; cy.use_adaptive_sampling=True; cy.adaptive_threshold=.03
cy.max_bounces=12; cy.transmission_bounces=12; cy.transparent_max_bounces=12; cy.caustics_refractive=False; cy.caustics_reflective=False; cy.sample_clamp_indirect=4; cy.blur_glossy=1
r.resolution_y=RES; r.resolution_x=RES*16//9; r.use_persistent_data=True; r.threads_mode='FIXED'; r.threads=TH
sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.view_settings.exposure=.25
r.image_settings.file_format='JPEG'; r.image_settings.quality=96
def mat(n,col,rough=.5,metal=0,trans=0,ior=1.45,em=None,es=0):
    m=bpy.data.materials.new(n); m.use_nodes=True; b=next(x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED')
    b.inputs['Base Color'].default_value=(*col,1); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal; b.inputs['IOR'].default_value=ior
    if trans: b.inputs['Transmission Weight'].default_value=trans
    if em: b.inputs['Emission Color'].default_value=(*em,1); b.inputs['Emission Strength'].default_value=es
    return m,b
def lathe(prof,m,name,loc=(0,0,0),seg=96,par=None):
    v=[];f=[];n=len(prof)
    for i in range(seg):
        a=2*math.pi*i/seg
        for p,z in prof: v.append((p*math.cos(a),p*math.sin(a),z))
    for i in range(seg):
        j=(i+1)%seg
        for k in range(n-1): f.append((i*n+k,j*n+k,j*n+k+1,i*n+k+1))
    me=bpy.data.meshes.new(name); me.from_pydata(v,[],f); me.validate(); 
    import bmesh; bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-5); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); bm.free()
    for p in me.polygons: p.use_smooth=True
    o=bpy.data.objects.new(name,me); sc.collection.objects.link(o); me.materials.append(m); o.location=loc
    md=o.modifiers.new('e','EDGE_SPLIT'); md.split_angle=math.radians(40)
    if par: o.parent=par
    return o
def rnd(pts,rad=.03,n=5):  # round corners of a profile
    out=[pts[0]]
    for a,b,c in zip(pts,pts[1:],pts[2:]):
        A,B,C=Vector(a),Vector(b),Vector(c); d1=(A-B);d2=(C-B); q=min(rad,d1.length*.45,d2.length*.45); p=B+d1.normalized()*q; s=B+d2.normalized()*q
        for i in range(n+1): t=i/n; w=(1-t)**2*p+2*t*(1-t)*B+t*t*s; out.append((w.x,w.y))
    return out+[pts[-1]]
def rod(a,b,rad,m,par=None):
    a=Vector(a);b=Vector(b);d=b-a; bpy.ops.mesh.primitive_cylinder_add(radius=rad,depth=d.length,location=(a+b)/2,vertices=24); o=bpy.context.object; o.rotation_mode='QUATERNION'; o.rotation_quaternion=d.to_track_quat('Z','Y'); o.data.materials.append(m)
    for p in o.data.polygons: p.use_smooth=len(p.vertices)==4
    if par: o.parent=par
    return o
brass,bb=mat('brass',(.83,.56,.24),.22,1); nt=brass.node_tree; n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=9; n.inputs['Detail'].default_value=8; mr=nt.nodes.new('ShaderNodeMapRange'); mr.inputs[3].default_value=.13; mr.inputs[4].default_value=.36; nt.links.new(n.outputs[0],mr.inputs[0]); nt.links.new(mr.outputs[0],bb.inputs['Roughness'])
glass,_=mat('glass',(1,1,1),0,0,1,1.45); tea,_=mat('tea',(.95,.42,.10),0,0,1,1.33,(1,.30,.05),.012); teah,_=mat('teah',(.95,.42,.10),0,0,1,1.33,(1,.30,.05),.012)
for m in (tea,teah):
    nt=m.node_tree; B=next(x for x in nt.nodes if x.type=='BSDF_PRINCIPLED'); tc=nt.nodes.new('ShaderNodeTexCoord'); sx=nt.nodes.new('ShaderNodeSeparateXYZ'); mr=nt.nodes.new('ShaderNodeMapRange'); mr.inputs[3].default_value=.015; mr.inputs[4].default_value=.085; nt.links.new(tc.outputs['Generated'],sx.inputs[0]); nt.links.new(sx.outputs[2],mr.inputs[0]); nt.links.new(mr.outputs[0],B.inputs['Emission Strength'])
cork,cb=mat('cork',(.42,.24,.12),.85); nt=cork.node_tree; v=nt.nodes.new('ShaderNodeTexNoise'); v.inputs['Scale'].default_value=14; v.inputs['Detail'].default_value=10; cr=nt.nodes.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].position=.35; cr.color_ramp.elements[0].color=(.16,.08,.035,1); cr.color_ramp.elements[1].position=.6; cr.color_ramp.elements[1].color=(.55,.34,.18,1); nt.links.new(v.outputs[0],cr.inputs[0]); nt.links.new(cr.outputs[0],cb.inputs['Base Color'])
# wood table
wood,wb=mat('wood',(.1,.05,.02),.35); nt=wood.node_tree; tc=nt.nodes.new('ShaderNodeTexCoord'); mp=nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(.35,5,1); ns=nt.nodes.new('ShaderNodeTexNoise'); ns.inputs['Scale'].default_value=1.6; ns.inputs['Detail'].default_value=12; ns.inputs['Distortion'].default_value=.6
cr=nt.nodes.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].position=.3; cr.color_ramp.elements[0].color=(.022,.009,.004,1); cr.color_ramp.elements[1].position=.72; cr.color_ramp.elements[1].color=(.17,.075,.030,1)
nt.links.new(tc.outputs['Object'],mp.inputs[0]); nt.links.new(mp.outputs[0],ns.inputs['Vector']); nt.links.new(ns.outputs[0],cr.inputs[0]); nt.links.new(cr.outputs[0],wb.inputs['Base Color']); mr=nt.nodes.new('ShaderNodeMapRange'); mr.inputs[3].default_value=.22; mr.inputs[4].default_value=.45; nt.links.new(ns.outputs[0],mr.inputs[0]); nt.links.new(mr.outputs[0],wb.inputs['Roughness'])
bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.12; nt.links.new(ns.outputs[0],bp.inputs['Height']); nt.links.new(bp.outputs[0],wb.inputs['Normal'])
bpy.ops.mesh.primitive_cube_add(size=1,location=(0,3,-.25)); t=bpy.context.object; t.scale=(40,16,.5); bpy.ops.object.transform_apply(scale=True,location=False); t.data.materials.append(wood)
# balance
H=5.2; A=2.55
lathe(rnd([(0,0),(1.25,0),(1.25,.14),(1.05,.26),(.35,.36),(.17,.62),(.12,.8),(.12,2.4),(.19,2.5),(.19,2.62),(.11,2.72),(.09,H-.35),(.17,H-.28),(.17,H-.12),(0,H-.08)],.05),brass,'col')
beam=bpy.data.objects.new('beam',None); sc.collection.objects.link(beam); beam.location=(0,0,H)
def taper(s):
    vs=[];fs=[];N=24
    for i in range(N+1):
        x=s*A*i/N; h=.17*(1-.68*i/N); y=.055*(1-.4*i/N)
        vs+=[(x,-y,h-.02),(x,y,h-.02),(x,y,-h*.6),(x,-y,-h*.6)]
    for i in range(N):
        for k in range(4): fs.append((i*4+k,i*4+(k+1)%4,i*4+4+(k+1)%4,i*4+4+k))
    fs+=[(0,1,2,3),(N*4+3,N*4+2,N*4+1,N*4)]
    me=bpy.data.meshes.new('b'); me.from_pydata(vs,[],fs); import bmesh; bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); bm.free(); o=bpy.data.objects.new('b',me); sc.collection.objects.link(o); me.materials.append(brass); o.parent=beam; m=o.modifiers.new('v','BEVEL'); m.width=.018; m.segments=3
taper(1);taper(-1); rod((0,-.16,0),(0,.16,0),.14,brass,beam); rod((0,-.05,0),(0,-.05,-1.5),.022,brass,beam)
lathe(rnd([(0,.12),(.09,.14),(.13,.26),(.07,.38),(.05,.44),(0,.52)],.04),brass,'fin',par=beam)
for s in(-1,1): rod((s*A,-.12,0),(s*A,.12,0),.05,brass,beam)
CUPZ=-3.35
def side(s,hot):
    e=bpy.data.objects.new('p',None); sc.collection.objects.link(e)
    lathe(rnd([(0,-.10),(.7,-.09),(1.12,.02),(1.18,.09),(1.14,.10),(1.08,.05),(.68,-.05),(0,-.06)],.04),brass,'pan',(0,0,CUPZ),par=e)
    for k in range(3):
        a=math.radians(90+120*k); rod((0,0,-.12),(1.14*math.cos(a),1.14*math.sin(a),CUPZ+.08),.016,brass,e)
    rod((0,0,.02),(0,0,-.2),.03,brass,e)
    z=CUPZ-.05
    R=.66;h=1.45;w=.05
    lathe(rnd([(0,0),(R-.08,0),(R,.10),(R,h),(R-w,h),(R-w,.16),(R-.14,.09),(0,.09)],.05,6),glass,'cup',(0,0,z),par=e)
    q=.004; T=1.08
    lathe(rnd([(0,.09+q),(R-.14,.09+q),(R-w-q,.16),(R-w-q,T),(0,T)],.02),teah if hot else tea,'tea',(0,0,z),par=e)
    lathe(rnd([(0,h-.16),(R-w-.01,h-.16),(R-w-.01,h),(R+.02,h+.01),(R+.02,h+.14),(0,h+.14)],.03),cork,'cork',(0,0,z),par=e)
    return e
L=side(-1,0);Rr=side(1,1)
def pose(d):
    t=math.radians(d); beam.rotation_euler=(0,t,0)  # +: right goes down
    for s,o in((-1,L),(1,Rr)): o.location=(s*A*math.cos(t),0,H-s*A*math.sin(t))
def light(loc,look,size,p,col,sy=None):
    bpy.ops.object.light_add(type='AREA',location=loc); o=bpy.context.object; o.data.energy=p; o.data.color=col; o.data.size=size
    if sy: o.data.shape='RECTANGLE'; o.data.size_y=sy
    o.rotation_mode='QUATERNION'; o.rotation_quaternion=(Vector(look)-Vector(loc)).to_track_quat('-Z','Y'); return o
light((-9,1.5,7),(0,0,2.2),3.2,1500,(.62,.78,1),5); light((7,6,6),(0,0,2.5),2.5,1500,(1,.62,.30),4); light((1,-9,9),(0,0,2),5,230,(1,.88,.74))
for s in(-1,1):
    o=light((s*2.7,5.5,1.6),(s*2.55,0,2.4),2.6,170,(1,.80,.55),2.0); o.visible_camera=False; o.visible_glossy=False; o.visible_transmission=False
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; b=next(x for x in w.node_tree.nodes if x.type=='BACKGROUND'); b.inputs[0].default_value=(.02,.026,.045,1); b.inputs[1].default_value=.6
# backdrop: wall + bokeh lamps
wall,_=mat('wall',(.045,.05,.075),.9); bpy.ops.mesh.primitive_plane_add(size=1,location=(0,17,8),rotation=(math.pi/2,0,0)); p=bpy.context.object; p.scale=(70,40,1); p.data.materials.append(wall)
import random; random.seed(4)
for i in range(26):
    c=random.choice([(1,.55,.2),(1,.7,.4),(1,.45,.15),(.45,.65,1)]); m,_=mat('k%d'%i,(0,0,0),1,em=c,es=random.uniform(3,14)); bpy.ops.mesh.primitive_uv_sphere_add(radius=random.uniform(.05,.11),location=(random.uniform(-13,13),random.uniform(12,15.5),random.uniform(1.2,9))); bpy.context.object.data.materials.append(m)
cd=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cd); sc.collection.objects.link(co); sc.camera=co; cd.dof.use_dof=True; cd.dof.aperture_blades=0
def cam(p,l,f,ap,focus):
    co.location=p; co.rotation_mode='QUATERNION'; co.rotation_quaternion=(Vector(l)-Vector(p)).to_track_quat('-Z','Y'); cd.lens=f; cd.dof.focus_distance=focus; cd.dof.aperture_fstop=ap
SH={'wide':((0.0,-13.5,3.9),(0,0,2.95),42,.09,13.2),'close':((4.6,-7.6,2.9),(2.55,0,2.1),62,.10,7.7)}
cam(*SH[SHOT]); meta={}
for d in ANG:
    pose(d); f=f'{OUT}_{d:+07.3f}.jpg'
    bpy.context.view_layer.update()
    if arg('one','') and os.path.exists(f): continue
    r.filepath=os.path.abspath(f); t0=time.time(); bpy.ops.render.render(write_still=True); print('R',f,round(time.time()-t0,1),flush=True)
    meta[d]={k:[round(x,4) for x in world_to_camera_view(sc,co,Vector(o.location)+Vector((0,0,CUPZ+.6)))][:2] for k,o in(('L',L),('R',Rr))}
print(json.dumps(meta))
