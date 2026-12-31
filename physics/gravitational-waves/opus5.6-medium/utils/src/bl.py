import bpy,sys,math,time,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from paths import ROOT
mode=sys.argv[1]; sc=bpy.context.scene
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene
sc.render.engine='CYCLES'; cy=sc.cycles; cy.device='CPU'; cy.use_denoising=True; cy.denoiser='OPENIMAGEDENOISE'
sc.render.resolution_x=1920; sc.render.resolution_y=1080; sc.render.use_persistent_data=True
sc.view_settings.view_transform='Raw'
sc.render.image_settings.file_format='OPEN_EXR'; sc.render.image_settings.color_depth='16'
def mat(n,col=(.5,.5,.5),rough=.5,metal=0,em=None,es=0,trans=0):
    m=bpy.data.materials.new(n); m.use_nodes=True; b=[x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED'][0]
    b.inputs['Base Color'].default_value=(*col,1); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal
    if trans: b.inputs['Transmission Weight'].default_value=trans; b.inputs['IOR'].default_value=1.45
    if em: b.inputs['Emission Color'].default_value=(*em,1); b.inputs['Emission Strength'].default_value=es
    return m,b
def add(o,m): o.data.materials.append(m); return o
def cube(loc,size,m,rot=(0,0,0),bev=0):
    bpy.ops.mesh.primitive_cube_add(size=1,location=loc,rotation=rot); o=bpy.context.object; o.scale=size; add(o,m)
    if bev: md=o.modifiers.new('b','BEVEL'); md.width=bev; md.segments=3
    return o
def cyl(a,b,r,m,v=48):
    from mathutils import Vector
    a=Vector(a);b=Vector(b);d=b-a
    bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=d.length,location=(a+b)/2,vertices=v); o=bpy.context.object
    o.rotation_mode='QUATERNION'; o.rotation_quaternion=d.to_track_quat('Z','Y'); add(o,m); bpy.ops.object.shade_smooth_by_angle() if v>8 else None; return o
def light(loc,look,size,power,col):
    from mathutils import Vector
    bpy.ops.object.light_add(type='AREA',location=loc); o=bpy.context.object; o.data.size=size; o.data.energy=power; o.data.color=col
    o.rotation_mode='QUATERNION'; o.rotation_quaternion=(Vector(look)-Vector(loc)).to_track_quat('-Z','Y')
def cam(pos,look,vfov):
    from mathutils import Vector
    o=sc.camera
    if o is None:
        d=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',d); sc.collection.objects.link(o); sc.camera=o; d.sensor_fit='VERTICAL'; d.clip_end=5000
    o.data.angle=math.radians(vfov); o.location=pos; o.rotation_mode='QUATERNION'; o.rotation_quaternion=(Vector(look)-Vector(pos)).to_track_quat('-Z','Y')
def world(col,s):
    w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; b=w.node_tree.nodes['Background'] if 'Background' in w.node_tree.nodes else w.node_tree.nodes.new('ShaderNodeBackground'); b.inputs[0].default_value=(*col,1); b.inputs[1].default_value=s; return w
def go(path,spp):
    cy.samples=spp; sc.render.filepath=path; t=time.time(); bpy.ops.render.render(write_still=True); print('R',path,round(time.time()-t,1),flush=True)
if mode=='optic':
    world((.02,.03,.06),.35)
    floor,b=mat('floor',(.012,.014,.02),.22); nt=floor.node_tree
    n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=1.5; r=nt.nodes.new('ShaderNodeMapRange'); r.inputs[3].default_value=.14; r.inputs[4].default_value=.34
    nt.links.new(n.outputs[0],r.inputs[0]); nt.links.new(r.outputs[0],b.inputs['Roughness'])
    cube((0,0,-.55),(200,200,.1),floor)
    steel,_=mat('steel',(.55,.58,.62),.28,1); dark,_=mat('dark',(.10,.11,.135),.38,.5); glass,_=mat('glass',(.9,.96,1),.02,0,trans=1); coat,_=mat('coat',(.95,.72,.55),.08,1)
    Lz=1.0
    def mirror(axis):
        L0=14.; e=bpy.data.objects.new('m'+axis,None); sc.collection.objects.link(e); P=[]
        d=(1,0,0) if axis=='x' else (0,1,0)
        f=lambda u,v=0,z=0:(u,v,z) if axis=='x' else (v,u,z)
        P+= [cyl(f(0,0,Lz),f(.55,0,Lz),.95,glass,96), cyl(f(-.012,0,Lz),f(-.002,0,Lz),.93,coat,96)]
        for s in(-1,1): P+=[cyl(f(.28,s*1.15,-.5),f(.28,s*1.15,2.7),.06,steel,24), cyl(f(.28,s*.5,2.6),f(.28,s*.95,1.05),.015,steel,8)]
        P+=[cyl(f(.28,-1.25,2.65),f(.28,1.25,2.65),.07,steel,24)]
        P+=[cube(f(.28,0,-.42),(1.4,3.0,.16) if axis=='x' else (3.0,1.4,.16),dark,bev=.04)]
        for p in P: p.parent=e
        return e
    mx=mirror('x'); my=mirror('y')
    # beam splitter
    cube((0,0,Lz),(.10,1.7,1.7),glass,(0,0,math.radians(-45)),.02); cube((0,0,-.3),(1.3,1.3,.35),dark,bev=.05)
    for s in(-1,1): cyl((s*.62,s*.62,-.4),(s*.62,s*.62,1.9),.05,steel,24)
    # laser
    cube((-9.2,0,Lz),(3.4,1.1,1.1),dark,bev=.12); cyl((-7.5,0,Lz),(-7.2,0,Lz),.25,steel); cube((-9.2,0,-.05),(2.6,.7,1.1),steel,bev=.05)
    # detector
    cube((0,-6.4,Lz),(1.1,.9,1.1),dark,bev=.1); cyl((0,-5.95,Lz),(0,-5.75,Lz),.42,steel); cube((0,-6.4,-.05),(.6,.6,1.1),steel,bev=.05)
    beam,bb=mat('beam',(0,0,0),1,0,(1.0,.10,.05),1); out,ob=mat('out',(0,0,0),1,0,(1.0,.10,.05),1); eye,eb=mat('eye',(.01,.01,.01),.2,0,(1.0,.16,.07),1)
    B=[cyl((-7.2,0,Lz),(0,0,Lz),.045,beam,16)]; bx=cyl((0,0,Lz),(1,0,Lz),.045,beam,16); by=cyl((0,0,Lz),(0,1,Lz),.045,beam,16)
    cyl((0,0,Lz),(0,-5.75,Lz),.045,out,16); cyl((0,-5.74,Lz),(0,-5.72,Lz),.34,eye,48)
    light((-16,-20,15),(2,3,0),7,5200,(.55,.70,1)); light((20,-15,10),(5,4,0),6,3000,(1,.76,.5)); light((2,3,18),(3,3,0),9,700,(.6,.75,1))
    frm,_=mat('frm',(.62,.72,.85),.25,1)
    for z in(.12,1.88): cube((0,0,z),(1.78,.12,.08),frm,(0,0,math.radians(45)))
    cam((-2.6,-16.2,10.4),(3.4,3.2,0),42)
    lights=[o for o in bpy.data.objects if o.type=='LIGHT']
    def layer(k):
        for l in lights: l.hide_render=k!='base'
        sc.world.node_tree.nodes['Background'].inputs[1].default_value=.35 if k=='base' else 0
        bb.inputs['Emission Strength'].default_value=26 if k=='beam' else 0; ob.inputs['Emission Strength'].default_value=26 if k=='out' else 0; eb.inputs['Emission Strength'].default_value=9 if k=='out' else 0
    from mathutils import Vector
    lo,hi=int(sys.argv[2]),int(sys.argv[3])
    for i in range(lo,hi,2):
        h=(i-10)/10*1.2; lx=14+h; ly=14-h
        mx.location=(lx,0,0); my.location=(0,ly,0)
        for o,v in((bx,(lx,0,0)),(by,(0,ly,0))):
            o.scale=(1,1,Vector(v).length); o.location=Vector(v)/2+Vector((0,0,Lz))
        for k in(('base','beam','out') if i==10 else ('base','beam')):
            p=ROOT+f'plates/{k}_{i:02d}.exr'
            if os.path.exists(p): continue
            layer(k); go(p,28 if k=='base' else 14)
if mode=='site':
    # units: 10 m
    w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; nt=w.node_tree; bg=[n for n in nt.nodes if n.type=='BACKGROUND'][0]
    g=nt.nodes.new('ShaderNodeTexGradient'); 
    tc=nt.nodes.new('ShaderNodeTexCoord'); sp=nt.nodes.new('ShaderNodeSeparateXYZ'); rp=nt.nodes.new('ShaderNodeValToRGB'); nt.links.new(tc.outputs['Generated'],sp.inputs[0]); nt.links.new(sp.outputs[2],rp.inputs[0]); nt.links.new(rp.outputs[0],bg.inputs[0])
    e=rp.color_ramp.elements; e[0].position=0.0; e[0].color=(1.0,.42,.16,1); e[1].position=.55; e[1].color=(.012,.03,.10,1)
    for p,c in((.05,(.75,.33,.24,1)),(.14,(.22,.18,.30,1)),(.28,(.05,.08,.20,1))): x=e.new(p); x.color=c
    bg.inputs[1].default_value=.05; sc.render.film_transparent=True; sc.render.image_settings.color_mode='RGBA'
    from mathutils import Vector
    bpy.ops.object.light_add(type='SUN'); s=bpy.context.object; s.data.energy=.55; s.data.angle=.02; s.data.color=(.55,.70,1); s.rotation_mode='QUATERNION'; s.rotation_quaternion=Vector((-.80,.25,-.42)).to_track_quat('-Z','Y')
    gm,b=mat('ground',(.1,.08,.05),.95); nt=gm.node_tree
    tc=nt.nodes.new('ShaderNodeTexCoord'); mp=[]
    def noise(sc_,det=8):
        n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=sc_; n.inputs['Detail'].default_value=det; nt.links.new(tc.outputs['Object'],n.inputs['Vector']); return n
    n1=noise(.02); n2=noise(1.6,10); n3=noise(3.0,3)
    r=nt.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.36; r.color_ramp.elements[0].color=(.030,.033,.022,1); r.color_ramp.elements[1].position=.64; r.color_ramp.elements[1].color=(.135,.10,.066,1); nt.links.new(n1.outputs[0],r.inputs[0])
    r2=nt.nodes.new('ShaderNodeValToRGB'); r2.color_ramp.elements[0].position=.47; r2.color_ramp.elements[0].color=(.16,.20,.15,1); r2.color_ramp.elements[1].position=.53; r2.color_ramp.elements[1].color=(1,1,1,1); nt.links.new(n2.outputs[0],r2.inputs[0])
    vm=nt.nodes.new('ShaderNodeVectorMath'); vm.operation='MULTIPLY'; nt.links.new(r.outputs[0],vm.inputs[0]); nt.links.new(r2.outputs[0],vm.inputs[1]); nt.links.new(vm.outputs[0],b.inputs['Base Color'])
    bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.22; bp.inputs['Distance'].default_value=.4; nt.links.new(n3.outputs[0],bp.inputs['Height']); nt.links.new(bp.outputs[0],b.inputs['Normal'])
    bpy.ops.mesh.primitive_plane_add(size=6000); add(bpy.context.object,gm)
    # hills
    import numpy as np, random
    rng=np.random.default_rng(3)
    for ring,(R,hh) in enumerate(((1500,55),(2000,95))):
        vs=[];fs=[];N=400
        ph=rng.uniform(0,6.28,24)
        for i in range(N+1):
            a=math.radians(-40+170*i/N); z=sum(math.sin(a*(3+k*2.7)+ph[k])/(1+k*.55) for k in range(24))*.22+.55
            for q,zz in((0,-5),(120,max(4,z*hh)),(400,-5)): vs.append(((R+q)*math.cos(a),(R+q)*math.sin(a),zz))
        for i in range(N):
            for q in(0,1): j=i*3+q; fs.append((j,j+3,j+4,j+1))
        me=bpy.data.meshes.new('h'); me.from_pydata(vs,[],fs); o=bpy.data.objects.new('h',me); sc.collection.objects.link(o)
        hm,_=mat('hill',((.09,.075,.075),(.10,.09,.12))[ring],1); add(o,hm)
    conc,_=mat('conc',(.62,.60,.56),.75); road,_=mat('road',(.055,.053,.052),.9); wall,_=mat('wall',(.62,.66,.72),.8); roof,_=mat('roof',(.12,.17,.24),.9); win,_=mat('win',(.05,.05,.05),.2,0,(1,.66,.30),2.2)
    L=400
    for ax in(0,1):
        f=lambda u,v,z:(u,v,z) if ax==0 else (v,u,z)
        S=lambda a,b,c:(a,b,c) if ax==0 else (b,a,c)
        cyl(f(6,0,.12),f(L,0,.12),.24,conc,32)
        cube(f(L/2,1.5,.02),S(L,.7,.03),road); cube(f(L/2,.0,.012),S(L,1.6,.02),mat('grav',(.25,.21,.16),1)[0])
        for u,k in((200,.75),(400,1.0)): cube(f(u,0,.55*k),S(4.2*k,3.2*k,1.1*k),wall,bev=.05); cube(f(u,0,1.13*k),S(4.4*k,3.4*k,.10),roof)
        for u in range(20,400,20): cube(f(u,-.45,.14),S(.35,.35,.28),wall)
    cube((1.2,1.2,.75),(8.5,8.5,1.5),wall,bev=.08); cube((1.2,1.2,1.55),(8.8,8.8,.14),roof)
    cube((-6.5,-2,.45),(6,3.4,.9),wall,bev=.05); cube((-6.5,-2,.94),(6.2,3.6,.1),roof); cube((-3,-7.5,.4),(3.2,5.5,.8),wall,bev=.05); cube((-3,-7.5,.84),(3.4,5.7,.1),roof); cube((-14,-9,.3),(2.5,4,.6),wall)
    cube((-9,-12,.01),(9,6,.02),road); cube((-40,-10.5,.01),(60,.8,.022),road)
    for i in range(9): cube((-9.1+i*.62,-3.72,.5),(.38,.03,.28),win)
    for i in range(12): cube((-2.6+i*.68,-3.08,.55),(.36,.03,.3),win)
    car=[mat('c%d'%i,c,.3,.3)[0] for i,c in enumerate(((.5,.5,.52),(.08,.09,.12),(.35,.05,.04)))]
    random.seed(2)
    for i in range(22):
        if random.random()<.75: cube((-12.8+ (i%11)*.72,-10.6-(i//11)*2.4,.09),(.2,.45,.14),car[i%3],bev=.03)
    sc.render.resolution_x=2560; sc.render.resolution_y=1440
    cam((-34,-30,8),(24,20,1),36); go(ROOT+'plates/siteA.exr',24)
    cam((-58,-60,50),(6,3,0),40); go(ROOT+'plates/siteB.exr',24)
