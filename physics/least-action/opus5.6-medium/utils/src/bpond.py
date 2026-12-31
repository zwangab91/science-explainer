from paths import p as pp
import bpy,sys,math,time,random
import numpy as np
from mathutils import Vector, noise
mode=sys.argv[1]; test=len(sys.argv)>2
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene
sc.render.engine='CYCLES'; cy=sc.cycles; cy.device='CPU'; cy.use_denoising=True; cy.denoiser='OPENIMAGEDENOISE'; cy.max_bounces=4
sc.view_settings.view_transform='Raw'; sc.render.film_transparent=True
def mat(n,col,rough=.6,metal=0,sss=0,spec=.5):
    m=bpy.data.materials.new(n); m.use_nodes=True; b=[x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED'][0]
    b.inputs['Base Color'].default_value=(*col,1); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal; b.inputs['Specular IOR Level'].default_value=spec
    return m,b
def noisy(m,b,c0,c1,scale,bump=.4,dist=.05,detail=6,coord='Object'):
    nt=m.node_tree; tc=nt.nodes.new('ShaderNodeTexCoord'); n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=scale; n.inputs['Detail'].default_value=detail
    nt.links.new(tc.outputs[coord],n.inputs['Vector']); r=nt.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.35; r.color_ramp.elements[1].position=.68
    r.color_ramp.elements[0].color=(*c0,1); r.color_ramp.elements[1].color=(*c1,1); nt.links.new(n.outputs[0],r.inputs[0]); nt.links.new(r.outputs[0],b.inputs['Base Color'])
    bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=bump; bp.inputs['Distance'].default_value=dist; nt.links.new(n.outputs[0],bp.inputs['Height']); nt.links.new(bp.outputs[0],b.inputs['Normal'])
def mesh(name,v,f,m,smooth=True):
    me=bpy.data.meshes.new(name); me.from_pydata([tuple(map(float,p)) for p in v],[],f); me.materials.append(m)
    if smooth: me.shade_smooth()
    o=bpy.data.objects.new(name,me); sc.collection.objects.link(o); return o
def inst(o,loc,s,rz=0,rx=0):
    q=bpy.data.objects.new('i',o.data); q.location=loc; q.scale=s if hasattr(s,'__len__') else (s,s,s); q.rotation_euler=(rx,0,rz); sc.collection.objects.link(q); return q
def light(loc,look,size,power,col,kind='AREA'):
    d=bpy.data.lights.new('l',kind); o=bpy.data.objects.new('l',d); sc.collection.objects.link(o); o.location=loc; d.energy=power; d.color=col
    if kind=='AREA': d.size=size
    else: d.angle=.05
    o.rotation_mode='QUATERNION'; o.rotation_quaternion=(Vector(look)-Vector(loc)).to_track_quat('-Z','Y'); return o
def world(c,s):
    w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; nt=w.node_tree; bg=[x for x in nt.nodes if x.type=='BACKGROUND'][0]; bg.inputs[0].default_value=(*c,1); bg.inputs[1].default_value=s
def cam(loc,look,vfov,sy=0):
    d=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',d); sc.collection.objects.link(o); sc.camera=o; d.sensor_fit='VERTICAL'; d.angle=math.radians(vfov); d.clip_end=5000; d.shift_y=sy
    o.location=loc; o.rotation_mode='QUATERNION'; o.rotation_quaternion=(Vector(look)-Vector(loc)).to_track_quat('-Z','Y')
def go(path,w,h,spp,depth=False):
    if test: w//=3;h//=3;spp=max(6,spp//4)
    sc.render.resolution_x=w; sc.render.resolution_y=h; cy.samples=spp; s=sc.render.image_settings
    if depth: sc.view_layers[0].use_pass_z=True; print('Z',sc.view_layers[0].use_pass_z,[x.name for x in sc.view_layers]); s.media_type='MULTI_LAYER_IMAGE'; s.file_format='OPEN_EXR_MULTILAYER'
    else: s.file_format='OPEN_EXR'; s.color_mode='RGBA'
    s.color_depth='32' if depth else '16'; sc.render.filepath=path; t=time.time(); bpy.ops.render.render(write_still=True); print('R',path,round(time.time()-t,1),flush=True)
random.seed(4); rng=np.random.default_rng(4)
if mode=='pond':
    # bed + bank
    nx,ny=220,260; xs=np.linspace(-16,16,nx); ys=np.concatenate([np.linspace(-4,14,180),np.linspace(14.3,60,80)]); v=[];f=[]
    for y in ys:
        for x in xs:
            z=-1.95+.10*noise.noise((x*.7,y*.7,0))+.05*noise.noise((x*2.5,y*2.5,3))
            u=max(0,(y-5)/9); z+=2.05*min(1,u*u*(3-2*min(1,u))) if u<1 else 2.05+(y-14)*.02
            z+= .12*noise.noise((x*.3,y*.3,7))*min(1,u)
            v.append((x*(1+max(0,y)*.03),y,z))
    f=[(j*nx+i,j*nx+i+1,(j+1)*nx+i+1,(j+1)*nx+i) for j in range(len(ys)-1) for i in range(nx-1)]
    gm,b=mat('bed',(.1,.08,.05),.95); noisy(gm,b,(.045,.045,.03),(.20,.17,.11),2.2,.5,.06,8); mesh('bed',v,f,gm)
    # stones
    rm,b=mat('rock',(.1,.1,.1),.7); noisy(rm,b,(.05,.06,.055),(.24,.23,.20),3,.6,.05,8)
    rocks=[]
    for k in range(6):
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=5,radius=1,location=(0,-50,0)); o=bpy.context.object; o.data.materials.append(rm); o.data.shade_smooth()
        for p in o.data.vertices:
            q=p.co*1.1+Vector((k*9,0,0)); p.co*= 1+.38*noise.noise(q)+.14*noise.noise(q*2.7)+.05*noise.noise(q*7)
        rocks.append(o)
    for x,y,s in((-2.9,.9,.55),(-2.1,1.3,.33),(-2.55,.1,.24),(2.75,1.1,.50),(3.35,.3,.42),(2.0,1.9,.30),(.3,3.2,.40),(-.6,4.2,.55),(-1.45,.6,.13),(.9,.9,.10),(1.9,.2,.15)):
        inst(random.choice(rocks),(x,y,-1.95+s*.25),(s,s*.9,s*.68),random.random()*6)
    for i in range(420):
        y=rng.uniform(-1.2,6); x=rng.uniform(-4.5,4.5)*(1+y*.06); s=.02+.06*rng.random()**3; inst(random.choice(rocks),(x,y,-1.93),(s,s,s*.6),random.random()*6)
    # blades
    def blade(x,y,z0,h,w,lean,cur,m,seg=16,tw=0):
        vv=[];ff=[];a=rng.uniform(0,3.14)
        for i in range(seg+1):
            t=i/seg; ww=w*(1-t**2.2)*(.6+.4*math.sin(min(1,t*3)*1.57)); px=x+lean*h*t+cur*h*t*t; pz=z0+h*t*(1-.25*abs(cur)*t); py=y+.1*h*t*t*math.sin(a); th=a*.35+tw*t
            vv+=[(px-ww*math.cos(th),py-ww*math.sin(th),pz),(px+ww*math.cos(th),py+ww*math.sin(th),pz)]
        ff=[(2*i,2*i+1,2*i+3,2*i+2) for i in range(seg)]; return mesh('b',vv,ff,m)
    g1,b=mat('reed',(.10,.16,.05),.5); noisy(g1,b,(.05,.10,.03),(.17,.21,.07),1.5,.1,.01)
    g2,b=mat('weed',(.05,.16,.07),.5); noisy(g2,b,(.02,.09,.04),(.09,.22,.08),2,.1,.01); br,_=mat('cat',(.12,.05,.02),.95)
    for side in(-1,1):
        for i in range(46):
            x=side*rng.uniform(2.55,3.7); y=rng.uniform(-.7,1.6); blade(x,y,-1.95,rng.uniform(2.4,4.1 if side<0 else 3.3),rng.uniform(.012,.026),rng.normal(-.02*side,.06),rng.normal(-.05*side,.16),g1,20,.6)
        for i in range(5):
            x=side*rng.uniform(2.6,3.5); y=rng.uniform(-.3,1); h=rng.uniform(3.0,3.6) if side<0 else rng.uniform(2.6,3.1); l=rng.normal(0,.03)
            blade(x,y,-1.95,h+.25,.008,l,0,g1)
            bpy.ops.mesh.primitive_uv_sphere_add(radius=1,location=(x+l*h,y,-1.95+h)); o=bpy.context.object; o.scale=(.035,.035,.15); o.data.materials.append(br); o.data.shade_smooth()
    for i in range(150):
        cx=rng.choice([-2.3,-1.2,.2,1.2,2.3,-3.3,3.3])+rng.normal(0,.22); y=rng.uniform(.5,3.6); blade(cx,y,-1.95,rng.uniform(.3,1.3),rng.uniform(.012,.03),rng.normal(0,.12),rng.normal(0,.3),g2,14,1.5)
    # lily pads
    lp,b=mat('lily',(.05,.15,.05),.35); 
    for i in range(16):
        y=rng.uniform(1.0,7); x=rng.uniform(-4.5,4.5)*(1+y*.05); r=rng.uniform(.13,.24); n=26; vv=[(x,y,.012)]+[(x+r*math.cos(.25+a*5.8/n),y+r*math.sin(.25+a*5.8/n),.018+.012*math.sin(a*1.7)) for a in range(n+1)]
        mesh('l',vv,[(0,a+1,a+2) for a in range(n)],lp)
    # bank grass + pines
    for i in range(1500):
        y=rng.uniform(12.6,17); x=rng.uniform(-9,9); blade(x,y,.02,rng.uniform(.1,.42),.018,rng.normal(0,.2),rng.normal(0,.3),g1,4)
    pm,b=mat('pine',(.02,.035,.022),.95); pines=[]
    for k in range(4):
        vv=[];ff=[]
        for lay in range(26):
            t=lay/26; r=(1-t)**.9*.24*(.8+.4*rng.random()); z=.10+t*.88; n=9; o0=rng.random()*6
            for a in range(n):
                an=o0+a*6.283/n+rng.normal(0,.15); rr=r*rng.uniform(.6,1.2); i0=len(vv); d=.10*(1-t)+.03
                vv+=[(0,0,z+.05),(rr*math.cos(an-.22),rr*math.sin(an-.22),z-d*.7),(rr*1.25*math.cos(an),rr*1.25*math.sin(an),z-d*rng.uniform(.6,1.1)),(rr*math.cos(an+.22),rr*math.sin(an+.22),z-d*.7)]; ff+=[(i0,i0+1,i0+2),(i0,i0+2,i0+3)]
        i0=len(vv); vv+=[(.012*math.cos(a),.012*math.sin(a),z) for z in(0,1) for a in(0,2,4)]; ff+=[(i0+a,i0+(a+1)%3,i0+3+(a+1)%3,i0+3+a) for a in range(3)]
        o=mesh('p',vv,ff,pm,False); o.location=(0,-60,0); pines.append(o)
    for i in range(230):
        y=rng.uniform(24,58); x=rng.uniform(-1,1)*(6+y*.45); gap=math.exp(-((x/y-.05)/.07)**2); s=rng.uniform(2.2,4.6)*(1-.62*gap)*(y/40)**.4
        inst(random.choice(pines),(x,y,2.05+(y-14)*.02-1.95),(s*.85,s*.85,s),random.random()*6)
    world((.20,.32,.50),.55); light((6,40,9),(0,0,0),0,1.6,(1,.55,.28),'SUN'); light((-1,1,7),(0,1.5,-2),5,240,(.45,.85,.95)); light((-6,-6,4),(0,2,-.5),4,110,(.6,.75,1))
    # 337 px/m at the y=0 plane in a 1080 frame; plate covers 1.1x the frame
    fpx=337*9; H=1188; cam((0,-9,0),(0,0,0),math.degrees(2*math.atan(H/2/fpx)),-40/H)
    go(pp('plates/pond.exr'),2560,1440,40,True)
if mode=='fish':
    N=90;M=36
    def prof(t):  # t 0 nose..1 tail root : half height, centre, half width
        h=.150*(math.sin(math.pi*min(1,t*1.02)**.62))**.85*(1-.10*t)+.030*t; h=max(h,.004 if t<.5 else .032); return h, -.012*math.sin(math.pi*t), h*(.50-.20*t)
    v=[];f=[]
    for i in range(N+1):
        t=i/N; h,cz,w=prof(t)
        for a in range(M): th=a*2*math.pi/M; v.append((t*.78,w*math.sin(th),cz+h*math.cos(th)))
    f=[(i*M+a,i*M+(a+1)%M,(i+1)*M+(a+1)%M,(i+1)*M+a) for i in range(N) for a in range(M)]; f+=[tuple(range(M)),tuple(N*M+a for a in range(M))[::-1]]
    m,b=mat('fish',(.5,.2,.05),.26,.25); nt=m.node_tree; tc=nt.nodes.new('ShaderNodeTexCoord'); sp=nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(tc.outputs['Object'],sp.inputs[0])
    r=nt.nodes.new('ShaderNodeValToRGB'); mr=nt.nodes.new('ShaderNodeMapRange'); mr.inputs[1].default_value=-.15; mr.inputs[2].default_value=.15; nt.links.new(sp.outputs[2],mr.inputs[0]); nt.links.new(mr.outputs[0],r.inputs[0])
    e=r.color_ramp.elements; e[0].position=0; e[0].color=(.85,.62,.38,1); e[1].position=1; e[1].color=(.16,.035,.01,1); q=e.new(.45); q.color=(.80,.24,.035,1); q=e.new(.75); q.color=(.50,.10,.015,1); nt.links.new(r.outputs[0],b.inputs['Base Color'])
    vo=nt.nodes.new('ShaderNodeTexVoronoi'); mp=nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(40,40,55); nt.links.new(tc.outputs['Object'],mp.inputs[0]); nt.links.new(mp.outputs[0],vo.inputs['Vector']); bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.35; bp.inputs['Distance'].default_value=.006; bp.invert=True; nt.links.new(vo.outputs['Distance'],bp.inputs['Height']); nt.links.new(bp.outputs[0],b.inputs['Normal'])
    mesh('body',v,f,m)
    fm,b=mat('fin',(.75,.26,.06),.4); b.inputs['Alpha'].default_value=.86
    def fin(rootA,rootB,tips,y=0,yo=0):
        R=60;K=14;vv=[];ff=[]
        for i in range(R+1):
            s=i/R; root=[rootA[k]*(1-s)+rootB[k]*s for k in(0,1)]; p=s*(len(tips)-1); j=min(int(p),len(tips)-2); q=p-j; q=q*q*(3-2*q); tip=[tips[j][k]*(1-q)+tips[j+1][k]*q for k in(0,1)]
            for u in range(K+1): t=u/K; vv.append((root[0]*(1-t)+tip[0]*t,y+yo*t+.0035*math.sin(i*1.55)*(.3+t),root[1]*(1-t)+tip[1]*t))
        ff=[(i*(K+1)+u,i*(K+1)+u+1,(i+1)*(K+1)+u+1,(i+1)*(K+1)+u) for i in range(R) for u in range(K)]; mesh('fin',vv,ff,fm)
    fin((.74,.030),(.74,-.036),[(1.02,.20),(1.03,.12),(.93,.0),(1.02,-.13),(1.00,-.20)])
    fin((.24,.13),(.60,.055),[(.27,.24),(.36,.235),(.46,.19),(.58,.14),(.66,.10)])
    fin((.50,-.09),(.64,-.055),[(.55,-.19),(.62,-.16),(.69,-.10)])
    fin((.27,-.125),(.36,-.125),[(.32,-.24),(.39,-.23),(.43,-.17)],-.02,-.03)
    fin((.215,-.035),(.225,-.075),[(.345,-.055),(.36,-.10),(.33,-.14),(.29,-.15)],-.068,-.045)
    gm,_=mat('gill',(.35,.07,.01),.5)
    # eye at x=.085,z=.028
    h,cz,w=prof(.085/.78); ye=-w*math.sqrt(max(0,1-((.028-cz)/h)**2))
    for r_,dy,c,ro in((.024,.010,(.85,.62,.25),.25),(.0165,-.0005,(.004,.004,.006),.04)):
        em,_=mat('e',c,ro); bpy.ops.mesh.primitive_uv_sphere_add(radius=r_,location=(.085,ye+dy,.028),segments=48,ring_count=24); o=bpy.context.object; o.scale=(1,.7,1); o.data.materials.append(em); o.data.shade_smooth()
    # mouth
    vv=[(.004+.05*i/12,-prof((.004+.05*i/12)/.78)[2]*1.01-.0005,-.012-.012*math.sin(i/12*2)) for i in range(13)]
    world((.20,.42,.50),.7); light((-.5,-1.2,1.6),(.4,0,0),1.0,34,(.85,1,1)); light((1.2,.9,1.0),(.5,0,0),.7,16,(.4,.8,1)); light((-1,-.7,.3),(.1,0,0),.4,3.5,(1,.85,.5))
    cam((.51,-6,0),(.51,0,0),2*math.degrees(math.atan(.30/6))); go(pp('plates/fish.exr'),1296,720,64)
if mode=='mirror':
    wm,b=mat('wood',(.05,.03,.02),.38); nt=wm.node_tree; tc=nt.nodes.new('ShaderNodeTexCoord'); mp=nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(.6,7,1); n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=3; n.inputs['Detail'].default_value=9; r=nt.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.3; r.color_ramp.elements[0].color=(.016,.009,.006,1); r.color_ramp.elements[1].position=.7; r.color_ramp.elements[1].color=(.075,.038,.02,1)
    nt.links.new(tc.outputs['Object'],mp.inputs[0]); nt.links.new(mp.outputs[0],n.inputs['Vector']); nt.links.new(n.outputs[0],r.inputs[0]); nt.links.new(r.outputs[0],b.inputs['Base Color']); bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.12; nt.links.new(n.outputs[0],bp.inputs['Height']); nt.links.new(bp.outputs[0],b.inputs['Normal'])
    def box(loc,s,m,bev=.01):
        bpy.ops.mesh.primitive_cube_add(size=1,location=loc); o=bpy.context.object; o.scale=s; bpy.ops.object.transform_apply(location=False,rotation=False,scale=True); o.data.materials.append(m); md=o.modifiers.new('b','BEVEL'); md.width=bev; md.segments=4; o.data.shade_smooth(); return o
    def tube(a,b_,r_,m):
        a=Vector(a);b_=Vector(b_);d=b_-a; bpy.ops.mesh.primitive_cylinder_add(radius=r_,depth=d.length,location=(a+b_)/2,vertices=40); o=bpy.context.object; o.rotation_mode='QUATERNION'; o.rotation_quaternion=d.to_track_quat('Z','Y'); o.data.materials.append(m)
    box((0,1.2,-.13),(9,4.2,.1),wm)
    mm,_=mat('mir',(.92,.94,.96),.015,1); fr,_=mat('frame',(.03,.032,.04),.4,.6); br,_=mat('brass',(.75,.48,.18),.25,1)
    box((0,0,-.045),(2.72,.46,.07),fr,.015); box((0,0,-.008),(2.6,.36,.016),mm,.003)
    tube((-1.0,.55,-.08),(-1.0,.55,1.25),.016,br); tube((-1.0,.55,1.25),(-1.0,0,1.25),.012,br); tube((-1,0,1.25),(-1,0,1.12),.006,br); tube((-1,0,1.13),(-1,0,1.07),.028,br)
    bpy.ops.mesh.primitive_cylinder_add(radius=.17,depth=.03,location=(-1,.55,-.065),vertices=80); bpy.context.object.data.materials.append(br)
    bm,b=mat('bulb',(1,1,1),.2); b.inputs['Emission Color'].default_value=(1,.62,.28,1); b.inputs['Emission Strength'].default_value=80
    bpy.ops.mesh.primitive_uv_sphere_add(radius=.062,location=(-1,0,1.0),segments=48,ring_count=24); o=bpy.context.object; o.scale=(1,1,1.12); o.data.materials.append(bm); o.data.shade_smooth()
    world((.10,.16,.30),.22); light((3,2.5,3),(0,0,0),1.6,55,(.45,.62,1))
    cam((0,-4.6,1.55),(0,0,.52),24.5); go(pp('plates/mirror.exr'),2112,1188,64)
