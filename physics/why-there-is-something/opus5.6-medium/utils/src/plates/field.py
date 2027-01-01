# endless rows of empty glass boxes (one billion grains each), one single grain. metres
import bpy,math,sys,random
from mathutils import Vector
out,W,H,spp,TH=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5])
src=open('box.py').read().split('# table: dark walnut')[0].replace("for x,m,sd in((-GAP/2-.02,MG,0),(GAP/2+.02,MB,9)): tub(x);sand(x,m,sd)","")
sys.argv=['box.py',out,'0','base',str(W),str(H),str(spp),str(TH)];exec(src)
c.max_bounces=16;c.transmission_bounces=14
q=tub(0);S.collection.objects.unlink(q)
sp=1.15
em=bpy.data.materials.new('rim');em.use_nodes=True;bb_=em.node_tree.nodes['Principled BSDF'];bb_.inputs['Base Color'].default_value=(.5,.7,.9,1);bb_.inputs['Emission Color'].default_value=(.42,.66,1,1);bb_.inputs['Emission Strength'].default_value=.55
q.data.materials.append(em)
for p in q.data.polygons:
    if p.index in(5,6,7,8): p.material_index=1
for j in range(0,150):
    y=j*sp
    n=int(4+ (y+3.4)*.66/sp)
    for i in range(-n,n+1):
        o=bpy.data.objects.new('t',q.data);S.collection.objects.link(o);o.location=((i+.5)*sp,y,0)
fm,N,K,b=mat('floor');b.inputs['Base Color'].default_value=(.020,.024,.034,1);b.inputs['Roughness'].default_value=.28
bpy.ops.mesh.primitive_plane_add(size=6000,location=(0,0,0));bpy.context.object.data.materials.append(fm)
def area(loc,tgt,sx,sy,col,p):
    l=bpy.data.lights.new('a','AREA');l.shape='RECTANGLE';l.size=sx;l.size_y=sy;l.color=col;l.energy=p;o=bpy.data.objects.new('a',l);S.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler();o.visible_camera=False;return o
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;N=w.node_tree.nodes;K=w.node_tree.links;bg=N['Background'];tc=N.new('ShaderNodeTexCoord');s=N.new('ShaderNodeSeparateXYZ');cr=N.new('ShaderNodeValToRGB');K.new(tc.outputs['Generated'],s.inputs[0]);K.new(s.outputs['Z'],cr.inputs[0]);K.new(cr.outputs[0],bg.inputs[0]);e=cr.color_ramp.elements;e[0].position=0;e[0].color=(.035,.05,.095,1);e[1].position=.32;e[1].color=(.006,.009,.022,1);z=e.new(.07);z.color=(.018,.027,.06,1);bg.inputs[1].default_value=1.
area((-14,20,16),(0,12,0),12,8,(1,.86,.66),800);area((12,2,9),(0,6,0),6,6,(.6,.75,1),700)
cam=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',cam);S.collection.objects.link(co);S.camera=co;cam.sensor_width=36;cam.clip_end=900
P=(0,-3.4,1.9);G=(0,6,.15);cam.lens=30;co.location=P;d=Vector(G)-Vector(P);co.rotation_euler=d.to_track_quat('-Z','Y').to_euler()
S.view_layers[0].use_pass_mist=False
S.render.filepath=out;bpy.ops.render.render(write_still=True)
