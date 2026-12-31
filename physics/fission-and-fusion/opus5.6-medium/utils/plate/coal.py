# units: metres. pellet 1 cm x 1.2 cm; heap = 1 tonne of coal (cone r 1.19 m, h 0.84 m at bulk 800 kg/m3)
import bpy,math,sys,random
from mathutils import Vector,Euler
out,samp,W,H=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4])
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene
S.render.engine='CYCLES';c=S.cycles;c.device='CPU';c.samples=samp;c.use_denoising=True;c.max_bounces=6;c.use_adaptive_sampling=True;c.adaptive_threshold=.03;c.sample_clamp_indirect=5
S.render.resolution_x=W;S.render.resolution_y=H;S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.view_settings.exposure=.35;S.render.image_settings.file_format='PNG'
random.seed(3);U=random.uniform
def mat(n,col,ro=.5,me=0,spec=.5):
    m=bpy.data.materials.new(n);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*col,1);b.inputs['Roughness'].default_value=ro;b.inputs['Metallic'].default_value=me;b.inputs['Specular IOR Level'].default_value=spec;return m,m.node_tree.nodes,m.node_tree.links,b
def noise(N,K,b,scale,strength,dist,map_=None,det=8):
    co=N.new('ShaderNodeTexCoord');mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=map_ or (1,1,1);n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=scale;n.inputs['Detail'].default_value=det;bp=N.new('ShaderNodeBump');bp.inputs['Strength'].default_value=strength;bp.inputs['Distance'].default_value=dist
    K.new(co.outputs['Object'],mp.inputs[0]);K.new(mp.outputs[0],n.inputs['Vector']);K.new(n.outputs[0],bp.inputs['Height']);K.new(bp.outputs[0],b.inputs['Normal']);return n
def ramp(N,K,n,b,a,c1,c2,p0=.35,p1=.7):
    r=N.new('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].position=p0;e[0].color=(*c1,1);e[1].position=p1;e[1].color=(*c2,1);K.new(n.outputs[0],r.inputs[0]);K.new(r.outputs[0],b.inputs[a])
# ---- coal
cm,N,K,b=mat('coal',(.012,.012,.014),.28,0,.75);n=noise(N,K,b,38,.35,.004);mr=N.new('ShaderNodeMapRange');mr.inputs[3].default_value=.12;mr.inputs[4].default_value=.62;K.new(n.outputs[0],mr.inputs[0]);K.new(mr.outputs[0],b.inputs['Roughness'])
import bmesh
R=[]
for k in range(14):
    bm=bmesh.new()
    for i in range(16):
        v=Vector((random.gauss(0,1),random.gauss(0,1),random.gauss(0,1))).normalized();bm.verts.new((v.x*U(.8,1.15),v.y*U(.65,.95),v.z*U(.5,.85)))
    bmesh.ops.convex_hull(bm,input=bm.verts);bmesh.ops.bevel(bm,geom=bm.edges[:],offset=.05,segments=1,affect='EDGES')
    me=bpy.data.meshes.new(f'r{k}');bm.to_mesh(me);me.materials.append(cm);R.append(me)
def lump(x,y,z,s): o=bpy.data.objects.new('l',random.choice(R));S.collection.objects.link(o);o.location=(x,y,z);o.scale=(s,s,s);o.rotation_euler=(U(0,6.3),U(0,6.3),U(0,6.3))
HX,HY,RR,HH=.10,2.95,1.19,.84;FL=-.30
core=bpy.ops.mesh.primitive_cone_add(vertices=48,radius1=RR-.05,radius2=.02,depth=HH-.06,location=(HX,HY,FL+(HH-.06)/2));bpy.context.object.data.materials.append(cm)
for i in range(3600):
    r=RR*math.sqrt(U(0,1));a=U(0,6.2832);y=math.sin(a)*r
    if y>.45: continue
    lump(HX+math.cos(a)*r,HY+y,FL+HH*(1-r/RR)*1.0+U(-.02,.025),random.choice([U(.018,.03),U(.025,.045),U(.03,.055)]))
for i in range(160):
    r=RR*U(.98,1.35)**1.0;a=U(3.3,6.1);lump(HX+math.cos(a)*r,HY+math.sin(a)*r,FL+.012,U(.008,.03))
# ---- floor, wall
fm,N,K,b=mat('floor',(.12,.11,.10),.8);n=noise(N,K,b,4,.3,.02);ramp(N,K,n,b,'Base Color',(.045,.04,.036),(.17,.15,.13))
bpy.ops.mesh.primitive_plane_add(size=30,location=(0,8,FL));bpy.context.object.data.materials.append(fm)
wm,N,K,b=mat('wall',(.2,.1,.07),.85)
br=N.new('ShaderNodeTexBrick');co=N.new('ShaderNodeTexCoord');mp=N.new('ShaderNodeMapping');mp.inputs['Rotation'].default_value=(math.pi/2,0,0);br.inputs['Scale'].default_value=2.2;br.inputs['Color1'].default_value=(.16,.062,.036,1);br.inputs['Color2'].default_value=(.10,.042,.028,1);br.inputs['Mortar'].default_value=(.10,.085,.07,1);br.inputs['Mortar Size'].default_value=.012
K.new(co.outputs['Object'],mp.inputs[0]);K.new(co.outputs['UV'],br.inputs['Vector']);K.new(br.outputs[0],b.inputs['Base Color'])
mp2=N.new('ShaderNodeMapping');mp2.inputs['Scale'].default_value=(14,14,14);K.new(co.outputs['UV'],mp2.inputs[0]);K.new(mp2.outputs[0],br.inputs['Vector'])
bpy.ops.mesh.primitive_plane_add(size=16,location=(0,5.2,4),rotation=(math.pi/2,0,0));bpy.context.object.data.materials.append(wm)
# ---- table plank
tm,N,K,b=mat('wood',(.2,.1,.05),.45);n=noise(N,K,b,22,.25,.0012,(.10,1.6,1.6),10);ramp(N,K,n,b,'Base Color',(.055,.028,.014),(.30,.17,.085),.3,.75)
bpy.ops.mesh.primitive_cube_add(size=1,location=(0,.02,-.02));o=bpy.context.object;o.scale=(1.2,.34,.04);bpy.ops.object.transform_apply(scale=True);m=o.modifiers.new('b','BEVEL');m.width=.004;m.segments=3;o.data.materials.append(tm)
# ---- pellet: dark grey ceramic, chamfered ends, slight dish
pm,N,K,b=mat('uo2',(.035,.036,.040),.42,.15,.6);noise(N,K,b,900,.12,.0004,(1,1,.25))
def lathe(prof,mt,seg=128):
    v=[];f=[];n=len(prof)
    for r,z in prof:
        for k in range(seg): a=2*math.pi*k/seg;v.append((r*math.cos(a),r*math.sin(a),z))
    for i in range(n-1):
        for k in range(seg): f.append((i*seg+k,i*seg+(k+1)%seg,(i+1)*seg+(k+1)%seg,(i+1)*seg+k))
    me=bpy.data.meshes.new('p');me.from_pydata(v,[],f);me.update();o=bpy.data.objects.new('p',me);S.collection.objects.link(o);me.materials.append(mt)
    for p in me.polygons:p.use_smooth=True
    m=o.modifiers.new('e','EDGE_SPLIT');m.split_angle=.5;return o
r,h=.005,.012
P=[(1e-6,.0004),(.0034,.0001),(.0040,0),(.0046,0),(r,.0004),(r,h-.0004),(.0046,h),(.0040,h),(.0036,h-.00012),(.002,h-.0004),(1e-6,h-.0005)]
p=lathe(P,pm);p.location=(0,0,0)
# ---- pencil for scale (7 mm hex)
ym,N,K,b=mat('paint',(.72,.36,.02),.28);wd,N,K,b2=mat('pw',(.55,.34,.18),.7);gr,N,K,b3=mat('lead',(.03,.03,.03),.35,.4)
def hexa(x0,x1,r0,r1,mt,seg=6):
    v=[];f=[]
    for x,r in((x0,r0),(x1,r1)):
        for k in range(seg): a=math.pi*2*k/seg+math.pi/6;v.append((x,r*math.cos(a),r*math.sin(a)))
    for k in range(seg): f.append((k,(k+1)%seg,seg+(k+1)%seg,seg+k))
    f+= [tuple(range(seg)),tuple(range(seg,2*seg))];me=bpy.data.meshes.new('h');me.from_pydata(v,[],f);me.update();o=bpy.data.objects.new('h',me);S.collection.objects.link(o);me.materials.append(mt);return o
E=bpy.data.objects.new('E',None);S.collection.objects.link(E)
for o in(hexa(.02,.19,.0038,.0038,ym),hexa(.006,.02,.0014,.0037,wd,24),hexa(0,.006,.0002,.0014,gr,24)): o.parent=E
E.location=(.016,-.008,.0034);E.rotation_euler=(0,0,math.radians(-9))
# ---- light
def area(loc,tgt,sx,sy,col,pw):
    l=bpy.data.lights.new('a','AREA');l.shape='RECTANGLE';l.size=sx;l.size_y=sy;l.color=col;l.energy=pw;o=bpy.data.objects.new('a',l);S.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
area((-2.6,1.2,2.2),(HX,HY,.1),1.2,1.6,(1,.80,.58),190)
area((2.8,4.4,1.7),(HX,HY,.2),1.,1.4,(.55,.72,1),120)
area((-.55,.35,.55),(0,0,0),.35,.35,(1,.84,.64),7)
area((.6,-.2,.35),(0,0,0),.3,.3,(.6,.75,1),1.2)
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.02,.024,.032,1)
cam=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',cam);S.collection.objects.link(co);S.camera=co;cam.sensor_width=36
co.location=(.012,-.215,.060);co.rotation_euler=(Vector((.022,0,.030))-co.location).to_track_quat('-Z','Y').to_euler();cam.lens=33;cam.clip_start=.01
cam.dof.use_dof=True;cam.dof.focus_distance=.222;cam.dof.aperture_fstop=13
S.render.filepath=out;bpy.ops.render.render(write_still=True)
