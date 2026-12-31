"""The walker: Microsoft Rocketbox Male_Adult_18 (MIT) with four motion-captured clips, written to web/m/walker.glb."""
import bpy,os,sys,json,numpy as np
from mathutils import Matrix,Vector as V
from PIL import Image
HERE=os.path.dirname(os.path.abspath(__file__));RB=os.environ.get('RB',HERE+'/../dl/rb/r/Assets')+'/';AN=RB+'Animations/all_animations_max_motextr_';N='Male_Adult_18'
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;sc.render.fps=30
def imp(f):b=set(bpy.data.objects);bpy.ops.wm.fbx_import(filepath=f);return[o for o in bpy.data.objects if o not in b]
O=imp(f'{RB}Avatars/Adults/{N}/Export/{N}.fbx');ar=[o for o in O if o.type=='ARMATURE'][0];me=[o for o in O if o.type=='MESH'];print([ (m.name,len(m.data.vertices)) for m in me],ar.matrix_world)
if ar.animation_data:ar.animation_data_clear()
info={}
for name,f in(('idle','m_idle_neutral_01'),('walk','m_walk_neutral_01'),('jog','m_run_slow_01'),('run','m_run_neutral_01')):
    B=imp(AN+('static/' if name=='idle' else 'xy/')+f+'.max.fbx');a2=[o for o in B if o.type=='ARMATURE'][0];fr=a2.animation_data.action.frame_range;a,b=int(fr[0]),int(fr[1])
    if name=='idle':b=min(b,a+120)
    act=bpy.data.actions.new(name);ar.animation_data_create();ar.animation_data.action=act
    feet=[];last={}
    for t in range(a,b+1):
        sc.frame_set(t);bpy.context.view_layer.update()
        T={}
        for pb in ar.pose.bones: # parents come first: match every bone's direction in space, not its local turn, because the two skeletons rest in different poses
            q=a2.pose.bones.get(pb.name)
            r=ar.data.bones[pb.name].matrix_local.to_quaternion();pr=ar.data.bones[pb.parent.name].matrix_local.to_quaternion() if pb.parent else None;pt=T.get(pb.parent.name) if pb.parent else None
            rel=(pt@pr.inverted()@r) if pb.parent else r
            w_=q.matrix.to_quaternion() if q else rel
            T[pb.name]=w_
            if q:
                pb.rotation_mode='QUATERNION';z=rel.inverted()@w_
                if pb.name in last and last[pb.name].dot(z)<0:z.negate()
                last[pb.name]=z.copy();pb.rotation_quaternion=z;pb.keyframe_insert('rotation_quaternion',frame=t-a)
                if pb.parent is None or 'Pelvis' in pb.name:pb.location=q.matrix_basis.to_translation();pb.keyframe_insert('location',frame=t-a)
        w=lambda s:a2.matrix_world@[x for x in a2.pose.bones if x.name.endswith(s)][0].head
        feet.append([*w('L Toe0'),*w('R Toe0'),*w('Pelvis')])
    F=np.array(feet);info[name]=dict(n=b-a,feet=F.round(4).tolist())
    tr=ar.animation_data.nla_tracks.new();tr.name=name;st=tr.strips.new(name,0,act);
    try:st.action_slot=act.slots[0]
    except Exception as e:print(e)
    tr.mute=True;ar.animation_data.action=None
    for o in B:bpy.data.objects.remove(o)
TMP=HERE+'/out';os.makedirs(TMP,exist_ok=True)
td=f'{RB}Avatars/Adults/{N}/Textures/'
for o in me:
    for sl in o.material_slots:
        m=sl.material;k='head' if 'head' in m.name.lower() else 'opacity' if 'opac' in m.name.lower() else 'body';m.name=k;m.use_nodes=True;nt=m.node_tree;nt.nodes.clear();out=nt.nodes.new('ShaderNodeOutputMaterial');b=nt.nodes.new('ShaderNodeBsdfPrincipled');nt.links.new(b.outputs[0],out.inputs[0]);b.inputs['Roughness'].default_value=.9
        f=[x for x in os.listdir(td) if x.lower().endswith(f'_{k}_color.tga')]
        if f:
            im=Image.open(td+f[0]).resize((1024,1024),Image.LANCZOS);h=f'{TMP}/w_{k}.png';im.save(h);t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(h);nt.links.new(t.outputs[0],b.inputs['Base Color'])
            if k=='opacity':nt.links.new(t.outputs[1],b.inputs['Alpha'])
for t in ar.animation_data.nla_tracks:t.mute=False
bpy.ops.object.select_all(action='DESELECT');ar.select_set(True);[m.select_set(True) for m in me]
os.makedirs(HERE+'/web/m',exist_ok=True)
bpy.ops.export_scene.gltf(filepath=HERE+'/web/m/walker.glb',use_selection=True,export_animations=True,export_animation_mode='NLA_TRACKS',export_yup=True,export_image_format='JPEG',export_force_sampling=True)
print(os.path.getsize(HERE+'/web/m/walker.glb'))
for k,v in info.items():
    F=np.array(v['feet']);print(k,v['n'],'pelvis',F[:,6:].min(0),F[:,6:].max(0),'Ltoe',F[:,:3].min(0),F[:,:3].max(0),'loop err',np.abs(F[0]-F[-1]).max())
