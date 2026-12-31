import bpy,sys,math,random,numpy as np
from mathutils import Vector,noise
which=sys.argv[1];prev=len(sys.argv)>2 and sys.argv[2]=='p'
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;S.render.engine='CYCLES';S.cycles.device='CPU'
S.cycles.samples=24 if prev else (36 if which=='tpc' else 80);S.cycles.use_denoising=True;S.render.resolution_x,S.render.resolution_y=(960,540) if prev else (2112,1188)
S.view_settings.view_transform='AgX';W_=bpy.data.worlds.new('w');S.world=W_;W_.use_nodes=True
def mat(n,col,rough=.5,metal=0,**k):
    m=bpy.data.materials.new(n);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*col,1);b.inputs['Roughness'].default_value=rough;b.inputs['Metallic'].default_value=metal
    for a,v in k.items(): b.inputs[a.replace('_',' ')].default_value=v
    return m,b
def area(loc,rot,size,e,col=(1,1,1)):
    l=bpy.data.lights.new('a','AREA');l.energy=e;l.size=size;l.color=col;o=bpy.data.objects.new('a',l);o.location=loc;o.rotation_euler=rot;S.collection.objects.link(o);return o
def look(o,t): o.rotation_euler=(Vector(t)-o.location).to_track_quat('-Z','Y').to_euler()
def cam(loc,t,lens,fs=None,fd=None):
    c=bpy.data.cameras.new('c');c.lens=lens;o=bpy.data.objects.new('c',c);o.location=loc;S.collection.objects.link(o);look(o,t);S.camera=o
    if fs: c.dof.use_dof=True;c.dof.aperture_fstop=fs;c.dof.focus_distance=fd
def mesh(n,v,f,m,smooth=True):
    d=bpy.data.meshes.new(n);d.from_pydata(v,[],f);d.materials.append(m);o=bpy.data.objects.new(n,d);S.collection.objects.link(o)
    if smooth: d.polygons.foreach_set('use_smooth',[True]*len(d.polygons))
    return o
def ren(p): S.render.filepath=f'plates/{p}{"_p" if prev else ""}.png';bpy.ops.render.render(write_still=True)
if which=='tpc':
    W_.node_tree.nodes['Background'].inputs[1].default_value=0
    R,Hh=.73,1.46;pt,_=mat('ptfe',(.86,.87,.9),.22);cu,_=mat('ti',(.55,.52,.48),.3,1);gl,_=mat('cath',(.20,.085,.045),.06,.75,Coat_Weight=1.);dk,_=mat('dk',(.02,.02,.025),.4)
    n=160;v=[];f=[];zs=[];z=0
    while z<Hh: zs+=[(z,R),(z+.021,R),(z+.0215,R+.004),(z+.0245,R+.004)];z+=.025
    for z,r in zs:
        for i in range(n): a=2*math.pi*i/n;v.append((r*math.cos(a),r*math.sin(a),z))
    for j in range(len(zs)-1):
        for i in range(n): f.append((j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i))
    mesh('wall',v,f,pt,False)
    for z,sg in((Hh,1),(0,-1)):
        bpy.ops.mesh.primitive_cylinder_add(radius=R+.02,depth=.01,location=(0,0,z+sg*.012),vertices=128);bpy.context.object.data.materials.append(pt)
        p=.0812
        for a in range(-10,11):
            for b in range(-10,11):
                x=p*(a+b/2);y=p*b*math.sqrt(3)/2
                if math.hypot(x,y)>R-.035: continue
                bpy.ops.mesh.primitive_torus_add(major_radius=.0345,minor_radius=.0034,location=(x,y,z),major_segments=40,minor_segments=8);bpy.context.object.data.materials.append(cu)
                bpy.ops.mesh.primitive_uv_sphere_add(radius=.0335,location=(x,y,z+sg*.003),segments=32,ring_count=12);o=bpy.context.object;o.scale=(1,1,.16);o.data.materials.append(gl);bpy.ops.object.shade_smooth()
    # grid wires near the top
    for k in range(-28,29):
        x=k*.025;h=math.sqrt(max(R*R-x*x,0));bpy.ops.mesh.primitive_cylinder_add(radius=.0004,depth=2*h,location=(x,0,Hh-.05),rotation=(math.pi/2,0,0),vertices=6);bpy.context.object.data.materials.append(cu)
    cam((.18,-.60,.16),(-.02,.12,1.30),16)
    L=[]
    l=bpy.data.lights.new('p','POINT');l.energy=5;l.shadow_soft_size=.25;l.color=(.35,.5,1.);o=bpy.data.objects.new('p',l);o.location=(0,-.3,.5);S.collection.objects.link(o)
    ren('tpc_a')
    l.energy=9;l.shadow_soft_size=.012;l.color=(.45,.42,1.);o.location=(-.10,.26,.86);ren('tpc_b')
else:
    b=W_.node_tree.nodes['Background'];b.inputs[0].default_value=(.35,.45,.6,1);b.inputs[1].default_value=.12
    # table
    tm,bs=mat('wood',(.2,.1,.05),.42);nt=tm.node_tree;tc=nt.nodes.new('ShaderNodeTexCoord');mp=nt.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1.2,14,1);nz=nt.nodes.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=3;nz.inputs['Detail'].default_value=8;nz.inputs['Distortion'].default_value=1.2;cr=nt.nodes.new('ShaderNodeValToRGB');cr.color_ramp.elements[0].color=(.055,.024,.011,1);cr.color_ramp.elements[1].color=(.24,.125,.058,1);cr.color_ramp.elements[0].position=.32;cr.color_ramp.elements[1].position=.7;bp=nt.nodes.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.12
    for a,c in((tc.outputs['Object'],mp.inputs[0]),(mp.outputs[0],nz.inputs[0]),(nz.outputs[0],cr.inputs[0]),(cr.outputs[0],bs.inputs['Base Color']),(nz.outputs[0],bp.inputs['Height']),(bp.outputs[0],bs.inputs['Normal'])): nt.links.new(a,c)
    mesh('table',[(-3,-1.2,0),(3,-1.2,0),(3,1.3,0),(-3,1.3,0)],[(0,1,2,3)],tm)
    wl,_=mat('wall',(.10,.13,.15),.9);mesh('bw',[(-6,3,-2),(6,3,-2),(6,3,4),(-6,3,4)],[(0,1,2,3)],wl)
    # paper bag 10.5 x 6.5 x 17 cm (units dm*? use metres*5)
    k=5;w,dp,h=.105*k,.068*k,.165*k;pp,_=mat('paper',(.88,.86,.80),.62,0,Subsurface_Weight=.05)
    nu,nv=240,150;v=[];f=[]
    def ring(u): # rounded rectangle param
        a=2*math.pi*u;c,s=math.cos(a),math.sin(a);e=.20;return math.copysign(abs(c)**e,c)*.5,math.copysign(abs(s)**e,s)*.5
    for j in range(nv+1):
        t=j/nv;zz=t*h*1.0;pin=1-(max(0,(t-.80)/.20))**1.1*.93;bul=1+.045*math.sin(math.pi*min(t/.85,1))
        for i in range(nu):
            x,y=ring(i/nu);X=x*w*bul*(1+.03*max(0,(t-.8)/.2));Y=y*dp*bul*pin
            q=Vector((X*7,Y*7,zz*7));cr_=(noise.ridged_multi_fractal(q*.55,1.,2.1,4,.9,2.)-1.)*.0042*(1+2.0*max(0,t-.7)/.3);nr=Vector((x,y,0)).normalized();v.append((X+nr.x*cr_,Y+nr.y*cr_*pin,zz))
    for j in range(nv):
        for i in range(nu): f.append((j*nu+i,j*nu+(i+1)%nu,(j+1)*nu+(i+1)%nu,(j+1)*nu+i))
    bag=mesh('bag',v,f,pp);bag.rotation_euler[2]=math.radians(-14)
    # folded top: rolled strip
    v=[];f=[];
    for i in range(61):
        X=(i/60-.5)*w*1.05
        for j in range(17):
            a=j/16*2*math.pi;ex=.012+.001*math.sin(i*.9);v.append((X,-.006+math.cos(a)*.017+noise.noise((X*9,0,1))*.003,h+.008+math.sin(a)*ex*1.9+noise.noise((X*7,3,1))*.004))
    for i in range(60):
        for j in range(16): f.append((i*17+j,i*17+j+1,(i+1)*17+j+1,(i+1)*17+j))
    ro=mesh('roll',v,f,pp);ro.rotation_euler[2]=math.radians(-14)
    # blue band + text on front, following the bulge
    bl,_=mat('blue',(.03,.10,.32),.5);Z=bag.rotation_euler.to_matrix()
    def deco(txt,z,size,m,yo=0,fn=None):
        c=bpy.data.curves.new('t','FONT');c.body=txt;c.size=size;c.align_x='CENTER';c.align_y='CENTER';c.materials.append(m)
        c.font=bpy.data.fonts.load('fonts/'+fn);o=bpy.data.objects.new('t',c);S.collection.objects.link(o);bpy.context.view_layer.objects.active=o;o.select_set(True);bpy.ops.object.convert(target='MESH')
        o.location=Z@Vector((0,-dp*.5*1.2-.02,z));o.rotation_euler=(math.pi/2,0,math.radians(-14));bpy.ops.object.modifier_add(type='REMESH') if 0 else None
        o.select_set(False);md=o.modifiers.new('s','SHRINKWRAP');md.target=bag;md.offset=.0015;md.wrap_method='PROJECT';md.use_project_z=True;md.use_negative_direction=True;md.use_positive_direction=False;return o
    wh,_=mat('w',(.93,.92,.88),.55)
    # band as grid
    n=60;v=[((i/n-.5)*w*.94,(j/20-.5)*.24,0) for j in range(21) for i in range(n+1)];f=[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(20) for i in range(n)]
    bo=mesh('band',v,f,bl);bo.location=Z@Vector((0,-dp*.5*1.2-.02,h*.50));bo.rotation_euler=(math.pi/2,0,math.radians(-14));md=bo.modifiers.new('s','SHRINKWRAP');md.target=bag;md.offset=.0008;md.wrap_method='PROJECT';md.use_project_z=True;md.use_negative_direction=True;md.use_positive_direction=False
    deco('SUGAR',h*.52,.135,wh,fn='inter-latin-600-normal.ttf');deco('1 kg',h*.21,.07,bl,fn='inter-latin-600-normal.ttf')
    # spilled sugar + heap
    su,_=mat('sug',(.95,.95,.96),.18,0,Transmission_Weight=.35);random.seed(2);v=[];f=[]
    for i in range(15000):
        if i<12500: r=.17*math.sqrt(random.random());a=random.random()*6.283;x=.47+r*math.cos(a)*1.25;y=-.17+r*math.sin(a);z=max(0,.062*(1-(r/.17)**1.3))*random.random()**.25+.002
        else: r=.17+abs(random.gauss(0,.09));a=random.random()*6.283;x=.47+r*math.cos(a)*1.25;y=-.17+r*math.sin(a);z=.0025
        s=random.uniform(.0018,.0032);R_=[Vector((random.gauss(0,1),random.gauss(0,1),random.gauss(0,1))).normalized()];R_.append(R_[0].orthogonal().normalized());R_.append(R_[0].cross(R_[1]));b0=len(v)
        for c in range(8): v.append(Vector((x,y,z))+s*sum((R_[q]*(1 if c>>q&1 else -1) for q in range(3)),Vector()))
        f+=[tuple(b0+q for q in fc) for fc in((0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3))]
    mesh('sugar',v,f,su,False)
    bpy.ops.mesh.primitive_cone_add(radius1=.17,depth=.055,radius2=.02,location=(.47,-.17,.026),vertices=64);o=bpy.context.object;o.scale=(1.25,1,1);o.data.materials.append(su)
    a=area((-2.4,-.9,1.9),(0,0,0),1.3,95,(1.,.90,.76));look(a,(0,0,.3));a=area((2.2,1.4,1.5),(0,0,0),1.,26,(.5,.68,1.));look(a,(0,0,.4))
    cam((.42,-2.75,.78),(.17,0,.43),50,2.4,2.7);ren('sugar')
