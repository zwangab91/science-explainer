import bpy
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath='hand.glb')
for o in bpy.data.objects:
    print(o.name,o.type,o.dimensions[:],o.location[:],len(o.data.vertices) if o.type=='MESH' else '')
