import bpy,sys,math,random,mathutils as mu
from mathutils import noise
A=sys.argv[1:];W=int(A[0]);SP=int(A[1]);out=A[2];fr=[int(x) for x in A[3:]] # frame index 0..NF-1 -> scale 1..2
NF=96;sc_=0
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;sc.render.engine='CYCLES';sc.cycles.samples=SP;sc.cycles.use_denoising=True;sc.cycles.device='CPU';sc.cycles.max_bounces=5
sc.render.resolution_x=W;sc.render.resolution_y=W*9//16;sc.render.use_persistent_data=True;sc.render.threads_mode='FIXED';sc.render.threads=int(__import__('os').environ.get('TH','4'))
sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';sc.render.image_settings.file_format='JPEG';sc.render.image_settings.quality=96
def mat(n): m=bpy.data.materials.new(n);m.use_nodes=True;return m,m.node_tree.nodes,m.node_tree.links,m.node_tree.nodes['Principled BSDF']
def N(ns,t,**k):
    n=ns.new(t)
    for a,b in k.items(): setattr(n,a,b)
    return n
# loaf outline (unit scale, inches): width 6.4, height 3.7; cut face at y=0, body goes back to y=5
def prof(th): # rounded loaf cross-section
    c,s=math.cos(th),math.sin(th);w=3.05;h=1.75
    x=w*math.copysign(abs(c)**.62,c);z=h*math.copysign(abs(s)**(.80 if s>0 else .42),s)
    if s>0: z*=1.0+.10*math.cos(x/w*1.4)
    return x,z
Ht=1.75
def build():
    vs=[];fs=[];nt=160;ny=46
    for j in range(ny):
        y=5.0*j/(ny-1);k=1 if y<3.6 else math.sqrt(max(.02,1-((y-3.6)/1.45)**2))
        for i in range(nt):
            x,z=prof(2*math.pi*i/nt);p=mu.Vector((x*k,y,z*k if z>0 else z));n=noise.fractal(p*.55,1,2,3)*.11;L=math.hypot(p.x,p.z)
            vs.append((p.x*(1+n/L),p.y,p.z*(1+n/L) if z>0 else p.z))
    for j in range(ny-1):
        for i in range(nt): a=j*nt+i;b=j*nt+(i+1)%nt;fs.append((a,b,b+nt,a+nt))
    me=bpy.data.meshes.new('crust');me.from_pydata(vs,[],fs);me.shade_smooth();cr=bpy.data.objects.new('crust',me);sc.collection.objects.link(cr)
    # cut face: grid clipped to outline
    import bmesh
    bm=bmesh.new();ring=[bm.verts.new(vs[i]) for i in range(nt)];bm.faces.new(ring);me2=bpy.data.meshes.new('face');bm.to_mesh(me2);bm.free();fa=bpy.data.objects.new('face',me2);sc.collection.objects.link(fa)
    # finer grid for displacement: use bump only
    return cr,fa,[vs[i] for i in range(nt)]
cr,fa,RING=build()
# crust material
m,ns,ln,b=mat('crust');tc=N(ns,'ShaderNodeTexCoord');nz=N(ns,'ShaderNodeTexNoise');nz.inputs['Scale'].default_value=1.6;nz.inputs['Detail'].default_value=9;ra=N(ns,'ShaderNodeValToRGB');ra.color_ramp.elements[0].position=.3;ra.color_ramp.elements[0].color=(.12,.035,.010,1);ra.color_ramp.elements[1].position=.75;ra.color_ramp.elements[1].color=(.42,.17,.045,1)
bu=N(ns,'ShaderNodeBump');bu.inputs['Strength'].default_value=.35;n2=N(ns,'ShaderNodeTexNoise');n2.inputs['Scale'].default_value=9;n2.inputs['Detail'].default_value=8
ln.new(tc.outputs['Object'],nz.inputs['Vector']);ln.new(tc.outputs['Object'],n2.inputs['Vector']);ln.new(nz.outputs['Fac'],ra.inputs['Fac']);ln.new(ra.outputs['Color'],b.inputs['Base Color']);ln.new(n2.outputs['Fac'],bu.inputs['Height']);ln.new(bu.outputs['Normal'],b.inputs['Normal']);b.inputs['Roughness'].default_value=.42;b.inputs['Coat Weight'].default_value=.15;cr.data.materials.append(m)
# crumb material: open pores from two voronoi scales, warm at the rim
m,ns,ln,b=mat('crumb');tc=N(ns,'ShaderNodeTexCoord');wn=N(ns,'ShaderNodeTexNoise');wn.inputs['Scale'].default_value=2.2;wn.inputs['Detail'].default_value=4
mx=N(ns,'ShaderNodeVectorMath',operation='MULTIPLY_ADD');mx.inputs[1].default_value=(.30,.30,.30);ln.new(wn.outputs['Color'],mx.inputs[0]);ln.new(tc.outputs['Object'],mx.inputs[2]);ln.new(tc.outputs['Object'],wn.inputs['Vector'])
def pores(sc_,lo,hi):
    v=N(ns,'ShaderNodeTexVoronoi');v.inputs['Scale'].default_value=sc_;v.inputs['Randomness'].default_value=1;ln.new(mx.outputs[0],v.inputs['Vector'])
    r=N(ns,'ShaderNodeMapRange',interpolation_type='SMOOTHSTEP');r.inputs['From Min'].default_value=lo;r.inputs['From Max'].default_value=hi;ln.new(v.outputs['Distance'],r.inputs['Value']);return r.outputs[0]
def mul(a,b_):
    q=N(ns,'ShaderNodeMath',operation='MULTIPLY');ln.new(a,q.inputs[0]);ln.new(b_,q.inputs[1]);return q.outputs[0]
p1=pores(3.1,.14,.44);p2=pores(7.5,.10,.42);p3=pores(17,.05,.40);H=mul(p1,mul(p2,p3))
g=N(ns,'ShaderNodeValToRGB');g.color_ramp.elements[0].color=(.40,.205,.085,1);g.color_ramp.elements[1].color=(.80,.57,.33,1);g.color_ramp.elements[1].position=.62;ln.new(H,g.inputs['Fac'])
# rim darkening by vertex distance: use superellipse radius in object space
se=N(ns,'ShaderNodeSeparateXYZ');ln.new(tc.outputs['Object'],se.inputs[0])
def pw(o,d,e):
    q=N(ns,'ShaderNodeMath',operation='ABSOLUTE');ln.new(o,q.inputs[0]);r=N(ns,'ShaderNodeMath',operation='DIVIDE');ln.new(q.outputs[0],r.inputs[0]);r.inputs[1].default_value=d;s=N(ns,'ShaderNodeMath',operation='POWER');ln.new(r.outputs[0],s.inputs[0]);s.inputs[1].default_value=e;return s.outputs[0]
ad=N(ns,'ShaderNodeMath',operation='ADD');ln.new(pw(se.outputs['X'],3.06,3.2),ad.inputs[0]);ln.new(pw(se.outputs['Z'],1.86,3.0),ad.inputs[1])
rr=N(ns,'ShaderNodeMapRange',interpolation_type='SMOOTHSTEP');rr.inputs['From Min'].default_value=.70;rr.inputs['From Max'].default_value=1.02;ln.new(ad.outputs[0],rr.inputs['Value'])
mi=N(ns,'ShaderNodeMix',data_type='RGBA');ln.new(rr.outputs[0],mi.inputs[0]);ln.new(g.outputs['Color'],mi.inputs[6]);mi.inputs[7].default_value=(.30,.105,.028,1);ln.new(mi.outputs[2],b.inputs['Base Color'])
bu=N(ns,'ShaderNodeBump');bu.inputs['Strength'].default_value=.55;bu.inputs['Distance'].default_value=.07;ln.new(H,bu.inputs['Height']);ln.new(bu.outputs['Normal'],b.inputs['Normal']);b.inputs['Roughness'].default_value=.85;b.inputs['Subsurface Weight'].default_value=.0;fa.data.materials.append(m)
# raisins: wrinkled, never change size
m,ns,ln,b=mat('raisin');tc=N(ns,'ShaderNodeTexCoord');nz=N(ns,'ShaderNodeTexNoise');nz.inputs['Scale'].default_value=9;nz.inputs['Detail'].default_value=5;ln.new(tc.outputs['Object'],nz.inputs['Vector']);ra=N(ns,'ShaderNodeValToRGB');ra.color_ramp.elements[0].color=(.010,.003,.004,1);ra.color_ramp.elements[1].color=(.095,.026,.014,1);ln.new(nz.outputs['Fac'],ra.inputs['Fac']);ln.new(ra.outputs['Color'],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.36;b.inputs['Coat Weight'].default_value=.35;b.inputs['Coat Roughness'].default_value=.25;rm=m
def raisin(seed):
    me=bpy.data.meshes.new('r');import bmesh;bm=bmesh.new();bmesh.ops.create_icosphere(bm,subdivisions=5,radius=1);o=mu.Vector((seed*3.1,seed*1.7,0))
    for v in bm.verts:
        p=v.co.copy();w=abs(noise.noise(p*2.1+o))*.42+abs(noise.noise(p*4.6+o))*.20;v.co=mu.Vector((p.x*.27,p.y*.20,p.z*.19))*(.86+w)
    bm.to_mesh(me);bm.free();me.shade_smooth();me.materials.append(rm);ob=bpy.data.objects.new('r',me);sc.collection.objects.link(ob);return ob
random.seed(5);Z0=.05
row=[(-1.5+i,Z0) for i in range(4)];oth=[]
while len(oth)<15:
    x=random.uniform(-2.7,2.7);z=random.uniform(-1.45,1.6)
    if abs(x/3.05)**2.6+abs(z/1.75)**2.6>.60: continue
    if any((x-a)**2+((z-c)*1.0)**2<.62**2 for a,c in oth) or any((x-a)**2+(z-c)**2<.80**2 for a,c in row): continue
    oth.append((x,z))
RS=[]
for i,(x,z) in enumerate(row+oth):
    o=raisin(i+1);o.rotation_euler=(random.uniform(-.4,.4),random.uniform(-.6,.6) if i>3 else random.uniform(-.25,.25),random.uniform(-.3,.3));RS.append((o,x,z))
# board, table, light
bpy.ops.mesh.primitive_cube_add(size=1);bd=bpy.context.object;bd.dimensions=(19,13,.7);bd.location=(0,3.2,-.35);bpy.ops.object.modifier_add(type='BEVEL');bd.modifiers[0].width=.12;bd.modifiers[0].segments=4
m,ns,ln,b=mat('wood');tc=N(ns,'ShaderNodeTexCoord');mp=N(ns,'ShaderNodeMapping');mp.inputs['Scale'].default_value=(.35,5,5);ln.new(tc.outputs['Object'],mp.inputs[0]);nz=N(ns,'ShaderNodeTexNoise');nz.inputs['Scale'].default_value=1.7;nz.inputs['Detail'].default_value=10;nz.inputs['Distortion'].default_value=.6;ln.new(mp.outputs[0],nz.inputs['Vector']);ra=N(ns,'ShaderNodeValToRGB');ra.color_ramp.elements[0].position=.32;ra.color_ramp.elements[0].color=(.075,.030,.012,1);ra.color_ramp.elements[1].position=.7;ra.color_ramp.elements[1].color=(.27,.125,.05,1);ln.new(nz.outputs['Fac'],ra.inputs['Fac']);ln.new(ra.outputs['Color'],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.45;bd.data.materials.append(m)
bpy.ops.mesh.primitive_plane_add(size=120);tb=bpy.context.object;tb.location=(0,0,-.72);m,ns,ln,b=mat('table');b.inputs['Base Color'].default_value=(.018,.022,.030,1);b.inputs['Roughness'].default_value=.5;tb.data.materials.append(m)
bpy.ops.mesh.primitive_plane_add(size=1,location=(0,17,9),rotation=(math.pi/2,0,0));bk=bpy.context.object;bk.scale=(48,27,1);m,ns,ln,b=mat('bk');e=N(ns,'ShaderNodeEmission');t_=N(ns,'ShaderNodeTexImage');t_.image=bpy.data.images.load(__import__('os').path.abspath('loaf/bg.png'));e.inputs[1].default_value=.9;ln.new(t_.outputs[0],e.inputs[0]);ln.new(e.outputs[0],ns['Material Output'].inputs[0]);bk.data.materials.append(m)
def area(loc,tgt,size,e,col):
    l=bpy.data.lights.new('a','AREA');l.size=size;l.energy=e;l.color=col;o=bpy.data.objects.new('a',l);o.location=loc;o.rotation_euler=(mu.Vector(tgt)-mu.Vector(loc)).to_track_quat('-Z','Y').to_euler();sc.collection.objects.link(o)
area((-13,-12,12),(0,0,2.5),4.5,3300,(1.,.80,.58));area((14,9,10),(0,2,3),6,1500,(.55,.70,1.));area((2,-20,7),(0,0,3),10,420,(1.,.9,.8))
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.012,.016,.028,1);w.node_tree.nodes['Background'].inputs[1].default_value=1
cd=bpy.data.cameras.new('c');cam=bpy.data.objects.new('c',cd);sc.collection.objects.link(cam);sc.camera=cam;cd.sensor_width=36;cd.lens=54.6
# straight-on camera with vertical shift so that the cut face stays undistorted: 1 inch = const px
cam.location=(0,-26,5.2);cam.rotation_euler=(math.pi/2,0,0);cd.shift_y=-.0758
D=26;print('PXPERIN',W*54.6/36/D)
import numpy as _np;_np.save('loaf/ring.npy',_np.array([(p[0],p[2]) for p in RING]))
CL=__import__('os').environ.get('CL')
for f in fr:
    u=f/(NF-1);s=1+u*u*(3-2*u) if NF>1 else 1
    for o in(cr,fa): o.scale=(s,s,s);o.location=(0,0,Ht*s*1.0)
    fa.location.y=-.001
    for o,x,z in RS: o.location=(x*s,.05,Ht*s+z*s)
    if CL: cam.location=(-.5*s,-26,Ht*s+.05*s);cd.shift_y=0;cd.lens=54.6*3.4;sc.render.resolution_x=860;sc.render.resolution_y=680;cd.lens=54.6*3.4*1920/860
    sc.render.filepath=f'{out}{f:03d}.jpg';bpy.ops.render.render(write_still=True)
