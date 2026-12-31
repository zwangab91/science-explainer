"""Light of the hall, stored at the grid points: python3 bake.py sky|sun samples -> bake_<k>.npy (irradiance / pi-free diffuse light)"""
import bpy,numpy as np,sys,math,time
k=sys.argv[1];S=int(sys.argv[2]);d=np.load('hall.npz');V,F,M=d['V'],d['F'],d['M']
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;sc.render.engine='CYCLES';sc.cycles.device='CPU';sc.cycles.samples=S;sc.render.threads_mode='FIXED';sc.render.threads=int(sys.argv[3]) if len(sys.argv)>3 else 4
sc.cycles.max_bounces=8;sc.cycles.diffuse_bounces=7;sc.cycles.use_adaptive_sampling=False;sc.cycles.caustics_reflective=False
me=bpy.data.meshes.new('h');keep=M!=5
me.from_pydata(V.tolist(),[],F[keep].tolist());ob=bpy.data.objects.new('h',me);sc.collection.objects.link(ob)
me.polygons.foreach_set('use_smooth',np.ones(keep.sum(),bool));me.polygons.foreach_set('material_index',M[keep].astype('i4'))
for i,c in enumerate([(.72,.66,.56),(.52,.49,.44),(.74,.68,.58),(.55,.40,.18),(.25,.13,.06),(0,0,0),(.42,.40,.38),(.06,.05,.04),(.72,.66,.56)]):
    m=bpy.data.materials.new(str(i));m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=1;b.inputs['Specular IOR Level'].default_value=0;me.materials.append(m)
me.update();w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(0,0,0,1)
def area(p,dr,sx,sy,e,c=(1,1,1)):
    l=bpy.data.lights.new('a','AREA');l.shape='RECTANGLE';l.size=sx;l.size_y=sy;l.energy=e*sx*sy;l.color=c;o=bpy.data.objects.new('a',l);sc.collection.objects.link(o);from mathutils import Vector as W;o.location=p;o.rotation_euler=W(dr).to_track_quat('-Z','Y').to_euler();o.visible_camera=False
if k=='sky':
    for i in range(16):
        a=2*math.pi*(i+.5)/16;area((11.45*math.cos(a),11.45*math.sin(a),33.2),(-math.cos(a),-math.sin(a),0),2.2,8,30,(.86,.93,1.))
    for i in range(4):
        a=math.pi/2*i;area((36.75*math.cos(a),36.75*math.sin(a),11.8),(-math.cos(a),-math.sin(a),0),7.6,12,30,(.86,.93,1.))
        for g in(-1,1):       # daylight that reaches the side aisles from chapels we do not see
            for x in(19.4,28.):q=np.array([x*math.cos(a)-g*13.2*math.sin(a),x*math.sin(a)+g*13.2*math.cos(a)]);area((q[0],q[1],11.6),(g*math.sin(a),-g*math.cos(a),-.6),6,1.0,14,(1.,.93,.82))
    for i in range(8):a=2*math.pi*i/8;area((6.6*math.cos(a),6.6*math.sin(a),54.0),(-.5*math.cos(a),-.5*math.sin(a),1),2,1.2,26,(1,.95,.86))
else:
    l=bpy.data.lights.new('s','SUN');l.energy=math.pi*1.;l.angle=.0093;o=bpy.data.objects.new('s',l);sc.collection.objects.link(o)
    from mathutils import Vector as W
    az,el=map(math.radians,(SUN:=(196,30)));s=W((math.sin(az)*math.cos(el),math.cos(az)*math.cos(el),math.sin(el)));o.rotation_euler=(-s).to_track_quat('-Z','Y').to_euler()
ca=me.color_attributes.new('bk','FLOAT_COLOR','POINT');me.color_attributes.active_color=ca;ob.select_set(True);bpy.context.view_layer.objects.active=ob;t=time.time()
sc.render.bake.target='VERTEX_COLORS';sc.render.bake.use_pass_color=False;sc.render.bake.use_pass_direct=k=='sky';sc.render.bake.use_pass_indirect=True
bpy.ops.object.bake(type='DIFFUSE',pass_filter={'DIRECT','INDIRECT'} if k=='sky' else {'INDIRECT'},target='VERTEX_COLORS',use_clear=True)
a=np.zeros(len(V)*4,'f4');ca.data.foreach_get('color',a);np.save(f'bake_{k}.npy',a.reshape(-1,4)[:,:3]);print(k,time.time()-t,a.reshape(-1,4)[:,:3].mean(0),np.percentile(a.reshape(-1,4)[:,1],[5,50,95,99.9]))
