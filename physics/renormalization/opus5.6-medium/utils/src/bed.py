import bpy,numpy as np,math
r=np.random.default_rng(3);bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene
def mat(n,c,ro):
    m=bpy.data.materials.new(n);m.use_nodes=True;t=m.node_tree;b=t.nodes['Principled BSDF'];b.inputs['Roughness'].default_value=ro
    no=t.nodes.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=r.uniform(3,9);no.inputs['Detail'].default_value=9
    oi=t.nodes.new('ShaderNodeObjectInfo');co=t.nodes.new('ShaderNodeTexCoord');va=t.nodes.new('ShaderNodeVectorMath');t.links.new(co.outputs['Object'],va.inputs[0]);t.links.new(oi.outputs['Location'],va.inputs[1]);t.links.new(va.outputs[0],no.inputs['Vector'])
    cr=t.nodes.new('ShaderNodeValToRGB');cr.color_ramp.elements[0].position=.3;cr.color_ramp.elements[1].position=.72;cr.color_ramp.elements[0].color=(*[x*.45 for x in c],1);cr.color_ramp.elements[1].color=(*[min(1,x*1.35) for x in c],1)
    t.links.new(no.outputs['Fac'],cr.inputs['Fac']);t.links.new(cr.outputs[0],b.inputs['Base Color']);bu=t.nodes.new('ShaderNodeBump');bu.inputs['Strength'].default_value=.25;t.links.new(no.outputs['Fac'],bu.inputs['Height']);t.links.new(bu.outputs[0],b.inputs['Normal']);return m
cols=[(.36,.30,.22),(.25,.24,.22),(.45,.40,.32),(.18,.17,.16),(.40,.27,.18),(.30,.33,.30),(.52,.49,.43),(.28,.21,.15),(.22,.25,.27)]
M=[mat(f'm{i}',c,.55) for i,c in enumerate(cols)]
me=[]
for k in range(14):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=4,radius=1);o=bpy.context.object;v=np.array([q.co[:] for q in o.data.vertices]);d=np.ones(len(v))
    for j in range(7):
        w=r.normal(size=3)*r.uniform(.7,2.2);d+=.085*np.sin(v@w+r.uniform(0,6.3))
    v*=d[:,None];o.data.vertices.foreach_set('co',v.ravel());o.data.shade_smooth();me.append(o.data);bpy.data.objects.remove(o)
LX,LY=16.,9.
def put(n,s0,s1,z0,z1):
    for i in range(n):
        s=s0*(s1/s0)**(r.random()**1.7);o=bpy.data.objects.new('p',me[r.integers(14)].copy() if 0 else me[r.integers(14)]);o.location=(r.uniform(-LX/2-.3,LX/2+.3),r.uniform(-LY/2-.3,LY/2+.3),r.uniform(z0,z1));o.scale=(s*r.uniform(.9,1.4),s*r.uniform(.8,1.1),s*r.uniform(.45,.7));o.rotation_euler=(r.uniform(-.3,.3),r.uniform(-.3,.3),r.uniform(0,6.3));sc.collection.objects.link(o)
        o.material_slots[0].link='OBJECT';o.material_slots[0].material=M[r.integers(len(M))]
for q in me:q.materials.append(M[0])
put(5200,.05,.16,-.1,.02);put(1500,.12,.36,-.08,.05);put(130,.35,.62,-.1,.02)
bpy.ops.mesh.primitive_plane_add(size=40,location=(0,0,-.12));bpy.context.object.data.materials.append(M[7])
s=bpy.data.lights.new('s','SUN');s.energy=3.6;s.angle=.05;o=bpy.data.objects.new('s',s);o.rotation_euler=(math.radians(38),math.radians(-24),0);sc.collection.objects.link(o)
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.55,.7,.9,1);w.node_tree.nodes['Background'].inputs[1].default_value=.6
c=bpy.data.cameras.new('c');c.type='ORTHO';c.ortho_scale=LX;o=bpy.data.objects.new('c',c);o.location=(0,0,10);sc.collection.objects.link(o);sc.camera=o
sc.render.engine='CYCLES';sc.cycles.samples=24;sc.cycles.use_denoising=True;sc.render.resolution_x=4096;sc.render.resolution_y=2304;sc.view_settings.view_transform='Standard';sc.render.filepath='/tmp/w/cache/bed.png';bpy.ops.render.render(write_still=True)
