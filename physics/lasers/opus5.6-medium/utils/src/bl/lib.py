import bpy,math,sys,random,os,numpy as np
SRC=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));PLATES=os.environ.get('PLATES',SRC+'/web/a');os.makedirs(PLATES,exist_ok=True);os.makedirs(SRC+'/bl/o',exist_ok=True)
from mathutils import Vector as V
A=dict(x.split('=') for x in sys.argv[1:] if '=' in x);Q=float(A.get('q',1));SMP=int(A.get('s',96))
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene;sc.render.engine='CYCLES';c=sc.cycles;c.device='CPU';c.samples=SMP;c.use_denoising=True;c.adaptive_threshold=.03
c.max_bounces=10;c.transmission_bounces=10;c.transparent_max_bounces=12;c.sample_clamp_indirect=6;c.caustics_refractive=False;c.caustics_reflective=False
sc.render.resolution_x=int(2560*Q);sc.render.resolution_y=int(1440*Q);sc.render.resolution_percentage=100;sc.render.threads_mode='FIXED';sc.render.threads=int(A.get('t',4))
sc.view_settings.view_transform='Raw';sc.render.image_settings.file_format='OPEN_EXR';sc.render.image_settings.color_depth='16'
sc.world=bpy.data.worlds.new('w');sc.world.use_nodes=True;BG=sc.world.node_tree.nodes['Background'];BG.inputs[0].default_value=(0,0,0,1)
def bg(col,s=1):BG.inputs[0].default_value=(*col,1);BG.inputs[1].default_value=s
def mat(n,col=(.8,.8,.8),r=.5,m=0,tr=0,ior=1.45,em=None,es=0,coat=0,bump=None,tex=None,noise=None):
    M=bpy.data.materials.new(n);M.use_nodes=True;N=M.node_tree;b=N.nodes['Principled BSDF'];I=b.inputs
    I['Base Color'].default_value=(*col,1);I['Roughness'].default_value=r;I['Metallic'].default_value=m;I['Transmission Weight'].default_value=tr;I['IOR'].default_value=ior;I['Coat Weight'].default_value=coat
    if em:I['Emission Color'].default_value=(*em,1);I['Emission Strength'].default_value=es
    if bump:
        sc_,st,det=bump;t=N.nodes.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=sc_;t.inputs['Detail'].default_value=det;tc=N.nodes.new('ShaderNodeTexCoord');N.links.new(tc.outputs['Object'],t.inputs['Vector'])
        B=N.nodes.new('ShaderNodeBump');B.inputs['Strength'].default_value=st;B.inputs['Distance'].default_value=.02;N.links.new(t.outputs[0],B.inputs['Height']);N.links.new(B.outputs[0],I['Normal'])
    if noise:
        s,c1,c2,sx=noise;t=N.nodes.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=s;t.inputs['Detail'].default_value=6;tc=N.nodes.new('ShaderNodeTexCoord');mp=N.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=sx;N.links.new(tc.outputs['Object'],mp.inputs[0]);N.links.new(mp.outputs[0],t.inputs['Vector'])
        r_=N.nodes.new('ShaderNodeValToRGB');r_.color_ramp.elements[0].position=.3;r_.color_ramp.elements[1].position=.7;r_.color_ramp.elements[0].color=(*c1,1);r_.color_ramp.elements[1].color=(*c2,1);N.links.new(t.outputs[0],r_.inputs[0]);N.links.new(r_.outputs[0],I['Base Color'])
    if tex:
        t=N.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(tex);N.links.new(t.outputs[0],I['Base Color'])
    return M
def _m(o,M,smooth=True):
    if M:o.data.materials.append(M)
    if smooth and o.type=='MESH':
        for p in o.data.polygons:p.use_smooth=True
    return o
def bevel(o,w,s=3):
    b=o.modifiers.new('b','BEVEL');b.width=w;b.segments=s;b.limit_method='ANGLE';return o
def cube(loc,size,M,rot=(0,0,0),bv=0):
    bpy.ops.mesh.primitive_cube_add(size=1,location=loc,rotation=rot);o=bpy.context.object;o.scale=size;bpy.ops.object.transform_apply(location=False,rotation=False);_m(o,M,bv>0)
    if bv:bevel(o,bv)
    return o
def cyl(loc,r,h,M,rot=(0,0,0),bv=0,v=96,r2=None):
    if r2 is None:bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=h,location=loc,rotation=rot,vertices=v)
    else:bpy.ops.mesh.primitive_cone_add(radius1=r,radius2=r2,depth=h,location=loc,rotation=rot,vertices=v)
    o=_m(bpy.context.object,M)
    if bv:bevel(o,bv)
    else:
        e=o.modifiers.new('e','EDGE_SPLIT');e.split_angle=.6
    return o
def sph(loc,r,M,s=(1,1,1),seg=64):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r,location=loc,segments=seg,ring_count=seg//2);o=bpy.context.object;o.scale=s;return _m(o,M)
def mesh(n,v,f,M,smooth=True):
    m=bpy.data.meshes.new(n);m.from_pydata(v,[],f);m.update();o=bpy.data.objects.new(n,m);sc.collection.objects.link(o);return _m(o,M,smooth)
def tube(pts,r,M,cyc=False):
    cu=bpy.data.curves.new('c','CURVE');cu.dimensions='3D';cu.bevel_depth=r;cu.bevel_resolution=6;s=cu.splines.new('POLY');s.points.add(len(pts)-1)
    for p,q in zip(s.points,pts):p.co=(*q,1)
    s.use_cyclic_u=cyc;s.use_smooth=True;o=bpy.data.objects.new('t',cu);cu.materials.append(M);cu.use_fill_caps=True;sc.collection.objects.link(o);return o
def lathe(prof,loc,M,axis='z',n=96):
    v=[];f=[]
    for i in range(n):
        a=2*math.pi*i/n
        for r,z in prof:
            v.append((r*math.cos(a),r*math.sin(a),z) if axis=='z' else (z,r*math.cos(a),r*math.sin(a)))
    k=len(prof)
    for i in range(n):
        for j in range(k-1):f.append((i*k+j,((i+1)%n)*k+j,((i+1)%n)*k+j+1,i*k+j+1))
    o=mesh('l',v,f,M);o.location=loc;return o
def light(kind,loc,e,col=(1,1,1),size=1,to=None,spot=.8,blend=.5,sy=None):
    L=bpy.data.lights.new('L',kind);L.energy=e;L.color=col;o=bpy.data.objects.new('L',L);o.location=loc;sc.collection.objects.link(o)
    if kind=='AREA':
        L.size=size
        if sy:L.shape='RECTANGLE';L.size_y=sy
    elif kind=='SUN':L.angle=size
    else:L.shadow_soft_size=size
    if kind=='SPOT':L.spot_size=spot;L.spot_blend=blend
    if to is not None:o.rotation_euler=(V(to)-V(loc)).to_track_quat('-Z','Y').to_euler()
    return o
def camera(loc,to,lens=50,f=None,foc=None):
    d=bpy.data.cameras.new('c');d.lens=lens;d.clip_end=5000;d.clip_start=.01;o=bpy.data.objects.new('c',d);o.location=loc;o.rotation_euler=(V(to)-V(loc)).to_track_quat('-Z','Y').to_euler();sc.collection.objects.link(o);sc.camera=o
    if f:d.dof.use_dof=True;d.dof.aperture_fstop=f;d.dof.focus_distance=(V(foc or to)-V(loc)).length
    return o
def proj(p):
    from bpy_extras.object_utils import world_to_camera_view as w;bpy.context.view_layer.update();q=w(sc,sc.camera,V(p));return round(q.x,4),round(1-q.y,4)
def show(objs,on):
    for o in objs:o.hide_render=not on
def render(name):
    if A.get('only') and name not in A['only'].split(','):return
    sc.render.filepath=f'{SRC}/bl/o/{name}.exr';bpy.ops.render.render(write_still=True)
    im=bpy.data.images.load(sc.render.filepath);w,h=im.size;a=np.empty(w*h*4,np.float32);im.pixels.foreach_get(a);a=np.maximum(np.nan_to_num(a.reshape(h,w,4)[::-1,:,:3]),0)
    s=float(max(.02,min(np.percentile(a.max(2),99.7)*1.3,a.max(),float(A.get('smax',1e9)))));s=float(A['sfix']) if name=='desk_bulb' and 'sfix' in A else s;e=a/s;e=(e/np.maximum(1,e.max(2,keepdims=True)) if name.startswith('desk') else np.clip(e,0,1))**(1/2.2)*255   # desk stills keep the colour of over-bright spots; the others were made with a plain clip
    e=e+np.random.rand(h,w,1);from PIL import Image
    Image.fromarray(np.clip(e,0,255).astype(np.uint8)).save(f'{PLATES}/{name}.png')
    import json,os,fcntl
    with open(PLATES+'/plates.lock','w') as lk:
        fcntl.flock(lk,2);p=PLATES+'/plates.json';d=json.load(open(p)) if os.path.exists(p) else {};d[name]=s;json.dump(d,open(p,'w'))
    print('DONE',name,s,flush=True)
