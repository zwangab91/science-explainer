import os as _os;_ROOT=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
from lib import *
from mathutils import Matrix,Quaternion
RB=_ROOT+'/rb/r/Assets/';AN=RB+'Animations/all_animations_max_motextr_static/'
def imp(f):
    b=set(bpy.data.objects);bpy.ops.wm.fbx_import(filepath=f);return [o for o in bpy.data.objects if o not in b]
def person(path,tag,anim,loc,rotz,frame=10,head=20,arm=None,scale=1):
    acts=set(bpy.data.actions);O=imp(RB+path);ar=[o for o in O if o.type=='ARMATURE'][0];me=[o for o in O if o.type=='MESH']
    td=RB+path.split('/Export')[0]+'/Textures/'+tag
    for o in me:
        for s in o.material_slots:
            k='head' if 'head' in s.material.name.lower() else ('opacity' if 'opac' in s.material.name.lower() else 'body')
            M=bpy.data.materials.new(tag+k);M.use_nodes=True;N=M.node_tree;b=N.nodes['Principled BSDF'];t=N.nodes.new('ShaderNodeTexImage')
            p=f'{td}_{k}_color.tga'
            if os.path.exists(p):
                t.image=bpy.data.images.load(p);N.links.new(t.outputs[0],b.inputs['Base Color'])
                if k=='opacity':N.links.new(t.outputs[1],b.inputs['Alpha'])
            elif k=='opacity':b.inputs['Alpha'].default_value=0
            b.inputs['Roughness'].default_value=.75;b.inputs['Specular IOR Level'].default_value=.25;s.material=M
        for p in o.data.polygons:p.use_smooth=True
    A2=imp(AN+anim);ar2=[o for o in A2 if o.type=='ARMATURE'][0]
    sc.frame_set(frame);bpy.context.view_layer.update()
    for pb in ar.pose.bones:
        q=ar2.pose.bones.get(pb.name)
        if q:pb.rotation_mode='QUATERNION';pb.rotation_quaternion=q.matrix_basis.to_quaternion()
        if ar.animation_data:ar.animation_data.action=None
    for o in A2:bpy.data.objects.remove(o)
    root=bpy.data.objects.new('root',None);sc.collection.objects.link(root)
    for o in O:
        if o.parent is None:o.parent=root
    bpy.context.view_layer.update()
    def rot(name,axis,ang):
        pb=[b for b in ar.pose.bones if b.name.endswith(name)][0];W=ar.matrix_world@pb.matrix;R=Matrix.Rotation(ang,4,axis);p=W.translation.copy()
        pb.matrix=ar.matrix_world.inverted()@(Matrix.Translation(p)@R@Matrix.Translation(-p)@W);bpy.context.view_layer.update()
    def aim(name,child,d):
        g=lambda n:ar.matrix_world@[b for b in ar.pose.bones if b.name.endswith(n)][0].head
        a=(g(child)-g(name)).normalized();q=a.rotation_difference(V(d).normalized());rot(name,q.axis,q.angle)
    dg=bpy.context.evaluated_depsgraph_get();bb=lambda:np.array([ (o.matrix_world@v.co)[:] for o in me for v in o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh().vertices])
    B=bb();print(tag,B.min(0),B.max(0),flush=True)
    # which way does it face? toes minus heel
    g=lambda n:ar.matrix_world@[b for b in ar.pose.bones if b.name.endswith(n)][0].head
    f=g('L Toe0')-g('L Foot');yaw=math.atan2(f.y,f.x);print('faces',f[:])
    sd=V((-f.y,f.x,0)).normalized() # left
    if head:rot('Neck',sd,-math.radians(head*.45));rot('Head',sd,-math.radians(head*.55))
    if arm:
        F=V((f.x,f.y,0)).normalized();d=lambda s:F*s[0]+sd*s[1]+V((0,0,1))*s[2]
        for S,(u,l) in arm.items():aim(S+' UpperArm',S+' Forearm',d(u));aim(S+' Forearm',S+' Hand',d(l))
    h=(B[:,2].max()-B[:,2].min());root.rotation_euler=(0,0,rotz-yaw);c=(B.max(0)+B.min(0))/2
    root.scale=(scale,)*3;bpy.context.view_layer.update();B=bb();c=(B.max(0)+B.min(0))/2;root.location=(loc[0]-c[0],loc[1]-c[1],loc[2]-B[:,2].min());print('h',h);return root

def pair(x=0,y=0,z=0):
    person('Avatars/Adults/Male_Adult_02/Export/Male_Adult_02.fbx','m003','m_idle_neutral_01.max.fbx',(x-.27,y,z),math.pi/2-.08,head=24,arm=dict(L=((-.05,.2,-1),(.12,.08,-1)),R=((.0,-.28,-1),(.1,-.22,-1))))
    person('Avatars/Children/Female_Child_01/Export/Female_Child_01.fbx','cf001','f_idle_neutral_03.max.fbx',(x+.27,y+.02,z),math.pi/2+.05,head=30,arm=dict(R=((.55,-.35,.75),(.5,-.2,.85)),L=((.0,.45,-.9),(.1,.75,-.65))),scale=.80)

def bones(ar):return lambda n:[b for b in ar.pose.bones if b.name.endswith(n)][0]
def turn(ar,name,axis,ang):
    pb=bones(ar)(name);W=ar.matrix_world@pb.matrix;p=W.translation.copy()
    pb.matrix=ar.matrix_world.inverted()@(Matrix.Translation(p)@Matrix.Rotation(ang,4,axis)@Matrix.Translation(-p)@W);bpy.context.view_layer.update()
def point(ar,name,child,d):
    g=lambda n:ar.matrix_world@bones(ar)(n).head
    a=(g(child)-g(name)).normalized();q=a.rotation_difference(V(d).normalized());turn(ar,name,q.axis,q.angle)
def reach(ar,S,wrist,down): # two-bone arm to a wrist position, elbow falling towards "down"
    g=lambda n:ar.matrix_world@bones(ar)(n).head;s=g(S+' UpperArm');a=(g(S+' Forearm')-s).length;b=(g(S+' Hand')-g(S+' Forearm')).length;w=V(wrist);d=w-s;L=min(d.length,(a+b)*.995);u=d.normalized()
    k=(a*a+L*L-b*b)/(2*L);h=math.sqrt(max(a*a-k*k,0));n=V(down);n=(n-u*n.dot(u)).normalized();e=s+u*k+n*h
    point(ar,S+' UpperArm',S+' Forearm',e-s);point(ar,S+' Forearm',S+' Hand',s+u*L-e)
def curl(ar,S,axis,angs):
    for f in range(1,5):
        for j,an in enumerate(angs):turn(ar,f'{S} Finger{f}{j or ""}',axis,an)
def holdhands():
    ars=[o for o in bpy.data.objects if o.type=='ARMATURE'];bpy.context.view_layer.update();F,G=ars[:2]
    f=lambda n:F.matrix_world@bones(F)(n).head;g=lambda n:G.matrix_world@bones(G)(n).head
    s=g('L UpperArm');fw=V((.035,5.36,1.36));reach(F,'R',fw,(.2,-.6,-1));point(F,'R Hand','R Finger2',(.16,.10,-1))
    k=f('R Finger2');gw=k+V((.085,-.01,-.055));reach(G,'L',gw,(.35,-.25,-1));point(G,'L Hand','L Finger2',(-1,.12,.28))
    curl(G,'L',V((0,1,0)),(.35,.75,.6));curl(F,'R',V((0,1,0)),(-.25,-.75,-.6))
    print('HANDS',k[:],g('L Hand')[:],gw[:],g('L Finger2')[:],flush=True)
