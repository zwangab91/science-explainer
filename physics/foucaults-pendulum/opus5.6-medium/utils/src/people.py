"""Seven standing visitors (Microsoft Rocketbox, MIT) posed and written to web/m/people.glb. x forward (towards the pendulum), z up."""
import bpy,math,os,sys,numpy as np
from mathutils import Matrix,Vector as V
from PIL import Image
RB=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/dl/rb/r/Assets/';AN=RB+'Animations/all_animations_max_motextr_static/'
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;TMP=os.path.dirname(os.path.abspath(__file__))+'/ppl';os.makedirs(TMP,exist_ok=True)
def imp(f):b=set(bpy.data.objects);bpy.ops.wm.fbx_import(filepath=f);return[o for o in bpy.data.objects if o not in b]
W=[('Adults/Female_Adult_05','f_idle_neutral_01',1,18,(.05,.16,-1),(.35,.10,-1)),('Adults/Female_Adult_09','f_idle_neutral_05',1,10,(.0,.14,-1),(.5,.0,-.8)),('Adults/Male_Adult_03','m_idle_neutral_02',1,8,(-.05,.2,-1),(.12,.05,-1)),('Adults/Male_Adult_07','m_idle_neutral_03',1,12,(-.05,.2,-1),(.15,.1,-1)),('Adults/Male_Adult_18','m_idle_neutral_01',1,6,(.02,.22,-1),(.1,.1,-1)),('Professions/Business_Female_02','f_idle_neutral_03',1,14,(-.02,.15,-1),(.2,.05,-1)),('Children/Female_Child_01','f_idle_neutral_03',.80,4,(.0,.2,-1),(.15,.12,-1))]
OUT=[]
for k,(p,an,scl,head,ua,fa) in enumerate(W):
    n=p.split('/')[1];O=imp(f'{RB}Avatars/{p}/Export/{n}.fbx');ar=[o for o in O if o.type=='ARMATURE'][0];me=[o for o in O if o.type=='MESH'];A2=imp(AN+an+'.max.fbx');a2=[o for o in A2 if o.type=='ARMATURE'][0];sc.frame_set(12);bpy.context.view_layer.update()
    for pb in ar.pose.bones:
        q=a2.pose.bones.get(pb.name)
        if q:pb.rotation_mode='QUATERNION';pb.rotation_quaternion=q.matrix_basis.to_quaternion()
    if ar.animation_data:ar.animation_data.action=None
    for o in A2:bpy.data.objects.remove(o)
    B=lambda s:[b for b in ar.pose.bones if b.name.endswith(s)][0];g=lambda s:ar.matrix_world@B(s).head
    def turn(s,ax,an):
        pb=B(s);w=ar.matrix_world@pb.matrix;t=w.translation.copy();pb.matrix=ar.matrix_world.inverted()@(Matrix.Translation(t)@Matrix.Rotation(an,4,ax)@Matrix.Translation(-t)@w);bpy.context.view_layer.update()
    bpy.context.view_layer.update();f=g('L Toe0')-g('L Foot')+g('R Toe0')-g('R Foot');f.z=0;f.normalize();sd=V((-f.y,f.x,0))
    def aim(a,b,d):v=(g(b)-g(a)).normalized();q=v.rotation_difference(V(d).normalized());turn(a,q.axis,q.angle)
    for S,s in(('L',1),('R',-1)):D=lambda q:f*q[0]+sd*s*q[1]+V((0,0,q[2]));aim(S+' UpperArm',S+' Forearm',D(ua));aim(S+' Forearm',S+' Hand',D(fa))
    turn('Neck',sd,math.radians(head*.5));turn('Head',sd,math.radians(head*.5));dg=bpy.context.evaluated_depsgraph_get();yaw=math.atan2(f.y,f.x);td=f'{RB}Avatars/{p}/Textures/';tx=os.listdir(td);tag=[t for t in tx if t.endswith('_body_color.tga')][0].split('_')[0];vs=[]
    for o in me:
        m=bpy.data.meshes.new_from_object(o.evaluated_get(dg));m.transform(Matrix.Scale(scl,4)@Matrix.Rotation(-yaw,4,'Z')@o.matrix_world);q=bpy.data.objects.new(f'p{k}',m);sc.collection.objects.link(q);vs.append(q)
        for sl in q.material_slots or []:pass
        for i,mt in enumerate(m.materials):
            kk='head' if 'head' in mt.name.lower() else 'opacity' if 'opac' in mt.name.lower() else 'body';M=bpy.data.materials.new(f'{tag}_{kk}');M.use_nodes=True;N=M.node_tree;b=N.nodes['Principled BSDF'];b.inputs['Roughness'].default_value=.85;f_=f'{td}{tag}_{kk}_color.tga'
            if os.path.exists(f_):
                im=Image.open(f_).resize((512,512),Image.LANCZOS);h=f'{TMP}/{tag}_{kk}.'+('png' if kk=='opacity' else 'jpg');(im if kk=='opacity' else im.convert('RGB')).save(h);t=N.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(h);N.links.new(t.outputs[0],b.inputs['Base Color'])
                if kk=='opacity':N.links.new(t.outputs[1],b.inputs['Alpha'])
            m.materials[i]=M
    P=np.array([v.co[:] for q in vs for v in q.data.vertices]);c=(P.max(0)+P.min(0))/2
    for q in vs:q.data.transform(Matrix.Translation((-c[0],-c[1],-P[:,2].min())))
    print(n,'height',np.ptp(P[:,2]),flush=True);OUT+=vs
    for o in O:bpy.data.objects.remove(o)
bpy.ops.object.select_all(action='DESELECT')
for o in OUT:o.select_set(True)
bpy.ops.export_scene.gltf(filepath='web/m/people.glb',use_selection=True,export_animations=False,export_yup=False,export_image_format='AUTO');print(os.path.getsize('web/m/people.glb'))
