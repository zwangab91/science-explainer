from cm import *
bpy.ops.import_scene.fbx(filepath='ppl/p.fbx')
for o in sc.objects: print(o.name,o.type,tuple(o.scale),tuple(round(q,2) for q in o.dimensions),[m.name for m in getattr(o.data,'materials',[]) or []],o.parent and o.parent.name)
P=set(sc.objects)
for a in('idle_neutral_01','breathe_01','idle_relaxed_01'):
    bpy.ops.import_scene.fbx(filepath=f'ppl/a_{a}.fbx')
for a in bpy.data.actions: print(a.name,a.frame_range[:])
print([(o.name,o.type,o.animation_data and o.animation_data.action and o.animation_data.action.name) for o in sc.objects if o not in P and o.type=='ARMATURE'])
arm=[o for o in P if o.type=='ARMATURE'][0]; print([b.name for b in arm.data.bones][:70])
