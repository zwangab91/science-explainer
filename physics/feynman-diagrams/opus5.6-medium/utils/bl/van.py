from lib import *
import numpy as np
shot=arg('shot','wide');lt=arg('light','base')
# ---- body outline (x along, z up), front at x=0
OUT=[(.02,.50),(.0,.62),(.0,.98),(.06,1.10),(.62,1.24),(1.18,1.90),(1.36,2.0),(1.6,2.04),(5.2,2.04),(5.45,2.0),(5.56,1.88),(5.64,1.2),(5.64,.5)]
hw=lambda z:1.0-.0*(z<1.2)-(.14*max(0,(z-1.2)/.84)**1.35 if z>1.2 else 0)
def body(m,out,off=0):
    P=[]
    for i,(a,b) in enumerate(zip(out,out[1:]+out[:1])):
        n=max(1,int(math.dist(a,b)/.12))
        for k in range(n): P.append((a[0]+(b[0]-a[0])*k/n,a[1]+(b[1]-a[1])*k/n))
    n=len(P);vs=[];R=.09;K=6
    cx=sum(p[0] for p in P)/n;cz=1.2
    rings=[]
    def inset(p,d):
        # move toward the inside by d along local normal
        i=P.index(p);a=P[i-1];b=P[(i+1)%n];tx,tz=b[0]-a[0],b[1]-a[1];l=math.hypot(tx,tz);nx,nz=tz/l,-tx/l
        # outline runs up the front then back: interior is to the right
        return(p[0]+nx*d,p[1]+nz*d)
    for s in(-1,1):
        rr=[]
        for k in range(K+1):
            a=k/K*math.pi/2;rr.append((R*(1-math.sin(a)) if s<0 else R*(1-math.cos(a)),R*(1-math.cos(a)) if s<0 else R*(1-math.sin(a))))
        for ins,back in rr:
            ring=[]
            for p in P: q=inset(p,ins);ring.append((q[0],s*(hw(p[1])-back),q[1]))
            rings.append(ring)
    for r_ in rings: vs+=r_
    f=[]
    for j in range(len(rings)-1):
        for i in range(n): f.append((j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i))
    f.append(tuple(range(n)));f.append(tuple(range((len(rings)-1)*n,len(rings)*n))[::-1])
    me=bpy.data.meshes.new('b');me.from_pydata(vs,[],f);me.validate();o=link(me,m);md=o.modifiers.new('e','EDGE_SPLIT');md.split_angle=math.radians(28);return o
# ---- paint
pm,pb=mat('paint',(.80,.68,.45),.32,coat=.5);N,K_=nodes(pm)
tc=N.new('ShaderNodeTexCoord');sx=N.new('ShaderNodeSeparateXYZ');K_.new(tc.outputs['Object'],sx.inputs[0])
def math_(op,a,b): 
    q=N.new('ShaderNodeMath');q.operation=op
    for i,v in enumerate((a,b)):
        if hasattr(v,'default_value') or hasattr(v,'links'): K_.new(v,q.inputs[i])
        else: q.inputs[i].default_value=v
    return q.outputs[0]
def img(f,u,v):
    c=N.new('ShaderNodeCombineXYZ');K_.new(u,c.inputs[0]);K_.new(v,c.inputs[1]);t=N.new('ShaderNodeTexImage');t.image=bpy.data.images.load(os.path.abspath(f));t.image.colorspace_settings.name='Non-Color';t.extension='CLIP';K_.new(c.outputs[0],t.inputs[0]);return t.outputs[0]
u=math_('DIVIDE',sx.outputs[0],5.7);v=math_('DIVIDE',math_('SUBTRACT',sx.outputs[2],.3),1.8)
side=img('van_side.png',u,v);ub=math_('DIVIDE',math_('ADD',sx.outputs[1],1.),2.);back=img('van_back.png',ub,v)
isb=math_('GREATER_THAN',sx.outputs[0],5.5);mask=math_('MAXIMUM',math_('MULTIPLY',side,math_('SUBTRACT',1,isb)),math_('MULTIPLY',back,isb))
band=math_('LESS_THAN',sx.outputs[2],.60);st=math_('MULTIPLY',math_('GREATER_THAN',sx.outputs[2],.615),math_('LESS_THAN',sx.outputs[2],.635))
def mix(f,a,b):
    q=N.new('ShaderNodeMix');q.data_type='RGBA';K_.new(f,q.inputs[0]);
    if isinstance(a,tuple): q.inputs[6].default_value=(*a,1)
    else: K_.new(a,q.inputs[6])
    q.inputs[7].default_value=(*b,1);return q.outputs[2]
c=mix(math_('MAXIMUM',band,st),(.74,.62,.40),(.16,.065,.022));c=mix(mask,c,(.07,.022,.010));K_.new(c,pb.inputs['Base Color'])
bd=body(pm,OUT)
blk=mat('rub',(.012,.012,.013),.6)[0];chrome=mat('chr',(.75,.76,.78),.13,1)[0];dark=mat('seam',(.03,.02,.012),.7)[0]
glass=mat('gls',(.012,.016,.022),.04,coat=1)[0];inn=mat('inn',(.05,.035,.02),.8)[0]
for wx in(1.12,4.35):
    for s in(-1,1):
        bpy.ops.mesh.primitive_cylinder_add(radius=.435,depth=.5,location=(wx,s*.98,.40),rotation=(math.pi/2,0,0),vertices=72);k=bpy.context.object;k.hide_render=True;m=bd.modifiers.new('c','BOOLEAN');m.object=k;m.operation='DIFFERENCE';k.display_type='WIRE'
        w=lathe([(0,-.10),(.30,-.10),(.345,-.09),(.365,-.05),(.365,.05),(.345,.09),(.30,.10),(.22,.10),(.215,.06),(0,.055)],blk,(wx,s*.87,.365),72);w.rotation_euler=(math.pi/2 if s<0 else -math.pi/2,0,0)
        h=lathe([(0,.115),(.05,.115),(.07,.10),(.13,.085),(.17,.10),(.205,.105),(.215,.09),(.215,.06),(0,.06)],chrome,(wx,s*.87,.365),72);h.rotation_euler=w.rotation_euler
        if s<0:
            g=box((wx,-.70,.40),(.84,.05,.6),blk,0)
def panel(pts,m,off=.006,s=-1):
    # polygon on the side, tilted with the tumblehome, finely cut in z
    import mathutils
    me=bpy.data.meshes.new('p');bm=bmesh.new();vs=[bm.verts.new((x,0,z)) for x,z in pts];bm.faces.new(vs)
    zs=[z for _,z in pts];z=min(zs)+.04
    while z<max(zs): bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=(0,0,z),plane_no=(0,0,1));z+=.04
    for v_ in bm.verts: v_.co.y=s*(hw(v_.co.z)+off)
    bm.to_mesh(me);bm.free();o=link(me,m);return o
def rrect(x0,x1,z0,z1,r=.06,sl=0):
    p=[]
    for cx,cz,a0 in((x1-r,z0+r,-90),(x1-r,z1-r,0),(x0+r+sl,z1-r,90),(x0+r,z0+r,180)):
        for k in range(6): a=math.radians(a0+k*18);p.append((cx+r*math.cos(a),cz+r*math.sin(a)))
    return p
def line_(pts,rad,m,s=-1,off=.002):
    cu=bpy.data.curves.new('c','CURVE');cu.dimensions='3D';cu.bevel_depth=rad;sp=cu.splines.new('POLY');sp.points.add(len(pts)-1)
    for q,(x,z) in zip(sp.points,pts): q.co=(x,s*(hw(z)+off),z,1)
    o=bpy.data.objects.new('c',cu);sc.collection.objects.link(o);cu.materials.append(m)
for s in(-1,1):
    fw=[(1.02,1.30),(1.80,1.30),(1.84,1.34),(1.84,1.80),(1.80,1.85),(1.40,1.85),(1.36,1.83)];panel(fw,glass,.008,s);line_(fw+fw[:1],.013,chrome,s,.008)
    zz=lambda a,b:[a+(b-a)*k/14 for k in range(15)]
    line_([(1.92,z) for z in zz(.62,1.93)],.006,dark,s);line_([(.86,z) for z in zz(.86,1.30)]+[(1.36,1.90),(1.92,1.93)],.006,dark,s)
    line_([(3.36,z) for z in zz(.62,1.93)],.005,dark,s);line_([(1.92,1.945),(5.45,1.945)],.008,dark,s)
    box((1.74,s*1.02,1.12),(.13,.03,.025),chrome,.008)
    # mirror
    rod((1.02,s*.98,1.34),(.95,s*1.2,1.42),.012,chrome);box((.94,s*1.24,1.50),(.05,.17,.24),chrome,.02)
    box((5.655,s*.86,.92),(.03,.13,.34),mat('tl%d'%s,(.45,.01,.008),.2,em=(1,.03,.015),es=2.2 if lt=='base' else 0)[0],.02)
# back doors
for y0,y1 in((-.80,-.05),(.05,.80)): box((5.625,(y0+y1)/2,1.62),(.05,y1-y0,.40),glass,.03,(0,math.radians(-6.5),0))
box((5.648,0,1.2),(.006,.008,1.3),dark,0)
box((5.74,0,.50),(.10,1.96,.15),chrome,.03);box((-.08,0,.52),(.12,1.98,.17),chrome,.03);box((.0,0,.85),(.03,1.3,.22),chrome,.02)
for s in(-1,1): ball((-.0,s*.78,.86),.095,mat('hl%d'%s,(1,1,1),.1,em=(1,.85,.6),es=30 if lt=='base' else 0)[0])
# underbody
box((2.8,0,.44),(5.3,1.7,.16),blk,.03)
# driver: soft silhouette behind the glass is not visible in dark glass; a warm dash glow instead
# ---- street
am,ab=mat('asph',(.03,.03,.033),.35);t=ramp(am,ab,(1,1,1),1.3,12,(.012,.012,.014),(.040,.038,.038),.3,.7,.3,(.10,.62),.25)
bpy.ops.mesh.primitive_plane_add(size=260,location=(0,40,0));bpy.context.object.data.materials.append(am)
wh=mat('wh',(.55,.55,.50),.6)[0];ye=mat('ye',(.55,.36,.05),.6)[0]
box((-.95,.2,.003),(.45,3.4,.006),wh,0)
for i in range(6): box((-2.3-0*i,-3.4+i*1.0,.003),(1.6,.42,.006),wh,0)
for i in range(-3,6): box((i*4.5,-2.3,.003),(2.4,.12,.006),wh,0)
cc=mat('conc',(.22,.21,.20),.85)[0];box((0,4.2,.08),(120,3,.16),cc,.02)
# buildings beyond, lit windows, neon-less
random.seed(5);bm_=[mat('bd%d'%i,c,.8)[0] for i,c in enumerate(((.10,.07,.06),(.07,.07,.09),(.12,.09,.07),(.06,.05,.05)))]
wm=[mat('w%d'%i,(1,1,1),1,em=c,es=(e if lt=='base' else 0))[0] for i,(c,e) in enumerate((((1,.52,.20),1.5),((1,.62,.30),1.0),((.45,.62,1),.55),((1,.40,.16),1.1)))]
x=-46
while x<40:
    w=random.uniform(6,12);h=random.uniform(3.6,8.5);y=random.uniform(9,11);box((x+w/2,y+4,h/2),(w-.3,8,h),random.choice(bm_),.04)
    nz=int(h//2.8)
    for k in range(nz):
        for j in range(int(w//1.7)):
            if random.random()<(.75 if k==0 else .35): box((x+1+j*1.7,y-.03,1.5+k*2.8),(1.15,.05,1.5 if k==0 else 1.2),random.choice(wm),0)
    box((x+w/2,y-.5,3.05),(w-1,1.1,.12),random.choice(bm_),.02);x+=w
# palms
pk=mat('pk',(.02,.025,.012),.9)[0]
for px,ph in((-13,9),(-6.2,10.5),(3.4,9.5),(9.5,11),(15,9)):
    rod((px,5.0,0),(px+.25,5.0,ph),.13,pk)
    for k in range(17):
        a=k*2.4;L=2.1;pts=[]
        for q in range(9): s_=q/8;pts.append((px+.25+math.cos(a)*L*s_,5+math.sin(a)*L*s_,ph+.5*math.sin(s_*2.2)*(1.3-.9*(k%3)/2)-1.5*s_**2.2*(.5+.5*(k%3))))
        for q in range(8):
            A_,B_=Vector(pts[q]),Vector(pts[q+1]);d=(B_-A_).normalized();n=d.cross(Vector((0,0,1))).normalized();wd=.26*(1-q/9)
            me=bpy.data.meshes.new('f');me.from_pydata([A_-n*wd-Vector((0,0,.12)),A_,A_+n*wd-Vector((0,0,.12)),B_+n*wd*.8-Vector((0,0,.12)),B_,B_-n*wd*.8-Vector((0,0,.12))],[],[(0,1,4,5),(1,2,3,4)]);link(me,pk,False)
# street lamps far: bokeh
for i in range(9):
    lx=-60+i*12;ball((lx,30+3*i%7,6),.16,wm[1])
# ---- traffic signal ahead of the van, lens faces +x (towards the van)
tb=mat('tb',(.10,.075,.015),.45)[0];X,Y,Z=-3.6,1.55,2.55
rod((X-.25,Y,0),(X-.25,Y,3.6),.07,mat('pole',(.18,.18,.17),.4,.6)[0]);box((X,Y,Z+.4),(.34,.42,1.16),tb,.03)
cols=[(1,.035,.015),(1,.5,.03),(.05,1,.42)]
for i,cc_ in enumerate(cols):
    z=Z+.4+.35-i*.35;on=(lt=='red' and i==0) or (lt=='green' and i==2)
    lm=mat('l%d'%i,tuple(q*.12+.004 for q in cc_),.15,em=cc_,es=42 if on else 0)[0];d=ball((X+.17,Y,z),.135,lm);d.scale=(.35,1,1)
    vz=lathe([(.15,0),(.155,.24)],tb,(X+.17,Y,z),40);vz.rotation_euler=(0,math.pi/2,0)
    # cut lower part of the visor
    if on:
        light((X+.45,Y,z),(X+4,Y-1.5,.9),.25,(420 if lt=='red' else 330),cc_);light((X+.5,Y-.3,z),(1.5,-3,.0),.25,260,cc_)
if lt=='base':
    world((.055,.085,.17),1.)
    # dusk gradient sky
    w=sc.world;N2,L2=w.node_tree.nodes,w.node_tree.links;b=next(q for q in N2 if q.type=='BACKGROUND');tc2=N2.new('ShaderNodeTexCoord');s2=N2.new('ShaderNodeSeparateXYZ');cr=N2.new('ShaderNodeValToRGB');L2.new(tc2.outputs['Generated'],s2.inputs[0]);L2.new(s2.outputs[2],cr.inputs[0]);L2.new(cr.outputs[0],b.inputs[0])
    e=cr.color_ramp.elements;e[0].position=0;e[0].color=(.62,.24,.09,1);e[1].position=.55;e[1].color=(.022,.045,.12,1);q=e.new(.12);q.color=(.30,.16,.14,1);q=e.new(.26);q.color=(.07,.085,.17,1);b.inputs[1].default_value=.55
    light((2.5,-7,6.5),(2.8,0,1),1.2,230,(1,.80,.56));light((8.5,-3,5.5),(5,0,1),.8,110,(1,.72,.42))
    light((3,7.5,2.6),(3,0,.6),4,120,(1,.62,.30),1.2)
else: world((0,0,0),0)
if shot=='wide': c=cam((7.7,-7.4,1.55),(1.55,.0,1.38),31,8.5,4)
else: c=cam((3.85,-4.7,1.42),(3.42,-1,1.24),33,3.75,4)
json.dump({'side':[proj(c,(x,-hw(z)-.001,z))[:2] for x,z in((1.95,.65),(5.3,.65),(5.3,1.9),(1.95,1.9))]},open(f'o/van_{shot}.json','w'))
render(f'o/{arg("out","van")}_{shot}_{lt}.exr')
