import os;ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import bpy,math,sys
from mathutils import Vector
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene
def mat(n,col,met=0,ro=.5,em=None,es=0):
    m=bpy.data.materials.new(n);m.use_nodes=True;b=m.node_tree.nodes.get('Principled BSDF')
    b.inputs['Base Color'].default_value=(*col,1);b.inputs['Metallic'].default_value=met;b.inputs['Roughness'].default_value=ro
    if em:b.inputs['Emission Color'].default_value=(*em,1);b.inputs['Emission Strength'].default_value=es
    return m
suit=mat('suit',(.62,.60,.56),0,.55);helm=mat('helm',(.8,.8,.78),0,.2);vis=mat('vis',(.02,.03,.05),.9,.08);org=mat('org',(.75,.2,.04),0,.5);rub=mat('rub',(.05,.05,.055),0,.6)
hull=mat('hull',(.45,.47,.5),.75,.3);win=mat('win',(0,0,0),0,.2,(1,.75,.4),5);eng=mat('eng',(0,0,0),0,.5,(.4,.75,1),9)
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.5,.65,1,1);w.node_tree.nodes['Background'].inputs[1].default_value=.10
def smooth(o):
    for p in o.data.polygons:p.use_smooth=True
objs=[]
def sph(l,s,m,rot=(0,0,0)):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1,location=l,segments=48,ring_count=24,rotation=rot);o=bpy.context.object;o.scale=s;smooth(o);o.data.materials.append(m);objs.append(o);return o
def cap(a,b,r,m):
    a=Vector(a);b=Vector(b);v=b-a;bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=v.length,location=(a+b)/2,vertices=32);o=bpy.context.object;o.rotation_mode='QUATERNION';o.rotation_quaternion=v.to_track_quat('Z','Y');smooth(o);o.data.materials.append(m);objs.append(o);sph(a,(r,r,r),m);sph(b,(r,r,r),m)
def light(loc,e,col,size,tgt=(0,0,1)):
    l=bpy.data.lights.new('a','AREA');l.energy=e;l.color=col;l.size=size;o=bpy.data.objects.new('a',l);o.location=loc;o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler();S.collection.objects.link(o)
cam=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',cam);S.collection.objects.link(co);co.location=(0,-10,1);co.rotation_euler=(math.pi/2,0,0);cam.type='ORTHO';S.camera=co
S.render.engine='CYCLES';S.cycles.samples=40;S.cycles.use_denoising=True;S.cycles.max_bounces=3;S.render.film_transparent=True;S.render.image_settings.file_format='PNG';S.render.image_settings.color_mode='RGBA'
def ship():
    prof=[(-2.0,.30),(-1.9,.42),(-1.2,.50),(-.2,.50),(.7,.44),(1.5,.30),(2.1,.13),(2.4,0.0)]
    vs=[];fs=[];n=64
    for x,r in prof:
        for i in range(n):a=2*math.pi*i/n;vs.append((x,r*math.cos(a),1+r*math.sin(a)*.8))
    for j in range(len(prof)-1):
        for i in range(n):fs.append((j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i))
    me=bpy.data.meshes.new('h');me.from_pydata(vs,[],fs);o=bpy.data.objects.new('h',me);S.collection.objects.link(o);me.materials.append(hull);smooth(o);m=o.modifiers.new('s','SUBSURF');m.levels=m.render_levels=2;objs.append(o)
    sph((1.25,-.12,1.17),(.42,.24,.13),win,(0,.22,0))
    for i in range(5):sph((-.9+i*.32,-.485,1.05),(.055,.03,.055),win)
    for s,z in((1,1.36),(-1,.64)):
        me=bpy.data.meshes.new('f');me.from_pydata([(-1.9,-.04,z),(-.9,-.04,z),(-1.75,-.04,z+s*.62),(-2.15,-.04,z+s*.62),(-1.9,.04,z),(-.9,.04,z),(-1.75,.04,z+s*.62),(-2.15,.04,z+s*.62)],[],[(0,1,2,3),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]);o=bpy.data.objects.new('f',me);S.collection.objects.link(o);me.materials.append(org);objs.append(o)
    sph((-2.02,0,1),(.08,.25,.2),eng)
def clear():
    for o in objs:bpy.data.objects.remove(o,do_unlink=True)
    objs.clear()
def pose(ph,a):
    # ph phase, a 0 stand..1 run ; facing +x
    s=math.sin;hz=.92+.035*a*abs(math.cos(ph));lean=.30*a
    hip=Vector((0,0,hz));sh=hip+Vector((math.sin(lean)*.50,0,math.cos(lean)*.50));hd=sh+Vector((math.sin(lean)*.27+.02,0,.30))
    sph((hip+sh)/2,(.20,.24,.36),suit,(0,lean,0));sph(hip,(.19,.22,.17),suit)
    n=Vector((-math.cos(lean),0,math.sin(lean)));bp=(hip+sh)/2+n*.24+Vector((0,0,.04))
    bpy.ops.mesh.primitive_cube_add(size=1,location=bp,rotation=(0,lean,0));o=bpy.context.object;o.scale=(.20,.36,.48);m=o.modifiers.new('b','BEVEL');m.width=.05;m.segments=4;o.data.materials.append(rub);objs.append(o)
    sph(hd,(.225,.225,.235),helm);sph(hd+Vector((.075,0,.0)),(.175,.185,.165),vis);sph(sh+Vector((.03,0,.09)),(.17,.17,.055),org,(0,lean,0))
    for side,p in((-1,ph),(1,ph+math.pi)):
        y=side*.115
        th=a*(.75*s(p)+.12);kn=a*(.35+.95*max(0,math.cos(p+.35)))+.03
        k=hip+Vector((math.sin(th)*.42,y,-math.cos(th)*.42));sk=th-kn;an=k+Vector((math.sin(sk)*.40,0,-math.cos(sk)*.40))
        cap(hip+Vector((0,y,0)),k,.105,suit);cap(k,an,.09,suit);ft=sk+.25*a*s(p);sph(an+Vector((.07*math.cos(ft),0,.07*math.sin(ft)-.03)),(.16,.09,.075),org,(0,-ft,0))
        y2=side*.27;ar=-a*.8*s(p)+.06;el=.10+1.35*a
        e=sh+Vector((math.sin(ar)*.29,y2,-math.cos(ar)*.29));f=ar+el;hnd=e+Vector((math.sin(f)*.27,-side*.0,-math.cos(f)*.27))
        cap(sh+Vector((0,y2*.8,0)),e,.075,suit);cap(e,hnd,.065,suit);sph(hnd,(.075,.07,.08),org)
job=sys.argv[1]
if job=='ship':
    light((-3,-3,5),420,(.75,.85,1),3);light((5,-2,-1),130,(1,.7,.45),3);S.render.resolution_x=1400;S.render.resolution_y=560;cam.ortho_scale=5.2;S.cycles.samples=128
    ship();S.render.filepath=ROOT+'/out/ship.png';bpy.ops.render.render(write_still=True)
else:
    light((3.2,1.5,5),560,(1,.72,.42),1.2,(0,0,1));light((-4,2,3),160,(.45,.65,1),2,(0,0,1));light((1,-5,2),45,(.6,.7,1),3)
    S.render.resolution_x=720;S.render.resolution_y=720;cam.ortho_scale=2.3;co.location=(0.05,-10,1.0)
    N=24;js=[('stand',0,0)]+[(f'tr{i:02d}',2*math.pi*i/N,(i+1)/13) for i in range(12)]+[(f'run{i:02d}',2*math.pi*i/N,1) for i in range(N)]
    a,b=int(sys.argv[2]),int(sys.argv[3])
    for nm,ph,am in js[a:b]:
        clear();pose(ph,am);S.render.filepath=ROOT+f'/out/astro_{nm}.png';bpy.ops.render.render(write_still=True)
