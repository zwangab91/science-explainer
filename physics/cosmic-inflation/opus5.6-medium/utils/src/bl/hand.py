import sys;sys.path.insert(0,__file__.rsplit('/',1)[0])
from lib import *
import numpy as np
before=set(bpy.data.objects);bpy.ops.import_scene.gltf(filepath=__import__('os').getcwd()+'/inputs/hand.glb');new=[o for o in bpy.data.objects if o not in before]
arm=[o for o in new if o.type=='ARMATURE'][0];print([b.name for b in arm.data.bones])
hm=[o for o in new if o.type=='MESH' and len(o.data.vertices)>300];print([(o.name,len(o.data.vertices),[round(x,3) for x in o.dimensions]) for o in new if o.type=='MESH'])
for b in arm.data.bones:print(b.name,[round(x,3) for x in (arm.matrix_world@b.head_local)],[round(x,3) for x in (arm.matrix_world@b.tail_local)])
from mathutils import Matrix,Quaternion
bpy.context.view_layer.objects.active=arm
PB=arm.pose.bones
def chain(b):
    f=b.split('-')[0];O=[n.name for n in PB if n.name.startswith(f)];return O[O.index(b):]
def app(b,Q):
    bpy.context.view_layer.update();W=arm.matrix_world;N=chain(b);M={n:(W@PB[n].matrix).copy() for n in N};h=M[b].translation.copy();R=Matrix.Translation(h)@Q@Matrix.Translation(-h)
    for n in N:PB[n].matrix=W.inverted()@(R@M[n]);bpy.context.view_layer.update()
def rot(b,axis,ang):app(b,Matrix.Rotation(math.radians(ang),4,V(axis)));return
def _old(b,axis,ang):
    # turn a bone (and everything after it) about a world axis through its own head
    bpy.context.view_layer.update();W=arm.matrix_world;M=W@PB[b].matrix;h=M.translation.copy();R=Matrix.Translation(h)@Matrix.Rotation(math.radians(ang),4,V(axis))@Matrix.Translation(-h);PB[b].matrix=W.inverted()@(R@M);bpy.context.view_layer.update()
def head(b):bpy.context.view_layer.update();return (arm.matrix_world@PB[b].matrix).translation.copy()
def aim(b,nxt,d):
    a=(head(nxt)-head(b)).normalized();q=a.rotation_difference(V(d).normalized());return app(b,q.to_matrix().to_4x4());bpy.context.view_layer.update();W=arm.matrix_world;M=W@PB[b].matrix;h=M.translation.copy();PB[b].matrix=W.inverted()@(Matrix.Translation(h)@q.to_matrix().to_4x4()@Matrix.Translation(-h)@M);bpy.context.view_layer.update()
for i,f in enumerate(['index','middle','ring','pinky']):
    s=1
    for b,a in(('proximal',80+2*i),('intermediate',102),('distal',62)):rot(f'{f}-finger-phalanx-{b}',(0,1,0),s*a)
aim('thumb-metacarpal','thumb-phalanx-proximal',(-.18,.62,-.55));aim('thumb-phalanx-proximal','thumb-phalanx-distal',(0,1,-.18));aim('thumb-phalanx-distal','thumb-tip',(.03,1,.02))
skin=mat('skin',(.44,.245,.17),.56,bump=(420,.06,5));b=skin.node_tree.nodes['Principled BSDF'];b.subsurface_method='BURLEY';b.inputs['Subsurface Weight'].default_value=.35;b.inputs['Subsurface Radius'].default_value=(1,.35,.2);b.inputs['Subsurface Scale'].default_value=.004
for o in new:
    if o.type=='MESH' and o.name.startswith('Ico'):o.hide_render=True
H=hm[0];H.data.materials.clear();H.data.materials.append(skin);
import bmesh
bm=bmesh.new();bm.from_mesh(H.data);bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=2e-5);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);print('verts',len(H.data.vertices),'->',len(bm.verts));bm.to_mesh(H.data);bm.free()
try:
    H.data.normals_split_custom_set([(0,0,0)]*len(H.data.loops))
except Exception as e:print(e)
m=H.modifiers.new('s','SUBSURF');m.levels=m.render_levels=2
for p in H.data.polygons:p.use_smooth=True
cloth=mat('cloth',(.025,.035,.055),.95,bump=(900,.5,3))
w=head('wrist');lathe([(.036,-.30),(.036,-.02),(.0385,-.004),(.0385,.004),(.036,.006),(.033,.0),(.033,-.02)],(0,0,0),cloth)
sl=bpy.context.scene.collection.objects[-1];sl.scale=(.85,1.1,1);sl.rotation_euler=(math.pi,0,0);sl.location=(w.x-.002,w.y-.001,w.z+.0)
sc.render.film_transparent=True
tip=head('thumb-tip');mid=head('thumb-phalanx-distal');print('thumb',mid,tip)
vw=A.get('v','a')
az=math.radians(float(A.get('az',-22)));el=math.radians(float(A.get('el',14)));eye=V((.01,.03,-.03))+float(A.get('dist',.5))*V((math.sin(az)*math.cos(el),math.sin(el),math.cos(az)*math.cos(el)))
# view up is +y
camd=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',camd);sc.collection.objects.link(co);sc.camera=co;tg=V((w.x-.005,.035,-.03));z=(eye-tg).normalized();x=V((0,1,0)).cross(z).normalized();y=z.cross(x);co.matrix_world=Matrix((( x.x,y.x,z.x,eye.x),(x.y,y.y,z.y,eye.y),(x.z,y.z,z.z,eye.z),(0,0,0,1)));camd.sensor_width=36;camd.clip_start=.01
D=(eye-tip).length;camd.lens=36/(2*math.tan(math.radians(float(A.get('fov',40)))/2));print('eye-thumb distance',D)
sc.render.resolution_x=sc.render.resolution_y=int(1400*Q)
def area(l,e,col,s): light('AREA',l,e,col,s,to=tg)
area((-.5,.8,-.6),9,(1,.72,.5),.5);area((.7,.45,.25),2.2,(.45,.6,1),.5);area((-.2,.9,.7),1.6,(1,.8,.65),.8)
sc.render.image_settings.color_mode='RGBA';sc.render.filepath=__import__('os').getcwd()+'/bl/t/hand.exr';bpy.ops.render.render(write_still=True)
im=bpy.data.images.load(sc.render.filepath);n=im.size[0];a=np.empty(n*n*4,np.float32);im.pixels.foreach_get(a);a=a.reshape(n,n,4)[::-1];np.save('a/hand.npy',a.astype('f2'))
from PIL import Image
r=a[...,:3]+(1-a[...,3:])*.12;Image.fromarray((np.clip(r,0,1)**(1/2.2)*255).astype('u1')).save('bl/log/hand.jpg')
from bpy_extras.object_utils import world_to_camera_view as wc
print('proj tip',wc(sc,co,tip),'mid',wc(sc,co,mid))
