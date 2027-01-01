# two glass boxes of sand. units: metres. args: out level flash W H spp [th]
import bpy,math,sys,random
from mathutils import Vector,noise
out,lev,mode,W,H,spp=sys.argv[1],float(sys.argv[2]),sys.argv[3],int(sys.argv[4]),int(sys.argv[5]),int(sys.argv[6]);TH=int(sys.argv[7]) if len(sys.argv)>7 else 4
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene
S.render.engine='CYCLES';c=S.cycles;c.device='CPU';c.samples=spp;c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.max_bounces=12;c.transmission_bounces=12;c.glossy_bounces=6;c.diffuse_bounces=3;c.caustics_refractive=False;c.caustics_reflective=False;c.sample_clamp_indirect=4;c.use_adaptive_sampling=True;c.adaptive_threshold=.04
S.render.resolution_x=W;S.render.resolution_y=H;S.render.threads_mode='FIXED';S.render.threads=TH;S.render.image_settings.file_format='OPEN_EXR';S.render.image_settings.color_depth='16'
def mat(n): m=bpy.data.materials.new(n);m.use_nodes=True;return m,m.node_tree.nodes,m.node_tree.links,m.node_tree.nodes['Principled BSDF']
def obj(name,v,f,m,smooth=False):
    me=bpy.data.meshes.new(name);me.from_pydata(v,[],f);me.update();o=bpy.data.objects.new(name,me);S.collection.objects.link(o);me.materials.append(m)
    for p in me.polygons:p.use_smooth=smooth
    return o
A=.478;T=.008;HT=.53;GAP=.62   # inside side, glass thickness, wall height, centre offset
gm,N,K,b=mat('glass');b.inputs['Roughness'].default_value=0;b.inputs['IOR'].default_value=1.5;b.inputs['Transmission Weight'].default_value=1;b.inputs['Base Color'].default_value=(.95,.99,.98,1)
# let light through glass shadows
lp=N.new('ShaderNodeLightPath');tr=N.new('ShaderNodeBsdfTransparent');tr.inputs[0].default_value=(.93,.97,.96,1);mx=N.new('ShaderNodeMixShader');ou=N['Material Output'];K.new(lp.outputs['Is Shadow Ray'],mx.inputs[0]);K.new(b.outputs[0],mx.inputs[1]);K.new(tr.outputs[0],mx.inputs[2]);K.new(mx.outputs[0],ou.inputs[0])
def tub(x):
    o=A/2+T;i=A/2;z0=.0;zi=T;zt=HT
    v=[(x+sx*o,sy*o,z0) for sx,sy in((-1,-1),(1,-1),(1,1),(-1,1))]+[(x+sx*o,sy*o,zt) for sx,sy in((-1,-1),(1,-1),(1,1),(-1,1))]+[(x+sx*i,sy*i,zt) for sx,sy in((-1,-1),(1,-1),(1,1),(-1,1))]+[(x+sx*i,sy*i,zi) for sx,sy in((-1,-1),(1,-1),(1,1),(-1,1))]
    f=[(3,2,1,0)]+[(k,(k+1)%4,4+(k+1)%4,4+k) for k in range(4)]+[(4+k,4+(k+1)%4,8+(k+1)%4,8+k) for k in range(4)]+[(8+k,8+(k+1)%4,12+(k+1)%4,12+k) for k in range(4)]+[(12,13,14,15)]
    q=obj('tub',v,f,gm);bv=q.modifiers.new('b','BEVEL');bv.width=.0018;bv.segments=2;return q
def sandmat(n,c0,c1,c2):
    m,N,K,b=mat(n);tc=N.new('ShaderNodeTexCoord');w=N.new('ShaderNodeTexWhiteNoise');sc=N.new('ShaderNodeVectorMath');sc.operation='SCALE';sc.inputs[3].default_value=900;fl=N.new('ShaderNodeVectorMath');fl.operation='FLOOR'
    K.new(tc.outputs['Object'],sc.inputs[0]);K.new(sc.outputs[0],fl.inputs[0]);K.new(fl.outputs[0],w.inputs[0])
    cr=N.new('ShaderNodeValToRGB');e=cr.color_ramp.elements;e[0].color=(*c0,1);e[1].color=(*c2,1);q=e.new(.55);q.color=(*c1,1);K.new(w.outputs['Value'],cr.inputs[0])
    ns=N.new('ShaderNodeTexNoise');ns.inputs['Scale'].default_value=7;ns.inputs['Detail'].default_value=5;mp=N.new('ShaderNodeMapRange');mp.inputs[3].default_value=.72;mp.inputs[4].default_value=1.2;K.new(tc.outputs['Object'],ns.inputs['Vector']);K.new(ns.outputs[0],mp.inputs[0])
    mu=N.new('ShaderNodeVectorMath');mu.operation='SCALE';K.new(cr.outputs[0],mu.inputs[0]);K.new(mp.outputs[0],mu.inputs[3]);K.new(mu.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.75
    bp=N.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.5;bp.inputs['Distance'].default_value=.0012;K.new(w.outputs['Value'],bp.inputs['Height']);K.new(bp.outputs[0],b.inputs['Normal']);return m
MG=sandmat('g',(.50,.25,.06),(.86,.52,.16),(1.,.80,.42));MB=sandmat('b',(.02,.07,.26),(.06,.20,.62),(.35,.60,1.))
def sand(x,m,sd):
    if lev<=.001:return
    n=90;h=lev*A;e=.0004;v=[];f=[];a=A/2-e
    for j in range(n+1):
        for i in range(n+1):
            X=-a+2*a*i/n;Y=-a+2*a*j/n;z=(noise.noise(Vector((X*5+sd,Y*5,lev*3)))*.012+noise.noise(Vector((X*16+sd,Y*16,lev*6)))*.004)*min(1,h/.03)
            v.append((x+X,Y,max(T+.0006,T+h+z)))
    f=[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(n) for i in range(n)]
    rim=[i for i in range(n+1)]+[(j)*(n+1)+n for j in range(1,n+1)]+[n*(n+1)+i for i in range(n-1,-1,-1)]+[j*(n+1) for j in range(n-1,0,-1)]
    k0=len(v)
    for r in rim: v.append((v[r][0],v[r][1],T+.0003))
    L=len(rim);f+=[(k0+q,k0+(q+1)%L,rim[(q+1)%L],rim[q]) for q in range(L)];f.append(tuple(k0+q for q in range(L))[::-1])
    obj('sand',v,f,m)
for x,m,sd in((-GAP/2-.02,MG,0),(GAP/2+.02,MB,9)): tub(x);sand(x,m,sd)
# table: dark walnut
tm,N,K,b=mat('wood');co=N.new('ShaderNodeTexCoord');mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1.2,14,3);ns=N.new('ShaderNodeTexNoise');ns.inputs['Scale'].default_value=2.5;ns.inputs['Detail'].default_value=9;ns.inputs['Distortion'].default_value=1.2
cr=N.new('ShaderNodeValToRGB');cr.color_ramp.elements[0].position=.32;cr.color_ramp.elements[0].color=(.020,.010,.006,1);cr.color_ramp.elements[1].position=.72;cr.color_ramp.elements[1].color=(.12,.060,.030,1)
K.new(co.outputs['Object'],mp.inputs[0]);K.new(mp.outputs[0],ns.inputs['Vector']);K.new(ns.outputs[0],cr.inputs[0]);K.new(cr.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.3
bp=N.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.1;bp.inputs['Distance'].default_value=.002;K.new(ns.outputs[0],bp.inputs['Height']);K.new(bp.outputs[0],b.inputs['Normal'])
obj('table',[(-4,-1.4,0),(4,-1.4,0),(4,1.1,0),(-4,1.1,0)],[(0,1,2,3)],tm)
wm,N,K,b=mat('wall');b.inputs['Base Color'].default_value=(.10,.11,.14,1);b.inputs['Roughness'].default_value=.9
obj('wall',[(-9,3.2,-3),(9,3.2,-3),(9,3.2,6),(-9,3.2,6)],[(0,1,2,3)],wm)
def area(loc,tgt,sx,sy,col,p):
    l=bpy.data.lights.new('a','AREA');l.shape='RECTANGLE';l.size=sx;l.size_y=sy;l.color=col;l.energy=p;o=bpy.data.objects.new('a',l);S.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler();o.visible_camera=False;return o
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;bg=w.node_tree.nodes['Background']
if mode=='base':
    area((-2.2,-.9,2.0),(0,0,.25),1.0,1.4,(1,.86,.70),62);area((2.4,.9,1.7),(0,0,.25),.8,1.4,(.62,.78,1),42);area((0,1.6,2.6),(0,3.2,.7),2.4,.5,(.45,.6,1),16);bg.inputs[0].default_value=(.012,.015,.024,1)
else:
    bg.inputs[0].default_value=(0,0,0,1);l=bpy.data.lights.new('p','POINT');l.energy=30;l.color=(.86,.92,1);l.shadow_soft_size=.05;o=bpy.data.objects.new('p',l);S.collection.objects.link(o);o.location=(0,-.02,.76);o.visible_camera=False
cam=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',cam);S.collection.objects.link(co);S.camera=co;cam.sensor_width=36
P=(0,-2.75,1.02);G=(0,0,.44);cam.lens=44;co.location=P;d=Vector(G)-Vector(P);co.rotation_euler=d.to_track_quat('-Z','Y').to_euler();cam.dof.use_dof=True;cam.dof.focus_distance=d.length-.2;cam.dof.aperture_fstop=2.2
S.render.filepath=out;bpy.ops.render.render(write_still=True)
