# Cavendish at the eyepiece: two Microsoft Rocketbox people (MIT) combined (suit of one, head of the other), posed on a stool,
# recoloured as an 18th-century violet suit, with a modelled wig, cocked hat and coat tails -> web/m/man.glb
import bpy,bmesh,math,sys,os,numpy as np
from mathutils import Vector as V, Matrix as M, Quaternion as Q
from PIL import Image,ImageFilter
RT=os.path.dirname(os.path.abspath(__file__));I=RT+'/in/rocketbox/'
L=lambda x,y,z:V((y,-x,z))          # figure's own axes (x forward, y to his left, z up) -> file axes (he faces -Y)
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;bpy.ops.preferences.addon_enable(module='io_scene_fbx')
def aim(ar,b,to,d):                 # turn bone b so that the line from it to `to` points along d
    p=ar.pose.bones[b];W=ar.matrix_world;h=W@p.head;c=(W@ar.pose.bones[to].head)-h;R=c.rotation_difference(d).to_matrix().to_4x4();p.matrix=W.inverted()@(M.Translation(h)@R@M.Translation(-h)@W@p.matrix);bpy.context.view_layer.update()
def spin(ar,b,ax,deg):              # turn bone b about a world axis
    p=ar.pose.bones[b];W=ar.matrix_world;h=W@p.head;p.matrix=W.inverted()@(M.Translation(h)@M.Rotation(math.radians(deg),4,ax)@M.Translation(-h)@W@p.matrix);bpy.context.view_layer.update()
def pos(ar,b):return ar.matrix_world@ar.pose.bones[b].head
def ik(ar,a,b,c,t,pole):
    s=pos(ar,a);l1=(pos(ar,b)-s).length;l2=(pos(ar,c)-pos(ar,b)).length;d=t-s;D=min(d.length,(l1+l2)*.995);d.normalize();x=(l1*l1-l2*l2+D*D)/2/D;y=math.sqrt(max(0,l1*l1-x*x));p=(pole-s);p=(p-d*p.dot(d)).normalized();e=s+d*x+p*y;aim(ar,a,b,e-s);aim(ar,b,c,s+d*D-e)
B='Bip01 '
def pose(ar):
    f=1.0;X=V((1,0,0));bpy.context.view_layer.update()
    for b,a in(('Pelvis',14),('Spine',12),('Spine1',12),('Spine2',12),('Neck',4),('Head',-48)):spin(ar,B+b,X,a)
    e=pos(ar,B+'REye');t=L(.262,0,1.128);dz=t-e;p=ar.pose.bones[B+'Pelvis'];W=ar.matrix_world;p.matrix=W.inverted()@M.Translation(dz)@W@p.matrix;bpy.context.view_layer.update()
    print('hip',pos(ar,B+'Pelvis'),'eye',pos(ar,B+'REye'),'head',pos(ar,B+'Head'))
    h=pos(ar,B+'Pelvis')
    for s,k in(('R',-1),('L',1)):
        an=L(.12 if k>0 else .20,k*.15,.112);ik(ar,B+s+' Thigh',B+s+' Calf',B+s+' Foot',an,L(1.2,k*.32,.9));aim(ar,B+s+' Foot',B+s+' Toe0',L(1,k*.25,-.62))
    ik(ar,B+'R UpperArm',B+'R Forearm',B+'R Hand',L(.40,-.090,1.064),L(.25,-.75,.2));aim(ar,B+'R Hand',B+'R Finger1',L(.55,.35,.62))
    for n in'1234':
        ax=(pos(ar,B+'R Hand')-pos(ar,B+'R Finger'+n)).cross(V((1,0,.2)))
        spin(ar,B+'R Finger'+n,L(1,0,0),-28);spin(ar,B+'R Finger'+n+'1',L(1,0,0),-40)
    kn=pos(ar,B+'L Calf');ik(ar,B+'L UpperArm',B+'L Forearm',B+'L Hand',kn+L(-.085,.015,.085),L(-.2,.8,.5));aim(ar,B+'L Hand',B+'L Finger1',L(1,-.12,-.30))
def load(f):
    s=set(bpy.data.objects);bpy.ops.import_scene.fbx(filepath=f);n=[o for o in bpy.data.objects if o not in s];return[o for o in n if o.type=='ARMATURE'][0],[o for o in n if o.type=='MESH'][0]
cl=np.asarray(Image.open(I+'m015_body_color.tga').convert('RGB'),float)/255;lum=cl.mean(2)
parts=[]
def take(f,keep):
    ar,o=load(f);ob=o.data;hr=(ar.matrix_world@ar.data.bones[B+'Head'].matrix_local);pose(ar);hp=ar.matrix_world@ar.pose.bones[B+'Head'].matrix
    gn=[g.name for g in o.vertex_groups];own=[gn[max(v.groups,key=lambda g:g.weight).group] if v.groups else '' for v in ob.vertices]
    rest=[o.matrix_world@v.co for v in ob.vertices]
    if keep=='body':                # trouser legs become stockings: draw the cloth in round the shin
        iw=o.matrix_world.inverted()
        for v,w,q in zip(ob.vertices,own,rest):
            if 'Calf' in w:
                u=min(1,max(0,(.50-q.z)/.10));k=1-(.36-.16*max(0,1-abs(q.z-.34)/.12))*u;s_=1 if q.x>0 else -1;f=(q.z-.102)/.395;ax=(s_*(.117-.008*f),.015-.031*f);v.co=iw@V((ax[0]+(q.x-ax[0])*k,ax[1]+(q.y-ax[1])*k,q.z))
    bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o
    for m in list(o.modifiers):bpy.ops.object.modifier_apply(modifier=m.name)
    ix=[i for i,m in enumerate(ob.materials) if keep in m.name][0];ca=ob.color_attributes.new('Col','FLOAT_COLOR','CORNER');uv=ob.uv_layers.active.data
    for p in ob.polygons:
        for li in p.loop_indices:
            w=own[ob.loops[li].vertex_index];c=(1,1,1)
            if keep=='body':
                u=uv[li].uv;r=rest[ob.loops[li].vertex_index];l=lum[int((1-u[1])%1*2047),int(u[0]%1*2047)]
                c=COAT
                if 'Hand' in w or 'Finger' in w:c=(1,1,1)
                elif 'Foot' in w or 'Toe' in w:c=SHOE
                elif 'Calf' in w and r.z<.47:c=STOCK
                elif 'Calf' in w or 'Thigh' in w:c=BREECH
            ca.data[li].color=(*c,1)
    bm=bmesh.new();bm.from_mesh(ob);bmesh.ops.delete(bm,geom=[q for q in bm.faces if q.material_index!=ix],context='FACES');bm.to_mesh(ob);bm.free()
    mw=o.matrix_world.copy();o.parent=None;o.matrix_world=mw;ar.hide_set(True);return o,hp@hr.inverted()
COAT=(.105,.052,.095);BREECH=(.085,.045,.080);STOCK=(.74,.70,.61);SHOE=(.014,.012,.012);HAIR=(.50,.48,.44);HAT=(.014,.013,.015);RIB=(.012,.011,.013)
body,_=take(I+'b04.fbx','body');head,HM=take(I+'b07.fbx','head')
# cloth texture: only the folds and weave (vertex colours give the dye); hands and shirt keep their photographed colours
im=Image.fromarray((lum*255).astype(np.uint8));bl=np.asarray(im.filter(ImageFilter.GaussianBlur(60)),float)/255;fo=np.clip(.80*lum/(bl+.02),.25,1.0)
sat=cl.max(2)-cl.min(2);sk=np.asarray(Image.fromarray(((sat>.13)*255).astype(np.uint8)).filter(ImageFilter.MedianFilter(9)),float)[...,None]/255;yy=np.arange(2048)[:,None,None]/2048;sk=sk*(yy>.80)
bc=fo[...,None]*(1-sk)+cl*sk;os.makedirs('/tmp/man',exist_ok=True);Image.fromarray((bc*255).astype(np.uint8)).resize((1024,1024),Image.LANCZOS).save('/tmp/man/body.jpg',quality=93)
Image.open(I+'m018_head_color.tga').convert('RGB').resize((1024,1024),Image.LANCZOS).save('/tmp/man/head.jpg',quality=94)
for a,b in(('m015_body_normal','body_n'),('m018_head_normal','head_n')):Image.open(I+a+'.tga').convert('RGB').resize((1024,1024),Image.LANCZOS).save(f'/tmp/man/{b}.jpg',quality=94)
def mat(n,tex,nm,rough):
    m=bpy.data.materials.new(n);m.use_nodes=True;N=m.node_tree.nodes;K=m.node_tree.links;b=[x for x in N if x.type=='BSDF_PRINCIPLED'][0];b.inputs['Roughness'].default_value=rough;b.inputs['Metallic'].default_value=0;m.use_backface_culling=False
    c=N.new('ShaderNodeVertexColor');c.layer_name='Col'
    if tex:
        t=N.new('ShaderNodeTexImage');t.image=bpy.data.images.load(f'/tmp/man/{tex}.jpg');x=N.new('ShaderNodeMix');x.data_type='RGBA';x.blend_type='MULTIPLY';x.inputs[0].default_value=1;K.new(t.outputs[0],x.inputs[6]);K.new(c.outputs[0],x.inputs[7]);K.new(x.outputs[2],b.inputs['Base Color'])
        q=N.new('ShaderNodeTexImage');q.image=bpy.data.images.load(f'/tmp/man/{nm}.jpg');q.image.colorspace_settings.name='Non-Color';z=N.new('ShaderNodeNormalMap');K.new(q.outputs[0],z.inputs[1]);K.new(z.outputs[0],b.inputs['Normal'])
    else:K.new(c.outputs[0],b.inputs['Base Color'])
    return m
def setm(o,m):o.data.materials.clear();o.data.materials.append(m)
def paint(o,fn):
    a=o.data.color_attributes.get('Col') or o.data.color_attributes.new('Col','FLOAT_COLOR','CORNER')
    for l in o.data.loops:a.data[l.index].color=(*(fn(o.data.vertices[l.vertex_index].co) if callable(fn) else fn),1)
hv=np.array([(o_:=v.co) and tuple(head.matrix_world@v.co) for v in head.data.vertices]);print('head',hv.min(0),hv.max(0))
mb,mh,mp=mat('body','body','body_n',.86),mat('head','head','head_n',.62),mat('plain',None,None,.85);setm(body,mb);setm(head,mh);EX=[body,head]
def new(bm,name,col,mt=mp):
    me=bpy.data.meshes.new(name);bm.to_mesh(me);bm.free();o=bpy.data.objects.new(name,me);sc.collection.objects.link(o);paint(o,col);setm(o,mt);EX.append(o);return o
# wig: smooth volume with combed ridges, two side rolls and a tied tail (upright head axes, then carried by the head's own turn)
P=[]
def cap(a,b,r0,r1,n=14):
    a,b=V(a),V(b)
    for i in range(n):P.append((a.lerp(b,i/(n-1)),r0+(r1-r0)*i/(n-1),1))
P.append((V((-.006,0,1.715)),.105,.90));P.append((V((-.026,0,1.668)),.092,.94));cap((-.085,0,1.64),(-.115,0,1.56),.036,.026);cap((-.115,0,1.55),(-.135,0,1.36),.027,.013)
for s in(1,-1):
    for k in range(2):cap((-.055,s*.086,1.676-.036*k),(.020,s*.087,1.680-.036*k),.0175,.0175)
for o in bpy.data.objects:o.select_set(False)
mbs=[]
for c,r,sy in P:bpy.ops.mesh.primitive_uv_sphere_add(radius=r,location=c,segments=24,ring_count=14);o=bpy.context.object;o.scale=(1,sy,1);mbs.append(o)
for o in mbs:o.select_set(True)
bpy.context.view_layer.objects.active=mbs[0];bpy.ops.object.join();w=bpy.context.object;bpy.ops.object.transform_apply(location=True)
r=w.modifiers.new('r','REMESH');r.mode='VOXEL';r.voxel_size=.0045;s=w.modifiers.new('s','SMOOTH');s.iterations=5;bpy.ops.object.convert(target='MESH')
for v,n in[(v,v.normal.copy()) for v in w.data.vertices]:
    c=v.co;v.co+=n*.0016*math.sin((math.atan2(c.y,c.z-1.62) if c.x>-.10 else c.y*18)*46)
T=HM@M(((0,1,0,0),(-1,0,0,0),(0,0,1,0),(0,0,0,1)))
def tint(p):
    return RIB if (p.x<-.085 and 1.545<p.z<1.572) else HAIR
paint(w,tint);setm(w,mp);w.data.transform(T);EX.append(w)
# keep the wig off the face: his own hair shows only at the temples
bm=bmesh.new();n=96;R=[]
for j in range(12):
    f=j/11;ring=[]
    for i in range(n):
        a=2*math.pi*i/n;fold=(.5+.5*math.cos(3*(a-math.pi)))**1.15;rr=.107+.118*f*(1-.62*f*(1-fold));z=.012+.108*(f**1.5)*(1-fold)-.012*f;ring.append(bm.verts.new((rr*math.cos(a)*1.10,rr*math.sin(a)*.93,z)))
    R.append(ring)
for j in range(11):
    for i in range(n):bm.faces.new((R[j][i],R[j][(i+1)%n],R[j+1][(i+1)%n],R[j+1][i]))
pr=R[0]
for j in range(1,10):
    f=j/9*math.pi/2;t=[bm.verts.new((.109*math.cos(f)*1.08*math.cos(2*math.pi*i/n),.100*math.cos(f)*math.sin(2*math.pi*i/n),.012+.082*math.sin(f))) for i in range(n)]
    for i in range(n):bm.faces.new((pr[i],pr[(i+1)%n],t[(i+1)%n],t[i]))
    pr=t
h=new(bm,'hat',HAT);h.data.transform(T@M.Translation((-.002,0,1.732))@M.Rotation(.10,4,'Y'));s=h.modifiers.new('s','SOLIDIFY');s.thickness=.006
# coat: tails hanging from the waist behind the stool, cuffs, and a white neckcloth
ar=[o for o in bpy.data.objects if o.type=='ARMATURE'][0];hp=pos(ar,B+'Pelvis');sp=pos(ar,B+'Spine');fx=-hp.y;print('hip x',fx,hp.z)
bm=bmesh.new();R=[];n=90;m=26
for j in range(m):
    f=j/(m-1);ring=[]
    for i in range(n):
        q=i/(n-1);a=math.radians(62+236*q);fl=f**.8;rx=.130+.103*fl;ry=.150+.115*fl;k=1+.055*fl*math.sin(a*11)+.02*fl*math.sin(a*23+1);z=hp.z+.19-(hp.z+.19-.17-.03*math.cos(a))*f+.015*math.sin(a*5)*f
        x=fx+.075*(1-f)**1.5+rx*k*math.cos(a)-.02*fl
        ring.append(bm.verts.new((ry*k*math.sin(a),-x,z)))
    R.append(ring)
for j in range(m-1):
    for i in range(n-1):bm.faces.new((R[j][i],R[j][i+1],R[j+1][i+1],R[j+1][i]))
t=new(bm,'tails',COAT);s=t.modifiers.new('s','SOLIDIFY');s.thickness=.005
def tube(a,b,r0,r1,col,name,wv=0,seg=40,n=10):
    bm=bmesh.new();d=(b-a).normalized();u=d.orthogonal().normalized();w=d.cross(u);R=[]
    for j in range(n):
        f=j/(n-1);R.append([bm.verts.new(a.lerp(b,f)+(u*math.cos(t)+w*math.sin(t))*((r0+(r1-r0)*f)*(1+wv*f*math.sin(t*9)))) for t in[2*math.pi*i/seg for i in range(seg)]])
    for j in range(n-1):
        for i in range(seg):bm.faces.new((R[j][i],R[j][(i+1)%seg],R[j+1][(i+1)%seg],R[j+1][i]))
    o=new(bm,name,col);s=o.modifiers.new('s','SOLIDIFY');s.thickness=.004;return o
for s in'RL':
    a,b=pos(ar,f'{B}{s} Forearm'),pos(ar,f'{B}{s} Hand');tube(a.lerp(b,.66),a.lerp(b,.93),.056,.066,COAT,'cuff'+s);tube(a.lerp(b,.90),a.lerp(b,1.07),.036,.050,STOCK,'ruff'+s,.14)
nk,hd=pos(ar,B+'Neck'),pos(ar,B+'Head');fw=L(1,0,0);tube(nk-fw*.005-V((0,0,.03)),hd+fw*.004-V((0,0,.012)),.080,.069,STOCK,'stock',.03)
for o in EX:
    for p in o.data.polygons:p.use_smooth=True
    bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o;bpy.ops.object.convert(target='MESH');o=bpy.context.object;o.data.transform(o.matrix_world);o.matrix_world=M();o.data.transform(M.Rotation(math.pi/2,4,'Z'))
bpy.ops.object.select_all(action='DESELECT')
for o in EX:o.select_set(True)
bpy.ops.export_scene.gltf(filepath=RT+'/web/m/man.glb' if len(sys.argv)<2 else '/tmp/man/man.glb',use_selection=True,export_yup=True,export_image_format='JPEG',export_vertex_color='NAME',export_vertex_color_name='Col')
if len(sys.argv)>1:                 # quick look, lit brightly
    for o in list(bpy.data.objects):
        if o not in EX:bpy.data.objects.remove(o)
    sc.render.engine='CYCLES';sc.cycles.samples=12;sc.render.resolution_x=620;sc.render.resolution_y=620;w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.35,.38,.45,1)
    l=bpy.data.lights.new('l','POINT');l.energy=45;l.shadow_soft_size=.08;q=bpy.data.objects.new('l',l);q.location=(.25,-.2,1.86);sc.collection.objects.link(q)
    bpy.ops.mesh.primitive_cylinder_add(radius=.18,depth=.04,location=(-.2,0,.48));bpy.ops.mesh.primitive_cylinder_add(radius=.03,depth=.55,location=(.55,0,1.12),rotation=(0,math.pi/2,0))
    c=bpy.data.objects.new('c',bpy.data.cameras.new('c'));sc.collection.objects.link(c);sc.camera=c;c.data.lens=46
    for k,(p,t) in enumerate((((-.45,-2.3,1.30),(.05,0,.80)),((-.7,1.9,1.5),(.05,0,.80)),((.05,-1.0,1.25),(.18,0,1.12)))):
        c.location=p;c.rotation_euler=(V(t)-V(p)).to_track_quat('-Z','Y').to_euler();sc.render.filepath=f'/tmp/man/v{k}.png';bpy.ops.render.render(write_still=True)
