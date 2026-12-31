import bpy,bmesh,math,random,numpy as np,sys,time,os;RT=os.path.dirname(os.path.abspath(__file__))
from mathutils import Vector as V, Matrix as M
os.makedirs("lm",exist_ok=True);random.seed(5);bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene
sc.render.engine='CYCLES';sc.cycles.device='CPU';sc.cycles.samples=int(sys.argv[1]) if len(sys.argv)>1 else 24;sc.cycles.max_bounces=5
COL=dict(mahog=(.20,.06,.03),pine=(.42,.29,.17),dark=(.12,.08,.05),lead=(.30,.31,.33),brass=(.75,.5,.2),iron=(.1,.1,.1),ivory=(.75,.65,.45),plaster=(.5,.45,.36),rope=(.4,.3,.18),silver=(.8,.8,.8),copper=(.7,.35,.2),glass=(.9,.9,.8),brick=(.3,.2,.15))
MT={}
for k,c in COL.items():
    m=bpy.data.materials.new(k);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=.6;MT[k]=m
G={}
def add(g,o,mat,grain=None,scale=1.0):
    o.data.materials.clear();o.data.materials.append(MT[mat]);bpy.context.view_layer.update()
    me=o.data
    if grain!='keep':
        co=np.array([v.co for v in me.vertices]);L=co.max(0)-co.min(0);ga=int(np.argmax(L)) if grain is None else grain;of=(random.random()*3,random.random()*3)
        uv=me.uv_layers.active or me.uv_layers.new(name='UVMap')
        for p in me.polygons:
            n=p.normal;a=max(range(3),key=lambda i:abs(n[i]));ax=[i for i in range(3) if i!=a]
            if ga in ax:u=ga;v=[i for i in ax if i!=ga][0]
            else:u,v=ax
            for li in p.loop_indices:
                q=me.vertices[me.loops[li].vertex_index].co;uv.data[li].uv=((q[u]*1.0+of[0])/scale,(q[v]*1.0+of[1])/scale)
    G.setdefault(g,[]).append(o);return o
def box(g,c,s,mat,bv=.004,rot=None,grain=None,scale=1.0,sg=2):
    bm=bmesh.new();bmesh.ops.create_cube(bm,size=1);bmesh.ops.scale(bm,vec=s,verts=bm.verts)
    if bv:bmesh.ops.bevel(bm,geom=bm.edges[:],offset=min(bv,min(s)*.45),segments=sg,affect='EDGES',profile=.5)
    me=bpy.data.meshes.new('b');bm.to_mesh(me);o=bpy.data.objects.new('b',me);sc.collection.objects.link(o);o.location=c
    if rot:o.rotation_euler=rot
    for p in me.polygons:p.use_smooth=False
    return add(g,o,mat,grain,scale)
def poly(g,pts,y0,y1,mat,grain=0):       # x-z outline pushed out along y
    bm=bmesh.new();vs=[bm.verts.new((x,y0,z)) for x,z in pts];f=bm.faces.new(vs);r=bmesh.ops.extrude_face_region(bm,geom=[f]);bmesh.ops.translate(bm,vec=(0,y1-y0,0),verts=[e for e in r['geom'] if isinstance(e,bmesh.types.BMVert)]);bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
    bmesh.ops.bevel(bm,geom=bm.edges[:],offset=.002,segments=1,affect='EDGES')
    me=bpy.data.meshes.new('p');bm.to_mesh(me);o=bpy.data.objects.new('p',me);sc.collection.objects.link(o);return add(g,o,mat,grain)
def cyl(g,a,b,r,mat,r2=None,n=24,scale=.5):
    a,b=V(a),V(b);bm=bmesh.new();bmesh.ops.create_cone(bm,cap_ends=True,segments=n,radius1=r,radius2=r if r2 is None else r2,depth=(b-a).length)
    me=bpy.data.meshes.new('c');bm.to_mesh(me);o=bpy.data.objects.new('c',me);sc.collection.objects.link(o);o.location=(a+b)/2;o.rotation_euler=(b-a).to_track_quat('Z','Y').to_euler()
    for p in me.polygons:p.use_smooth=len(p.vertices)==4
    return add(g,o,mat,2,scale)
def sph(g,c,r,mat,n=64):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r,location=c,segments=n,ring_count=n//2);o=bpy.context.object
    for p in o.data.polygons:p.use_smooth=True
    return add(g,o,mat,'keep')
RX,RY,RZ=1.62,1.62,2.95;BZ=1.0;AZ=1.17;RB=.9309
# ---- room
for i in range(17):
    y=-RY+(i+.5)*2*RY/17;box('room',(0,y,-.02),(2*RX,2*RY/17-.006,.04),'dark',.004,scale=.9)
def wall(axis,s):
    n=16
    for i in range(n):
        q=-1.62+(i+.5)*3.24/n;w=3.24/n-.005;h=RZ
        if axis=='y':box('room' if s>0 else 'front_wall',(q,s*(RY+.02),h/2),(w,.04,h),'dark' if 0 else 'pine',.006,scale=1.1)
        else:
            if abs(q)<.11:       # slot for the telescope and lamp
                for a,b in((0,.93),(1.52,h)):box('room',(s*(RX+.02),q,(a+b)/2),(.04,w,b-a),'pine',.006,scale=1.1)
            else:box('room',(s*(RX+.02),q,h/2),(.04,w,h),'pine',.006,scale=1.1)
wall('y',1);wall('y',-1);wall('x',1);wall('x',-1)
for s in(1,-1):
    box('room',(s*(RX+.025),0,1.225),(.03,.42,.62),'dark',.004)
    for z in(.55,2.0):box('room',(s*(RX-.03),0,z),(.06,2*RY,.10),'dark',.006)
for z in(.55,2.0):box('room',(0,RY-.03,z),(2*RX,.06,.10),'dark',.006)
for x in(-RX+.05,RX-.05):box('room',(x,RY-.05,RZ/2),(.12,.12,RZ),'dark',.008)
for i in range(5):box('room',(-1.3+i*.65,0,RZ-.07),(.10,2*RY,.14),'dark',.01)
for i in range(12):box('room',(0,-RY+(i+.5)*2*RY/12,RZ+.02),(2*RX,2*RY/12-.006,.03),'pine',.003)
# a few plain things on the back wall
box('room',(-1.05,1.42,1.40),(.7,.26,.03),'dark');
for x in(-1.33,-.77):box('room',(x,1.45,1.31),(.03,.2,.15),'dark')
for x,h,r in((-1.25,.18,.045),(-1.1,.12,.055),(-.93,.22,.04)):cyl('room',(x,1.42,1.415),(x,1.42,1.415+h),r,'iron' if x>-1 else 'brass',r*.7)
box('room',(1.1,1.35,.22),(.62,.42,.44),'pine',.008);box('room',(1.1,1.35,.45),(.66,.46,.03),'dark',.005)
# ---- telescopes, lamps
for s in(1,-1):
    cyl('tel',(s*1.36,0,1.045),(s*1.95,0,1.075),.028,'brass',.034,40);cyl('tel',(s*1.33,0,1.0435),(s*1.38,0,1.046),.034,'brass',.034,40);cyl('tel',(s*1.52,0,1.053),(s*1.55,0,1.0545),.038,'brass',None,40)
    cyl('tel',(s*1.57,0,1.36),(s*1.67,0,1.38),.062,'brass',.07,40)
    cyl('lens',(s*1.558,0,1.358),(s*1.571,0,1.361),.052,'glass',.055,40)
# ---- case: 1.98 long, 14 cm deep
T=.016;yb=.07-T;L=.99;zb=.90;zt=1.245;zz=2.17;tw=.13
prof=[(-L,zb),(L,zb),(L,zt),(.34,zt+.02),(tw,1.62),(tw,zz),(-tw,zz),(-tw,1.62),(-.34,zt+.02),(-L,zt)]
poly('case',prof,yb,yb+T,'mahog');poly('panel',prof,-yb-T,-yb,'mahog')
for a,b in zip(prof,prof[1:]+prof[:1]):
    dx,dz=b[0]-a[0],b[1]-a[1];l=math.hypot(dx,dz);end=abs(abs(a[0])-L)<1e-6 and abs(a[0]-b[0])<1e-6
    if end:
        s=1 if a[0]>0 else -1       # leave an opening in each end for the lamp and telescope
        box('case',(a[0],0,zb+.035),(T,.14,.07),'mahog',.002);box('case',(a[0],0,zt-.02),(T,.14,.04),'mahog',.002)
        for y in(-.055,.055):box('case',(a[0],y,(zb+zt)/2),(T,.03,zt-zb),'mahog',.002)
    else:box('case',((a[0]+b[0])/2,0,(a[1]+b[1])/2),(l+T*.6,.14,T),'mahog',.002,rot=(0,-math.atan2(dz,dx),0))
box('case',(0,0,zz+.02),(.32,.19,.03),'mahog',.006);box('case',(0,0,zb-.02),(2.06,.18,.03),'mahog',.006)
for x in(-.8,.8):
    box('case',(x,0,zb-.075),(.10,.42,.08),'dark',.006)
    for y in(-.17,.17):box('case',(x,y,.42),(.075,.075,.62),'dark',.006);cyl('case',(x,y,.0),(x,y,.115),.016,'brass');cyl('case',(x,y,0),(x,y,.012),.045,'brass');cyl('case',(x,y,.07),(x,y,.085),.035,'brass',None,8)
    box('case',(x,0,.22),(.05,.34,.05),'dark',.004)
box('case',(0,.0,.60),(1.6,.05,.07),'dark',.006)
cyl('case',(0,0,zz+.03),(0,0,zz+.06),.03,'brass');cyl('case',(0,0,zz+.06),(0,0,zz+.085),.014,'brass')
for s in(1,-1):box('case',(s*.975,.012,1.115),(.004,.07,.022),'ivory',.0006)
# ---- arm
def armz(x):return .013*(1-abs(x)/.93)+.007
for s in(1,-1):
    cyl('arm',(0,0,AZ),(s*.93,0,AZ),.016,'pine',.007,20);cyl('arm',(s*RB,0,AZ),(s*RB,0,BZ),.0011,'silver',None,6);sph('arm',(s*RB,0,BZ),.0254,'lead',48)
    cyl('arm',(0,0,AZ+.13),(s*.92,0,AZ+.004),.0011,'silver',None,6);cyl('arm',(s*RB,0,AZ-.012),(s*RB,0,AZ+.012),.0095,'brass')
    cyl('arm',(s*.93,0,AZ),(s*.968,0,1.135),.002,'brass',None,8);box('arm',(s*.968,.004,1.132),(.003,.02,.016),'ivory',.0004)
cyl('arm',(0,0,AZ-.02),(0,0,AZ+.14),.010,'pine',.006);cyl('arm',(0,0,AZ-.024),(0,0,AZ+.026),.02,'brass')
cyl('wire',(0,0,AZ+.14),(0,0,zz+.04),.0010,'silver',None,8)
# ---- big balls on a turning beam (drawn for the beam along x)
box('wts',(0,0,2.42),(2.0,.075,.09),'dark',.006);cyl('wts',(0,0,2.36),(0,0,2.52),.05,'iron');cyl('wts',(0,0,2.52),(0,0,2.545),.21,'pine',None,56);cyl('wts',(0,0,2.55),(0,0,2.575),.21,'pine',None,56);cyl('wts',(0,0,2.54),(0,0,2.555),.19,'rope',None,56)
for s in(1,-1):
    cyl('wts',(s*RB,0,BZ+.14),(s*RB,0,2.40),.0085,'copper',None,16);cyl('wts',(s*RB,0,2.46),(s*RB,0,2.485),.022,'brass',None,8);sph('wts',(s*RB,0,BZ),.1524,'lead',96);cyl('wts',(s*RB,0,BZ+.146),(s*RB,0,BZ+.175),.022,'iron')
cyl('room',(0,0,2.55),(0,0,RZ-.05),.022,'iron')
for y in(.19,-.19):cyl('room',(0,y,2.547),(RX+.02,y,2.547),.007,'rope',None,10)
# ---- join, light-map uv, bake
OB={}
for g,l in G.items():
    bpy.ops.object.select_all(action='DESELECT')
    for o in l:o.select_set(True)
    bpy.context.view_layer.objects.active=l[0];bpy.ops.object.join();o=bpy.context.object;o.name=g;bpy.ops.object.transform_apply(location=True,rotation=True,scale=True);OB[g]=o
OB['wts'].rotation_euler=(0,0,math.radians(90))
LM=dict(room=2048,case=1024,panel=512,arm=512,wts=1024,tel=512)
for g,s in LM.items():
    o=OB[g];bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o
    uv=o.data.uv_layers.new(name='LM');o.data.uv_layers.active=uv;bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.uv.smart_project(angle_limit=1.15,island_margin=.0015 if s>1000 else .004);bpy.ops.object.mode_set(mode='OBJECT')
def area(loc,to,e,col,sx,sy=None):
    L=bpy.data.lights.new('L','AREA');L.energy=e;L.color=col;L.size=sx;L.shape='RECTANGLE';L.size_y=sy or sx;o=bpy.data.objects.new('L',L);o.location=loc;o.rotation_euler=(V(to)-V(loc)).to_track_quat('-Z','Y').to_euler();sc.collection.objects.link(o);return o
LG=dict(day=[area((-1.2,-1.5,2.3),(.2,.3,.9),60,(1,1,1),.8,1.2)],lamp=[area((s*1.55,0,1.36),(s*.6,0,1.03),14,(1,1,1),.09) for s in(1,-1)])
for m in MT.values():
    n=m.node_tree.nodes.new('ShaderNodeTexImage');n.name='B'
sc.render.bake.use_pass_direct=False;sc.render.bake.use_pass_indirect=True;sc.render.bake.use_pass_color=False;sc.render.bake.margin=6
for lg in LG:
    for k,l in LG.items():
        for o in l:o.hide_render=k!=lg
    for g,s in LM.items():
        # the box is drawn open in most shots, so bake with its front off, then the front itself
        OB['panel'].hide_render=g!='panel'
        t=time.time();im=bpy.data.images.new(f'{lg}_{g}',s,s,float_buffer=True);im.colorspace_settings.name='Non-Color'
        for m in MT.values():m.node_tree.nodes['B'].image=im;m.node_tree.nodes.active=m.node_tree.nodes['B']
        o=OB[g];bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o;bpy.ops.object.bake(type='DIFFUSE')
        a=np.empty(s*s*4,np.float32);im.pixels.foreach_get(a);a=a.reshape(s,s,4)[...,:3];np.save(f'lm/lm_{lg}_{g}.npy',a);print(lg,g,round(time.time()-t,1),a.mean(),np.percentile(a,99),flush=True)
OB['wts'].rotation_euler=(0,0,0)
for m in MT.values():m.node_tree.nodes.remove(m.node_tree.nodes['B'])
bpy.ops.object.select_all(action='DESELECT')
for g,o in OB.items():
    if g!='front_wall':
        o.select_set(True);o.data.uv_layers.active=o.data.uv_layers[0]
bpy.ops.export_scene.gltf(filepath=RT+'/web/m/shed.glb',use_selection=True,export_yup=True,export_apply=False,export_texcoords=True,export_normals=True,export_materials='EXPORT')
