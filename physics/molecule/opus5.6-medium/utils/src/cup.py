import bpy,sys,math; from mathutils import Vector
a=sys.argv; mode,scale,fov_div,spp,out=a[1],float(a[2]),float(a[3]),int(a[4]),a[5]
bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; D=bpy.data
def obj(name,v,f,smooth=True):
    m=D.meshes.new(name); m.from_pydata(v,[],f); o=D.objects.new(name,m); S.collection.objects.link(o)
    if smooth: m.polygons.foreach_set('use_smooth',[True]*len(f))
    return o
def lathe(name,prof,n=128):
    v=[(r*math.cos(2*math.pi*i/n),r*math.sin(2*math.pi*i/n),z) for r,z in prof for i in range(n)]; k=len(prof)
    f=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(k-1) for i in range(n)]; return obj(name,v,f)
def mat(name,**kw):
    m=D.materials.new(name); m.use_nodes=True; b=next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED')
    for k,v in kw.items(): b.inputs[k.replace('_',' ')].default_value=v
    return m,m.node_tree,b
def cr(pts,n=8):  # catmull-rom profile
    o=[]; P=[pts[0]]+pts+[pts[-1]]
    for i in range(1,len(P)-2):
        for j in range(n):
            t=j/n; o.append(tuple(.5*(2*P[i][k]+(P[i+1][k]-P[i-1][k])*t+(2*P[i-1][k]-5*P[i][k]+4*P[i+1][k]-P[i+2][k])*t*t+(3*P[i][k]-P[i-1][k]-3*P[i+1][k]+P[i+2][k])*t**3) for k in(0,1)))
    return o+[pts[-1]]
# units: decimetres
cer,_,_=mat('cer',Base_Color=(.80,.77,.70,1),Roughness=.16,Subsurface_Weight=.15,Coat_Weight=.6); 
cup=lathe('cup',cr([(.02,.10),(.24,.10),(.27,.075),(.30,.10),(.40,.22),(.47,.45),(.49,.70),(.505,.80),(.495,.812),(.482,.80),(.465,.70),(.445,.45),(.38,.25),(.25,.16),(.02,.15)])); cup.data.materials.append(cer)
sau=lathe('sau',cr([(.0001,.03),(.3,.03),(.55,.06),(.78,.125),(.80,.137),(.78,.142),(.55,.085),(.33,.06),(.0001,.06)])); sau.data.materials.append(cer)
# handle
cu=D.curves.new('h','CURVE'); cu.dimensions='3D'; cu.bevel_depth=.042; cu.bevel_resolution=8; sp=cu.splines.new('BEZIER'); pts=[(.47,.66),(.72,.62),(.70,.36),(.42,.27)]; sp.bezier_points.add(3)
for b,(x,z) in zip(sp.bezier_points,pts): b.co=(x,0,z); b.handle_left_type=b.handle_right_type='AUTO'
sp.resolution_u=24; h=D.objects.new('h',cu); h.scale=(1,1.35,1); h.rotation_euler=(0,0,math.radians(-28)); h.data.materials.append(cer); S.collection.objects.link(h)
# tea
tea=lathe('tea',[(.0001,.655),(.2,.655),(.40,.655),(.452,.657),(.459,.664)]); m,nt,b=mat('tea',Base_Color=(.30,.075,.012,1),Roughness=.03,IOR=1.33,Coat_Weight=.3); tea.data.materials.append(m)
nz=nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=5; bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.05; bp.inputs['Distance'].default_value=.05; nt.links.new(nz.outputs[0],bp.inputs['Height']); nt.links.new(bp.outputs[0],b.inputs['Normal'])
b.inputs['Emission Color'].default_value=(.8,.22,.03,1); b.inputs['Emission Strength'].default_value=.07
# table
t=obj('table',[(-8,-6,0),(8,-6,0),(8,2.6,0),(-8,2.6,0)],[(0,1,2,3)],False); m,nt,b=mat('wood',Roughness=.38,Coat_Weight=.2); t.data.materials.append(m)
tc=nt.nodes.new('ShaderNodeTexCoord'); mp=nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(.5,6,1); nz=nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=2.2; nz.inputs['Detail'].default_value=9; nz.inputs['Distortion'].default_value=.6
rp=nt.nodes.new('ShaderNodeValToRGB'); rp.color_ramp.elements[0].color=(.022,.010,.005,1); rp.color_ramp.elements[1].color=(.13,.058,.024,1); rp.color_ramp.elements[0].position=.3; rp.color_ramp.elements[1].position=.72
nt.links.new(tc.outputs['Object'],mp.inputs[0]); nt.links.new(mp.outputs[0],nz.inputs[0]); nt.links.new(nz.outputs[0],rp.inputs[0]); nt.links.new(rp.outputs[0],b.inputs['Base Color'])
bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.12; nt.links.new(nz.outputs[0],bp.inputs['Height']); nt.links.new(bp.outputs[0],b.inputs['Normal'])
# window: two panes 3 x 3 dm each, plane y=2.7
WY=2.7; PS=3.0; wood,_,_=mat('frame',Base_Color=(.09,.075,.065,1),Roughness=.5)
def box(x0,x1,z0,z1,y0,y1):
    v=[(x,y,z) for x in(x0,x1) for y in(y0,y1) for z in(z0,z1)]; o=obj('b',v,[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],False); o.data.materials.append(wood); bv=o.modifiers.new('b','BEVEL'); bv.width=.02; bv.segments=3
def mkfrost(fn):
    fr,nt,b=mat('frost',Base_Color=(.75,.88,1,1),Roughness=.45,Transmission_Weight=.0); im=nt.nodes.new('ShaderNodeTexImage'); im.image=D.images.load(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.dirname(__import__('os').path.abspath(__file__))),'tex',fn)); im.image.colorspace_settings.name='Non-Color'; im.interpolation='Cubic'
    tr=nt.nodes.new('ShaderNodeBsdfTransparent'); tl=nt.nodes.new('ShaderNodeBsdfTranslucent'); tl.inputs[0].default_value=(.7,.86,1,1); mx=nt.nodes.new('ShaderNodeMixShader'); mx.inputs[0].default_value=.6; m2=nt.nodes.new('ShaderNodeMixShader'); ou=next(n for n in nt.nodes if n.type=='OUTPUT_MATERIAL')
    bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.7; bp.inputs['Distance'].default_value=.02; nt.links.new(im.outputs[0],bp.inputs['Height']); nt.links.new(bp.outputs[0],b.inputs['Normal'])
    nt.links.new(b.outputs[0],mx.inputs[1]); nt.links.new(tl.outputs[0],mx.inputs[2]); ml=nt.nodes.new('ShaderNodeMath'); ml.operation='MULTIPLY'; ml.inputs[1].default_value=.92; nt.links.new(im.outputs[0],ml.inputs[0]); nt.links.new(ml.outputs[0],m2.inputs[0]); nt.links.new(tr.outputs[0],m2.inputs[1]); nt.links.new(mx.outputs[0],m2.inputs[2]); nt.links.new(m2.outputs[0],ou.inputs[0])
    return fr
FA,FB=mkfrost('frost.png'),mkfrost('frost2.png')
Z0=.35
for ix in range(-2,3):
    x=ix*(PS+.22)-1.61+1.61
    for iz in range(2):
        z=Z0+iz*(PS+.22); o=obj('p',[(x-PS/2,WY,z),(x+PS/2,WY,z),(x+PS/2,WY,z+PS),(x-PS/2,WY,z+PS)],[(0,1,2,3)],False); u=o.data.uv_layers.new()
        c=[(0,0),(1,0),(1,1),(0,1)]; fl=(ix%2,iz%2)
        for i,l in enumerate(u.data): l.uv=((1-c[i][0]) if fl[0] else c[i][0],c[i][1])
        o.data.materials.append(FA if ix==0 and iz==0 else FB)
    box(x+PS/2,x+PS/2+.22,0,7.2,WY-.08,WY+.1)
for iz in range(3): z=Z0-.22+iz*(PS+.22); box(-9,9,z,z+.22,WY-.09,WY+.1)
box(-9,9,-.05,.14,2.0,WY+.1)
# outside: dusk gradient + bokeh lights
bk=obj('bk',[(-40,30,-14),(40,30,-14),(40,30,26),(-40,30,26)],[(0,1,2,3)],False); m=D.materials.new('sky');m.use_nodes=True;nt=m.node_tree;nt.nodes.clear();ou=nt.nodes.new('ShaderNodeOutputMaterial');em=nt.nodes.new('ShaderNodeEmission');tc=nt.nodes.new('ShaderNodeTexCoord');sx=nt.nodes.new('ShaderNodeSeparateXYZ');rp=nt.nodes.new('ShaderNodeValToRGB');nt.links.new(tc.outputs['Generated'],sx.inputs[0]);nt.links.new(sx.outputs[2],rp.inputs[0]);nt.links.new(rp.outputs[0],em.inputs[0]);nt.links.new(em.outputs[0],ou.inputs[0]);em.inputs[1].default_value=.5
e=rp.color_ramp.elements;e[0].color=(.02,.035,.07,1);e[0].position=.2;e[1].color=(.03,.075,.19,1);e[1].position=.8;q=e.new(.42);q.color=(.13,.17,.30,1); bk.data.materials.append(m)
import random; random.seed(3)
for i in range(46):
    m=D.materials.new('l');m.use_nodes=True;nt=m.node_tree;nt.nodes.clear();ou=nt.nodes.new('ShaderNodeOutputMaterial');em=nt.nodes.new('ShaderNodeEmission');em.inputs[0].default_value=random.choice([(1,.55,.2,1),(1,.7,.4,1),(1,.4,.15,1),(.6,.8,1,1)]);em.inputs[1].default_value=random.uniform(6,22);nt.links.new(em.outputs[0],ou.inputs[0])
    bpy.ops.mesh.primitive_uv_sphere_add(radius=random.uniform(.06,.14),location=(random.choice([-1,1])*random.uniform(3.2,18),random.uniform(20,28),random.uniform(-5,3.5)));bpy.context.object.data.materials.append(m)
# lights
def area(loc,tgt,size,pw,col):
    l=D.lights.new('a','AREA');l.size=size;l.energy=pw;l.color=col;o=D.objects.new('a',l);o.location=loc;o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler();o.visible_camera=False;S.collection.objects.link(o)
area((3.6,-1.6,3.2),(0,0,.5),1.2,105,(1,.66,.36)); area((-3.2,1.9,3.4) if mode!='frost' else (-3.4,-2.6,4.2),(0,0,.5) if mode!='frost' else (0,2.7,1.6),2.2 if mode!='frost' else 3.4,60 if mode!='frost' else 120,(.42,.62,1)); area((0,6,6),(0,2.7,2),6,300,(.45,.65,1))
w=D.worlds.new('w');S.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.02,.028,.05,1);w.node_tree.nodes['Background'].inputs[1].default_value=.6
cam=D.cameras.new('c');co=D.objects.new('c',cam);S.collection.objects.link(co);S.camera=co
if mode=='cup': E,T,fv=(-.75,-3.0,1.95),(0,.17,.655),46; fd=None
elif mode=='frost': E,T,fv=(0,-5.2,2.25),(0,2.7,Z0+PS*(1-.52)),60
else: E,T,fv=(-1.2,-4.2,1.35),(-.1,1.2,1.05),40
co.location=E;co.rotation_euler=(Vector(T)-Vector(E)).to_track_quat('-Z','Y').to_euler();cam.sensor_width=36
f0=18/math.tan(math.radians(fv/2));cam.lens=f0*fov_div;cam.dof.use_dof=True;cam.dof.focus_distance=(Vector(T if mode!='wide' else (0,0,.5))-Vector(E)).length;ap={'cup':.05,'frost':.03,'wide':.035}[mode];cam.dof.aperture_fstop=f0/1000/(2*ap/1)*fov_div  # keep physical aperture fixed
cam.clip_end=200;cam.clip_start=.01
S.render.engine='CYCLES';S.cycles.device='CPU';S.cycles.samples=spp;S.cycles.use_denoising=True;S.cycles.max_bounces=8;S.cycles.sample_clamp_indirect=4;S.cycles.transparent_max_bounces=8
S.render.resolution_x=int(1920*scale);S.render.resolution_y=int(1080*scale);S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.view_settings.exposure=.75;S.render.filepath=out;S.render.image_settings.file_format='PNG'
bpy.ops.render.render(write_still=True)
