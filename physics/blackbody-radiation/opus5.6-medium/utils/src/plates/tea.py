from cm import *
import numpy as np
cy.sample_clamp_indirect=6
AN=arg('an','c_breathe_01'); FR=int(arg('fr','60'))
bpy.ops.import_scene.fbx(filepath='ppl/p.fbx'); P=list(sc.objects); arm=next(o for o in P if o.type=='ARMATURE'); body=next(o for o in P if o.type=='MESH')
bpy.ops.import_scene.fbx(filepath=f'ppl/a_{AN}.fbx'); new=[o for o in sc.objects if o not in P]; an=next(o for o in new if o.type=='ARMATURE').animation_data.action
arm.animation_data_create(); arm.animation_data.action=an; arm.animation_data.action_slot=an.slots[0]
for o in new: bpy.data.objects.remove(o,do_unlink=True)
sc.frame_set(FR); bpy.context.view_layer.update()
bp=lambda n:arm.matrix_world@arm.pose.bones['Bip01 '+n].head
if arg('info',''):
    for n in('Pelvis','Head','MNose','L Hand','R Hand','L Finger1','R Finger1','L Forearm','R Forearm','L Foot','L Thigh','L Calf'): print('B',n,[round(v,3) for v in bp(n)])
# put the person at the table: face toward -y, forearms resting on it
root=bpy.data.objects.new('root',None); sc.collection.objects.link(root); arm.parent=root
TZ=.70; pv=bp('Pelvis'); root.location=(.15-pv.x,.46-pv.y,-TZ); bpy.context.view_layer.update()
arm.animation_data.action=None
def swing(n,a,b_):  # rotate bone n in world so direction a becomes b_
    q=a.normalized().rotation_difference(b_.normalized()).to_matrix().to_4x4(); pb=arm.pose.bones['Bip01 '+n]; W=arm.matrix_world; M=W@pb.matrix; p=M.translation.copy()
    pb.matrix=W.inverted()@(Matrix.Translation(p)@q@Matrix.Translation(-p)@M); bpy.context.view_layer.update()
def reach(s_,H,pole):
    S,E,W0=bp(s_+' UpperArm'),bp(s_+' Forearm'),bp(s_+' Hand'); l1=(E-S).length; l2=(W0-E).length; d=H-S; L=min(d.length,(l1+l2)*.999); d.normalize(); c=(l1*l1+L*L-l2*l2)/(2*l1*L); pd=(pole-pole.dot(d)*d).normalized(); E2=S+d*l1*c+pd*l1*math.sqrt(max(0,1-c*c))
    swing(s_+' UpperArm',E-S,E2-S); swing(s_+' Forearm',bp(s_+' Hand')-bp(s_+' Forearm'),H-bp(s_+' Forearm'))
    fd=bp(s_+' Finger2')-bp(s_+' Hand'); sg=-1 if s_=='L' else 1; swing(s_+' Hand',fd,Vector((sg*.9,-.35,-.12)))
reach('L',Vector((.245,.255,.040)),Vector((.9,.2,-.6))); reach('R',Vector((.035,.215,.042)),Vector((-.9,.2,-.6)))
hd=bp('MNose')-bp('Head'); swing('Head',hd,hd+Vector((-.035,-.02,-.045)))
print('P',[(n,[round(v,3) for v in bp(n)]) for n in('Head','L Forearm','R Forearm','L Hand','R Hand','L Finger1','R Finger1')])
def ptex(n):
    t=mat('p_'+n,(.5,.4,.3),.6 if n=='head' else .85,body='person',sss=.12 if n=='head' else 0); b=MATS['p_'+n]['b']; i=nd(t,'ShaderNodeTexImage'); i.image=bpy.data.images.load(os.path.abspath(f'ppl/f017_{n}_color.tga')); lk(t,i.outputs[0],b.inputs['Base Color'])
    if n!='opacity':
        q=nd(t,'ShaderNodeTexImage'); q.image=bpy.data.images.load(os.path.abspath(f'ppl/f017_{n}_normal.tga')); q.image.colorspace_settings.name='Non-Color'; nm=nd(t,'ShaderNodeNormalMap'); lk(t,q.outputs[0],nm.inputs['Color']); lk(t,nm.outputs[0],b.inputs['Normal'])
    else: lk(t,i.outputs[1],b.inputs['Alpha'])
    MATS['p_'+n]['img']=i; return t
for s in body.material_slots: s.material=ptex(s.material.name.split('_')[1].split('.')[0])
at=body.data.color_attributes.new('skin','FLOAT_COLOR','POINT'); gi={g.index:g.name for g in body.vertex_groups}
for v in body.data.vertices:
    w=sum(g.weight for g in v.groups if 'Hand' in gi[g.group] or 'Finger' in gi[g.group]); at.data[v.index].color=(w,w,w,1)
tb=wood('table','table',.9)
# the import works with z up, metres
box((0,.05,-.02),(2.2,1.15,.04),tb,.006)
glz=mat('cup',(.055,.16,.20),.22,coat=.6,body='cup'); ins=mat('cupin',(.80,.76,.68),.25,coat=.5,body='cup'); teaM=mat('tea',(.30,.085,.012),.02,body='tea'); st=mat('spoon',(.75,.74,.72),.16,1,body='spoon')
CX,CY=-.125,-.165
lathe(spl([(0,.004),(.022,.004),(.025,.0),(.028,.004),(.034,.012),(.043,.034),(.0465,.062),(.0475,.082)],8),glz,'cup',(CX,CY,.013)); lathe(rnd([(.0475,.082),(.0472,.0842),(.0452,.0842),(.0445,.080)],.001)+spl([(.0445,.080),(.0432,.060),(.039,.034),(.028,.014),(0,.010)],8),ins,'cupin',(CX,CY,.013))
lathe([(0,.0735),(.03,.0735),(.0425,.0735),(.0440,.0744)],teaM,'tea',(CX,CY,.013),seg=160)
c=Vector((CX,CY,.013)); a=math.radians(205); d=Vector((math.cos(a),math.sin(a),0)); tube([c+d*.044+Vector((0,0,.068)),c+d*.066+Vector((0,0,.072)),c+d*.080+Vector((0,0,.052)),c+d*.068+Vector((0,0,.028)),c+d*.040+Vector((0,0,.026))],.0048,glz,'hd')
lathe(spl([(0,.004),(.030,.004),(.034,.0),(.038,.003),(.060,.010),(.078,.019),(.0785,.0205),(.060,.0135),(.034,.0085),(0,.0085)],8),glz,'sau',(CX,CY,.0))
# spoon on the table
def spoon(p,ang):
    pts=[(0,0,.006),(.03,0,.009),(.08,0,.0075),(.115,0,.004)]
    M=Matrix.Translation(p)@Matrix.Rotation(ang,4,'Z'); tube([M@Vector(q) for q in pts],.0026,st,'sp',taper=[1.3,1.2,.9,1.0])
    bpy.ops.mesh.primitive_uv_sphere_add(segments=64,ring_count=32,radius=1); o=bpy.context.object; bm=bmesh.new(); bm.from_mesh(o.data)
    bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.co.z>.02],context='VERTS'); bm.to_mesh(o.data); bm.free(); o.data.materials.append(st)
    for q in o.data.polygons:q.use_smooth=True
    o.modifiers.new('s','SOLIDIFY').thickness=.12; o.scale=(.024,.0155,.0075); o.matrix_world=M@Matrix.Translation((.134,0,.0085))@Matrix.Diagonal((.024,.0155,.0075,1))
spoon((-.01,-.235,0),math.radians(16))
# room: wall, window with dusk, shelf bokeh
wl=mat('room',(.20,.17,.15),.9,body='room'); box((0,2.6,.8),(8,.1,4),wl,0); box((0,.8,-.76),(8,8,.05),wl,0)
fr=mat('frame',(.35,.30,.25),.6,body='room')
def emi(n,c,s):
    m=mat(n,(0,0,0),1,body='lampbits'); b=MATS[n]['b']; b.inputs['Emission Color'].default_value=(*c,1); MATS[n]['s']=s; return m
sky=emi('sky',(.10,.20,.48),.55); box((-1.05,2.54,1.05),(1.5,.02,1.5),sky,0)
for x in(-1.8,-1.05,-.3): box((x,2.5,1.05),(.05,.06,1.6),fr,.005)
for z in(.28,1.05,1.82): box((-1.05,2.5,z),(1.55,.06,.05),fr,.005)
random.seed(8)
for i in range(16):
    m=emi('k%d'%i,random.choice([(1,.55,.2),(1,.7,.4),(1,.45,.15)]),random.uniform(6,22)); bpy.ops.mesh.primitive_uv_sphere_add(radius=random.uniform(.008,.016),location=(random.uniform(-1.7,-.4),2.45,random.uniform(.32,.95))); bpy.context.object.data.materials.append(m)
lampm=emi('shade',(1,.55,.24),5.5); lathe([(.10,.0),(.15,-.20)],lampm,'shade',(1.15,1.75,.62)); base=mat('base',(.12,.08,.05),.4,body='room'); lathe(rnd([(0,-.6),(.08,-.6),(.02,-.5),(.02,-.2),(0,-.2)],.01),base,'base',(1.15,1.75,.62)); box((1.15,1.8,-.4),(.8,.5,.74),base,.01)
light((1.25,.35,.95),(.0,.1,.12),.35,22,(1,.62,.33)); light((-1.5,1.3,1.1),(0,.2,.1),1.1,16,(.42,.62,1)); light((-.4,-1.4,1.0),(0,.2,.15),.9,4.5,(1,.8,.65))
cam((-.03,-.80,.285),(.045,.12,.190),28.2,1.9,.64)
w=world((.05,.06,.09),.25)
def B(T): return 1/(math.exp(14388/10/(T+273.15))-1)
def bw(T): return (B(T)-B(17))/(B(66)-B(17))
def therm():
    for n,M in MATS.items():
        m=M['m'];b=M['b'];I=b.inputs
        for k in('Base Color','Metallic','Emission Color','Emission Strength','Subsurface Weight','Coat Weight'):
            for l in list(I[k].links): m.node_tree.links.remove(l)
        T,e={'tea':(62,.96),'cup':(46,.92),'cupin':(52,.92),'spoon':(22,.12),'table':(21.5,.92),'p_head':(33.5,.97),'p_body':(27.5,.9),'p_opacity':(27,.9),'sky':(18,.9),'shade':(38,.9),'base':(21,.9),'frame':(20,.9)}.get(n,(20.5,.9))
        I['Base Color'].default_value=(1-e,1-e,1-e,1) if n!='spoon' else (.88,.88,.88,1); I['Subsurface Weight'].default_value=0; I['Coat Weight'].default_value=0
        I['Emission Color'].default_value=(1,1,1,1); I['Emission Strength'].default_value=e*bw(T)
        def drive(src,a,b_,A,B_):
            mr=nd(m,'ShaderNodeMapRange'); mr.inputs[1].default_value=a; mr.inputs[2].default_value=b_; mr.inputs[3].default_value=e*bw(A); mr.inputs[4].default_value=e*bw(B_); lk(m,src,mr.inputs[0]); lk(m,mr.outputs[0],I['Emission Strength'])
        if n=='p_head': bwN=nd(m,'ShaderNodeRGBToBW'); lk(m,M['img'].outputs[0],bwN.inputs[0]); drive(bwN.outputs[0],.03,.30,27.5,34.5)
        if n=='p_body': at=nd(m,'ShaderNodeAttribute'); at.attribute_name='skin'; ns=nd(m,'ShaderNodeTexNoise',Scale=9.,Detail=3.); mx=nd(m,'ShaderNodeMath'); mx.operation='MULTIPLY_ADD'; lk(m,ns.outputs[0],mx.inputs[0]); mx.inputs[1].default_value=.35; lk(m,at.outputs['Fac'],mx.inputs[2]); drive(mx.outputs[0],0,1,25.5,33)
        if n in('cup','cupin'): g=nd(m,'ShaderNodeNewGeometry'); x=nd(m,'ShaderNodeSeparateXYZ'); lk(m,g.outputs['Position'],x.inputs[0]); drive(x.outputs[2],.004,.075,27,54 if n=='cup' else 58)
        if n=='table': # warm patch under the saucer and where hands rest
            g=nd(m,'ShaderNodeNewGeometry'); vd=nd(m,'ShaderNodeVectorMath'); vd.operation='DISTANCE'; vd.inputs[1].default_value=(CX,CY,0); lk(m,g.outputs['Position'],vd.inputs[0]); drive(vd.outputs['Value'],.07,.16,25,21.5)
for p in (['lamp','tea','cup','spoon','table','person','room','therm'] if PASS==['all'] else PASS):
    for q in LIGHTS: q.hide_render=p!='lamp'
    w.inputs[1].default_value=.25 if p=='lamp' else 0
    if p=='therm': therm()
    else:
        for n,M in MATS.items():
            if M['body']=='lampbits': M['b'].inputs['Emission Strength'].default_value=M['s'] if p=='lamp' else (.6 if p=='room' else 0); continue
            M['b'].inputs['Emission Color'].default_value=(1,1,1,1); M['b'].inputs['Emission Strength'].default_value=1 if M['body']==p else 0
    shoot(p)
