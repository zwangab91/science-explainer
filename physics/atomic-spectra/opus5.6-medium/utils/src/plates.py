import bpy,sys,os,math,json,numpy as np
HERE=os.path.dirname(os.path.abspath(__file__))
from mathutils import Vector
import optics,spectra
A=sys.argv[1:];SC=A[0];PS=A[1];W=int(A[2]) if len(A)>2 else 1920;SPP=int(A[3]) if len(A)>3 else 96
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene
sc.render.engine='CYCLES';sc.cycles.samples=SPP;sc.cycles.use_denoising=True;sc.cycles.use_adaptive_sampling=True;sc.cycles.adaptive_threshold=.02
sc.render.resolution_x=W;sc.render.resolution_y=W*9//16;sc.render.threads_mode='FIXED';sc.render.threads=4
sc.cycles.max_bounces=10;sc.cycles.transmission_bounces=10;sc.cycles.caustics_refractive=False;sc.cycles.caustics_reflective=False;sc.cycles.sample_clamp_indirect=4
sc.view_settings.view_transform='Raw';sc.render.image_settings.file_format='OPEN_EXR';sc.render.image_settings.color_depth='16'
wd=bpy.data.worlds.new('w');sc.world=wd;wd.use_nodes=True;bg=wd.node_tree.nodes['Background'];bg.inputs[0].default_value=(.35,.5,.8,1);bg.inputs[1].default_value=0
def mat(name,col=(.5,.5,.5),rough=.5,metal=0,trans=0,ior=1.5,emit=None,es=0,coat=0):
    m=bpy.data.materials.new(name);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];I=b.inputs
    I['Base Color'].default_value=(*col,1);I['Roughness'].default_value=rough;I['Metallic'].default_value=metal;I['Transmission Weight'].default_value=trans;I['IOR'].default_value=ior;I['Coat Weight'].default_value=coat
    if emit: I['Emission Color'].default_value=(*emit,1);I['Emission Strength'].default_value=es
    return m
def wood(dark=1.):
    m=mat('wood',rough=.42);T=m.node_tree;N=T.nodes;L=T.links;b=N['Principled BSDF']
    tc=N.new('ShaderNodeTexCoord');mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(.02,.32,.32);L.new(tc.outputs['Object'],mp.inputs[0])
    n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=3;n.inputs['Detail'].default_value=9;n.inputs['Distortion'].default_value=.7;L.new(mp.outputs[0],n.inputs['Vector'])
    r=N.new('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].position=.32;e[0].color=(.03*dark,.013*dark,.006*dark,1);e[1].position=.72;e[1].color=(.15*dark,.068*dark,.03*dark,1);L.new(n.outputs[0],r.inputs[0]);L.new(r.outputs[0],b.inputs['Base Color'])
    f=N.new('ShaderNodeTexNoise');f.inputs['Scale'].default_value=16;f.inputs['Detail'].default_value=6;L.new(mp.outputs[0],f.inputs['Vector'])
    bp=N.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.12;bp.inputs['Distance'].default_value=.05;L.new(f.outputs[0],bp.inputs['Height']);L.new(bp.outputs[0],b.inputs['Normal'])
    mr=N.new('ShaderNodeMapRange');mr.inputs['To Min'].default_value=.28;mr.inputs['To Max'].default_value=.55;L.new(f.outputs[0],mr.inputs[0]);L.new(mr.outputs[0],b.inputs['Roughness']);return m
def ob(me,m,smooth=False):
    o=bpy.data.objects.new(me.name,me);sc.collection.objects.link(o);o.data.materials.append(m)
    if smooth:
        for p in me.polygons:p.use_smooth=True
    return o
def mesh(v,f,m,smooth=False): me=bpy.data.meshes.new('m');me.from_pydata([tuple(map(float,x)) for x in v],[],f);me.update();return ob(me,m,smooth)
def box(c,s,m,rz=0,bev=.0):
    bpy.ops.mesh.primitive_cube_add(size=1,location=c,rotation=(0,0,rz));o=bpy.context.object;o.scale=s;bpy.ops.object.transform_apply(scale=True,location=False,rotation=False);o.data.materials.append(m)
    if bev: b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=3
    return o
def lathe(prof,m,at=(0,0,0),n=96):# prof [(r,z)]
    v=[];f=[];P=len(prof)
    for i in range(n):
        a=2*math.pi*i/n;v+=[(at[0]+r*math.cos(a),at[1]+r*math.sin(a),at[2]+z) for r,z in prof]
    for i in range(n):
        for j in range(P-1): a=i*P+j;b=((i+1)%n)*P+j;f.append((a,b,b+1,a+1))
    o=mesh(v,f,m,True);md=o.modifiers.new('e','EDGE_SPLIT');md.split_angle=.6;return o
def area(loc,to,size,power,col=(1,1,1),sy=None):
    l=bpy.data.lights.new('a','AREA');l.size=size;l.energy=power;l.color=col
    if sy:l.shape='RECTANGLE';l.size_y=sy
    o=bpy.data.objects.new('a',l);sc.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler();return o
def cam(loc,to,lens=50,fst=0,foc=None):
    c=bpy.data.cameras.new('c');c.lens=lens;c.sensor_width=36;c.clip_end=5000;o=bpy.data.objects.new('c',c);sc.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler();sc.camera=o
    if fst: c.dof.use_dof=True;c.dof.aperture_fstop=fst;c.dof.focus_distance=(Vector(foc)-Vector(loc)).length
    json.dump(dict(loc=list(loc),to=list(to),lens=lens),open(f'plates/{SC}.json','w'))
def emat(col,s,tex=None):
    m=bpy.data.materials.new('e');m.use_nodes=True;T=m.node_tree;T.nodes.clear();e=T.nodes.new('ShaderNodeEmission');e.inputs[0].default_value=(*col,1);e.inputs[1].default_value=s;o=T.nodes.new('ShaderNodeOutputMaterial');T.links.new(e.outputs[0],o.inputs[0])
    if tex: t=T.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(tex);t.image.colorspace_settings.name='Non-Color';T.links.new(t.outputs[0],e.inputs[0])
    return m
amb=PS=='amb'
if SC=='prism':
    V,d,c=optics.setup();s=np.array([-d[1],d[0]])
    mesh([(-300,-300,0),(300,-300,0),(300,300,0),(-300,300,0)],[(0,1,2,3)],wood(.8))
    H=5.6;g=mat('glass',(1,1,1),.0,0,1,1.72);v=[(*p,.35) for p in V]+[(*p,.35+H) for p in V];o=mesh(v,[(2,1,0),(3,4,5),(0,1,4,3),(1,2,5,4),(2,0,3,5)],g);b=o.modifiers.new('b','BEVEL');b.width=.06;b.segments=2
    br=mat('brass',(.62,.42,.16),.25,1);lathe([(0,0),(3.9,0),(3.9,.22),(3.7,.32),(0,.32)],br,(0,0,0))
    # card with spectrum: centre c, along s
    wh=mat('card',(.75,.74,.71),.85);rz=math.atan2(s[1],s[0]);ct=c+d*.32;box((ct[0],ct[1],6.2),(17,.5,10.6),wh,rz,.05);box((c[0]+d[0]*1,c[1]+d[1]*1,.45),(19,3.2,.9),mat('base',(.03,.03,.035),.4),rz,.1)
    # slit plate
    bk=mat('black',(.02,.02,.022),.45);
    for sg in(-1,1): box((-24,sg*(5+.13),5.4),(.35,10,10),bk,0,.03)
    box((-24,0,.45),(3,19,.9),bk,0,.1)
    box((-24,0,1.7),(.36,.3,2.6),bk);box((-24,0,8.0),(.36,.3,4.8),bk)
    cam((-8,-36,17),(4.2,6,3.3),36,0)
    if amb:
        area((-70,50,70),(0,10,0),60,130000,(.55,.72,1));area((60,-50,50),(10,10,0),30,16000,(1,.75,.5));bg.inputs[1].default_value=.02
    else:
        # spectrum strip emitter in front of card + beams
        L=np.linspace(390,700,256);F=optics.fan(L,V,d,c);u=(F[:,3]-c)@s;k=np.argsort(u)
        us=np.linspace(u.min(),u.max(),512);col=spectra.show(np.interp(us,u[k],L[k]));im=bpy.data.images.new('s',512,4,float_buffer=True,alpha=False);px=np.ones((4,512,4),'f4');px[...,:3]=col[None];im.colorspace_settings.name='Non-Color';im.pixels.foreach_set(px.ravel());im.filepath_raw=HERE+'/cache/strip.exr';im.file_format='OPEN_EXR';im.save()
        z0,z1=2.95,4.3;q=c-d*.02;m=emat((1,1,1),7,HERE+'/cache/strip.exr');o=mesh([(*(q+s*us[0]),z0),(*(q+s*us[-1]),z0),(*(q+s*us[-1]),z1),(*(q+s*us[0]),z1)],[(0,1,2,3)],m);uv=o.data.uv_layers.new();
        for i,x in enumerate([(0,0),(1,0),(1,1),(0,1)]):uv.data[i].uv=x
elif SC=='burner':
    mesh([(-300,-300,0),(300,-300,0),(300,300,0),(-300,300,0)],[(0,1,2,3)],wood(.7))
    st=mat('steel',(.55,.55,.57),.28,1);br=mat('brass',(.6,.4,.15),.3,1);bk=mat('iron',(.03,.03,.033),.5)
    lathe([(0,0),(4.6,0),(4.6,.5),(4.2,.9),(1.5,1.6),(1.1,2.2),(0,2.2)],bk);lathe([(.75,2.2),(.75,12),(.82,12.05),(.82,12.6),(.6,12.6),(.6,3)],br);lathe([(.95,2.6),(1.05,2.7),(1.05,4.4),(.95,4.5),(.7,4.5)],st)
    bpy.ops.mesh.primitive_cylinder_add(radius=.35,depth=9,location=(5,0,2.6),rotation=(0,math.pi/2,0));bpy.context.object.data.materials.append(br)
    # small dish of salt + jar
    lathe([(0,.25),(2.2,.25),(3.1,1.1),(3.2,1.15),(3.2,1.05),(2.3,.1),(0,.1)],mat('china',(.8,.8,.78),.15,coat=1),(-11,-3,0))
    rn=np.random.default_rng(1);n=9000;r=2.6*np.sqrt(rn.random(n));a=rn.random(n)*6.283;z=.3+1.15*np.exp(-(r/1.5)**2)*rn.random(n)**.15
    vs=[];fs=[]
    for i in range(n):
        q=rn.uniform(.035,.07);R=np.linalg.qr(rn.standard_normal((3,3)))[0]*q;p=np.array([-11+r[i]*np.cos(a[i]),-3+r[i]*np.sin(a[i]),z[i]+.1]);k=len(vs)
        for X in((-1,-1,-1),(1,-1,-1),(1,1,-1),(-1,1,-1),(-1,-1,1),(1,-1,1),(1,1,1),(-1,1,1)):vs.append(p+R@np.array(X))
        fs+=[tuple(k+j for j in f) for f in((0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7))]
    mesh(vs,fs,mat('salt',(.95,.95,.95),.12,0,.25))
    cam((-4,-48,17),(-4.2,0,12.6),37,4,(0,0,13))
    mesh([(-300,60,-5),(300,60,-5),(300,60,200),(-300,60,200)],[(0,1,2,3)],mat('wall',(.05,.055,.07),.8))
    if amb: area((-50,20,60),(0,0,8),40,90000,(.5,.68,1));area((40,30,40),(0,0,10),14,40000,(1,.8,.6));area((-30,-50,40),(0,0,8),30,9000,(.6,.75,1));bg.inputs[1].default_value=.01
    else:
        o=lathe([(0,12.7),(.62,12.8),(1.25,15),(1.35,18),(1.0,21.5),(.4,24.5),(0,26)],emat((1,1,1),9));o.visible_camera=False
elif SC=='tubes':
    mesh([(-300,-300,0),(300,-300,0),(300,300,0),(-300,300,0)],[(0,1,2,3)],wood(.6))
    gl=mat('g',(1,1,1),0,0,1,1.47);bk=mat('b',(.025,.025,.028),.35,coat=.4);br=mat('brass',(.6,.4,.15),.28,1)
    for i in range(4):
        x=(i-1.5)*11
        box((x,0,.9),(7,5,1.8),bk,0,.25);box((x,2.1,11),(1.3,.9,20),bk,0,.15)
        if i<3:
            lathe([(0,1.9),(.9,2.0),(1.05,2.6),(1.05,6.2),(.9,6.9),(.42,7.5),(.36,8),(.36,15),(.42,15.5),(.9,16.1),(1.05,16.8),(1.05,20.4),(.9,21),(0,21.1)],gl,(x,0,0))
            lathe([(0,2.1),(.75,2.2),(.92,2.7),(.92,6.1),(.75,6.75),(.2,7.6),(.16,8),(.16,15),(.2,15.4),(.75,16.25),(.92,16.9),(.92,20.3),(.75,20.85),(0,20.9)],mat('air',(1,1,1),0,0,1,1/1.47),(x,0,0)) if 0 else None
            for z in(1.9,21.1): lathe([(0,-.5),(.7,-.5),(.7,.5),(0,.5)],br,(x,0,z))
            if PS==str(i): lathe([(0,3),(.55,3),(.55,6.4),(.2,7.4),(.2,15.6),(.55,16.6),(.55,20),(0,20)],emat((1,1,1),1.4),(x,0,0));lathe([(0,7.6),(.21,7.6),(.21,15.4),(0,15.4)],emat((1,1,1),9),(x,0,0))
        else:
            ir=mat('fe',(.42,.40,.39),.35,1)
            lathe([(0,1.8),(.45,1.8),(.45,9.6),(.3,10.3),(0,10.5)],ir,(x,0,0));lathe([(0,12.3),(.3,12.5),(.45,13.2),(.45,21),(0,21)],ir,(x,0,0))
            box((x,1.2,20),(.7,2.2,.7),br,0,.05)
            if PS==str(i): lathe([(0,10.4),(.22,10.6),(.5,11.4),(.22,12.2),(0,12.4)],emat((1,1,1),26),(x,0,0))
    cam((0,-58,13),(0,0,10.6),46,0)
    if amb: mesh([(-300,60,-5),(300,60,-5),(300,60,200),(-300,60,200)],[(0,1,2,3)],mat('wall',(.05,.055,.07),.8));area((-50,-30,60),(0,0,8),40,70000,(.5,.68,1));area((50,40,40),(0,0,10),20,60000,(.75,.85,1));bg.inputs[1].default_value=.012
elif SC=='marbles':
    # 40 x 25 = 1000 marbles : 921 H, 78 He, 1 everything else (photospheric number fractions)
    mesh([(-300,-300,-1),(300,-300,-1),(300,300,-1),(-300,300,-1)],[(0,1,2,3)],mat('slate',(.012,.014,.02),.35))
    rn=np.random.default_rng(5);ix=rn.permutation(1000);one=12*40+27;ix=ix[ix!=one];he=set(ix[:78])
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48,ring_count=24,radius=.94);S=bpy.context.object
    for p in S.data.polygons:p.use_smooth=True
    ms=dict(H=mat('H',(.34,.60,.95),.10,coat=1),He=mat('He',(1,.55,.06),.10,coat=1),Z=mat('Z',(1,.03,.02),.12,0,0,1.5,emit=(1,.02,.01),es=.5,coat=1));me={}
    for k,m in ms.items(): q=S.data.copy();q.materials.clear();q.materials.append(m);me[k]=q
    bpy.data.objects.remove(S)
    for i in range(1000):
        k='Z' if i==one else 'He' if i in he else 'H';o=bpy.data.objects.new('s',me[k]);sc.collection.objects.link(o);o.location=((i%40-19.5)*2,(i//40-12)*2,0)
    cam((0,-52,80),(0,-2.4,0),35.5)
    area((-70,-10,90),(0,0,0),50,90000,(1,.95,.88));area((60,-20,50),(0,0,0),30,26000,(.6,.75,1));bg.inputs[1].default_value=.12
sc.render.filepath=f'{HERE}/plates/{SC}_{PS}.exr';bpy.ops.render.render(write_still=True)
