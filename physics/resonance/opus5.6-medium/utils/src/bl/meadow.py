# swing in a meadow at golden hour. side view: motion along x, camera looks along +y. metres
from lib import *
import random
RB=ROOT+'ext/rb/Assets/';O=ROOT+'src/o/sw/';os.makedirs(O,exist_ok=True)
layer=A['l']           # bg / girl / dad
PV=V((0,0,2.95));ROPE=2.5   # pivot height, pivot to seat
def skin(M,tex,rough=.7,nrm=None):
    m=mat(M.name+'_c',r=rough,tex=tex)
    if nrm:
        N=m.node_tree;t=N.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(nrm);t.image.colorspace_settings.name='Non-Color';n=N.nodes.new('ShaderNodeNormalMap');N.links.new(t.outputs[0],n.inputs[1]);N.links.new(n.outputs[0],N.nodes['Principled BSDF'].inputs['Normal'])
    m.node_tree.nodes['Principled BSDF'].inputs['Subsurface Weight'].default_value=.05;return m
def imp(f):
    b=set(bpy.data.objects);bpy.ops.import_scene.fbx(filepath=f);return [o for o in bpy.data.objects if o not in b]
def person(fbx,tx):
    os_=imp(fbx);arm=[o for o in os_ if o.type=='ARMATURE'][0]
    for o in os_:
        if o.type=='MESH':
            for s in o.material_slots:
                k='head' if 'head' in s.material.name else 'body';s.material=skin(s.material,*tx[k])
            for p in o.data.polygons:p.use_smooth=True
    if arm.animation_data:arm.animation_data_clear()
    return arm,[o for o in os_ if o.type!='EMPTY']
def copypose(arm,clip,fr):
    os_=imp(clip);a=[o for o in os_ if o.type=='ARMATURE'][0];sc.frame_set(fr);bpy.context.view_layer.update()
    from mathutils import Matrix
    pre=arm.data.bones[0].name[:5]
    for b in arm.data.bones:   # parents come first
        n='Bip01'+b.name[5:]
        if n in a.pose.bones and not any(q in b.name for q in('Eye','Lip','Mouth','Cheek','brow','Nose','Jaw','Tongue','asseter','aninus','MB','MU')):
            p=arm.pose.bones[b.name];p.rotation_mode='QUATERNION';q=a.pose.bones[n].matrix.to_quaternion();p.matrix=Matrix.Translation(p.matrix.to_translation())@q.to_matrix().to_4x4();bpy.context.view_layer.update()
    if 'dbg' in A:print('clip hips',a.pose.bones[0].matrix_basis)
    for o in os_:bpy.data.objects.remove(o)
def rotb(arm,bn,R):   # rotate a pose bone by world rotation R about its head
    p=arm.pose.bones[bn];w=arm.matrix_world.to_quaternion();q=(w.inverted()@R@w@p.matrix.to_quaternion());from mathutils import Matrix
    p.rotation_mode='QUATERNION';p.matrix=Matrix.Translation(p.matrix.to_translation())@q.to_matrix().to_4x4();bpy.context.view_layer.update()
def ik2(arm,sd,T,pole,hand=None):
    pre=arm.data.bones[0].name[:5]+sd;h=lambda n:arm.matrix_world@arm.pose.bones[pre+n].head
    S,E,W=h(' UpperArm'),h(' Forearm'),h(' Hand');a,b=(E-S).length,(W-E).length;T=V(T);d=T-S;L=min(d.length,(a+b)*.995);u=d.normalized();T=S+u*L
    c_=(a*a+L*L-b*b)/(2*a*L);pl=V(pole);pl=(pl-u*pl.dot(u)).normalized();E2=S+u*a*c_+pl*a*math.sqrt(max(0,1-c_*c_))
    rotb(arm,pre[5:] and pre+' UpperArm',(E-S).rotation_difference(E2-S));E,W=h(' Forearm'),h(' Hand');rotb(arm,pre+' Forearm',(W-E).rotation_difference(T-E))
    p=arm.pose.bones[pre+' Hand'];p.rotation_mode='QUATERNION';p.rotation_quaternion=(1,0,0,0);bpy.context.view_layer.update()
    if hand:
        H,F=h(' Hand'),h(' Finger2');rotb(arm,pre+' Hand',(F-H).rotation_difference(V(hand)))
# sun & sky (sun low, behind and to the right)
S=WN.nodes.new('ShaderNodeTexSky');S.sun_elevation=math.radians(9);S.sun_rotation=math.radians(38);S.sun_intensity=.35;S.sun_disc=False
try:S.air_density=1.2;S.aerosol_density=2.2
except Exception as e:print(e)
WN.links.new(S.outputs[0],BG.inputs[0]);BG.inputs[1].default_value=.16
sun((-math.sin(math.radians(38))*.98,-math.cos(math.radians(38))*.98,-.17),(1,.66,.36),5.,.02)
area((-3,-7,4),(0,0,1.2),5,4,(1,.86,.72),110)
look((0.05,-7.6,1.5),(0.05,0,1.45),40,None,None)
rope=mat('rope',(.42,.31,.19),.9,bump=(60,.5,.01,(1,1,3)));wood=mat('seat',r=.6,noise=(6,(.10,.05,.02),(.24,.13,.06),(.5,6,6)))
def haze(m,k=150.):
    N=m.node_tree;o=[q for q in N.nodes if q.type=='OUTPUT_MATERIAL'][0];src=o.inputs[0].links[0].from_socket;cd=N.nodes.new('ShaderNodeCameraData');M1=N.nodes.new('ShaderNodeMath');M1.operation='DIVIDE';M1.inputs[1].default_value=-k;M2=N.nodes.new('ShaderNodeMath');M2.operation='EXPONENT';e=N.nodes.new('ShaderNodeEmission');e.inputs[0].default_value=(.93,.80,.58,1);e.inputs[1].default_value=.62;x=N.nodes.new('ShaderNodeMixShader')
    N.links.new(cd.outputs['View Distance'],M1.inputs[0]);N.links.new(M1.outputs[0],M2.inputs[0]);N.links.new(M2.outputs[0],x.inputs[0]);N.links.new(e.outputs[0],x.inputs[1]);N.links.new(src,x.inputs[2]);N.links.new(x.outputs[0],o.inputs[0])
if layer=='bg':
    rnd=random.Random(2)
    gr=mat('gr',(.20,.26,.05),1);bpy.ops.mesh.primitive_grid_add(size=240,x_subdivisions=120,y_subdivisions=120,location=(0,90,0));g=bpy.context.object;put(g,gr)
    for v in g.data.vertices:
        y=v.co.y+90;v.co.z=max(0,(y-14))**1.2*.018*(1+.5*math.sin(v.co.x*.05+1.))+(.05*math.sin(v.co.x*.9)*math.sin(v.co.y*.7) if y>3 else 0)-.02
    # grass clumps
    bl=[]
    for k in range(6):
        vv=[];ff=[]
        for b in range(70):
            x,y=rnd.gauss(0,.13),rnd.gauss(0,.13);h=rnd.uniform(.05,.17);a=rnd.uniform(0,6.28);w=.0035;l=rnd.uniform(.2,.9)*h;ca,sa=math.cos(a),math.sin(a);n=len(vv);d=rnd.uniform(0,6.28);dx,dy=math.cos(d),math.sin(d)
            for q in(0,.35,.7,1):
                ox,oy=x+dx*l*q*q,y+dy*l*q*q;ww=w*(1-q*.92);vv+=[(ox-ca*ww,oy-sa*ww,h*q),(ox+ca*ww,oy+sa*ww,h*q)]
            for q in range(3):ff.append((n+2*q,n+2*q+1,n+2*q+3,n+2*q+2))
        c_=[(.10,.15,.03),(.13,.17,.035),(.085,.13,.03),(.17,.17,.05)][k%4];m=mat(f'bl{k}',c_,.55);m.node_tree.nodes['Principled BSDF'].inputs['Transmission Weight'].default_value=0
        # translucent blades
        N=m.node_tree;t=N.nodes.new('ShaderNodeBsdfTranslucent');t.inputs[0].default_value=(c_[0]*2.6,c_[1]*2.6,c_[2]*1.6,1);mx=N.nodes.new('ShaderNodeMixShader');mx.inputs[0].default_value=.5;o_=[q for q in N.nodes if q.type=='OUTPUT_MATERIAL'][0];N.links.new(N.nodes['Principled BSDF'].outputs[0],mx.inputs[1]);N.links.new(t.outputs[0],mx.inputs[2]);N.links.new(mx.outputs[0],o_.inputs[0])
        o=mesh(f'cl{k}',vv,ff,m);o.location=(0,-50,-5);bl.append(o.data)
    def inst(me,loc,s,rz):
        o=bpy.data.objects.new('i',me);sc.collection.objects.link(o);o.location=loc;o.scale=(s,s,s*rnd.uniform(.8,1.2));o.rotation_euler=(0,0,rz)
    for i in range(11000):
        y=-5.6+26*rnd.random()**1.5;w=(y+7.9)*.45;x=rnd.uniform(-w,w)
        bare=math.exp(-(x/.9)**4-(y/.35)**4)
        if rnd.random()<bare*.93:continue
        inst(rnd.choice(bl),(x,y,-.02),(1+max(0,y)*.09)*(1-.55*math.exp(-(x/2.)**4-(y/.7)**4)),rnd.uniform(0,6.28))
    # flowers
    fm=[mat('f1',(.9,.85,.7),.6),mat('f2',(.9,.6,.08),.6),mat('f3',(.55,.3,.7),.6)]
    fl=[]
    for q in fm:
        o=sph((0,-50,-5),.014,q,8,(1,1,.5));fl.append(o.data)
    for i in range(170):
        y=rnd.uniform(-4.6,9);w=(y+7.9)*.42;x=rnd.uniform(-w,w)
        if abs(x)<2.1 and abs(y)<.6:continue
        inst(rnd.choice(fl),(x,y,rnd.uniform(.12,.2)),1,0)
    # tree: trunk right, limb across the top
    bark=mat('bark',r=.95,noise=(5,(.028,.018,.011),(.12,.085,.055),(1.5,1.5,.35)),bump=(9,.9,.05,(1.6,1.6,.35)))
    def limb(pts,rs,seed):
        cu=bpy.data.curves.new('c','CURVE');cu.dimensions='3D';cu.bevel_depth=1;cu.bevel_resolution=8;s=cu.splines.new('NURBS');s.points.add(len(pts)-1)
        for p,q,r in zip(s.points,pts,rs):p.co=(*q,1);p.radius=r
        s.use_endpoint_u=True;s.order_u=4;cu.resolution_u=20;o=bpy.data.objects.new('l',cu);cu.materials.append(bark);sc.collection.objects.link(o)
    limb([(3.05,.5,-.2),(3.0,.5,.3),(2.85,.45,1.4),(2.8,.4,2.4),(3.0,.4,3.6),(3.3,.5,5)],[.52,.36,.29,.27,.27,.2],1)
    limb([(2.85,.42,2.3),(2.3,.25,2.85),(1.4,.05,3.08),(.5,0,3.03),(-.6,0,3.06),(-1.8,.1,3.25),(-3.2,.2,3.4),(-5,.2,3.8)],[.2,.16,.13,.115,.105,.09,.07,.04],2)
    lf=[];lfm=[]
    for k in range(4):
        vv=[];ff=[]
        for b in range(60):
            p=V((rnd.gauss(0,.2),rnd.gauss(0,.2),rnd.gauss(0,.13)));u=V((rnd.gauss(0,1),rnd.gauss(0,1),rnd.gauss(0,.6))).normalized();w=u.cross(V((rnd.gauss(0,1),rnd.gauss(0,1),1))).normalized();L_=rnd.uniform(.045,.08);n=len(vv);vv+=[p,p+u*L_*.5+w*L_*.28,p+u*L_,p+u*L_*.5-w*L_*.28];ff.append((n,n+1,n+2,n+3))
        cc=[(.06,.10,.02),(.09,.13,.025),(.12,.13,.03),(.07,.11,.02)][k];m=mat(f'lf{k}',cc,.5);N=m.node_tree;t=N.nodes.new('ShaderNodeBsdfTranslucent');t.inputs[0].default_value=(cc[0]*4,cc[1]*4,cc[2]*2,1);mx=N.nodes.new('ShaderNodeMixShader');mx.inputs[0].default_value=.55;o_=[q for q in N.nodes if q.type=='OUTPUT_MATERIAL'][0];N.links.new(N.nodes['Principled BSDF'].outputs[0],mx.inputs[1]);N.links.new(t.outputs[0],mx.inputs[2]);N.links.new(mx.outputs[0],o_.inputs[0])
        lfm.append(m);o=mesh(f'lc{k}',vv,ff,m,False);o.location=(0,-50,-5);lf.append(o.data)
    for i in range(1150):
        x=rnd.uniform(-5.2,4.8);inst(rnd.choice(lf),(x,rnd.gauss(.3,.7),3.62+rnd.expovariate(2.2)-.42*max(0,rnd.random()-.7)+.1*abs(x)*.3),rnd.uniform(.8,1.4),rnd.uniform(0,6.28))
    # far hedgerow and hills
    tm=[mat('t1',(.05,.085,.02),1),mat('t2',(.075,.10,.028),1)]
    hd=[]
    for k in range(5):
        r=np.random.default_rng(k);bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=5,radius=1,location=(0,-50,-9));o=bpy.context.object;put(o,tm[k%2]);d=np.array([v.co for v in o.data.vertices]);n=np.zeros(len(d))
        for q in range(60):
            w=r.normal(0,1,3)*r.choice([2.5,5,10]);n+=np.sin(d@w+r.uniform(0,6))*.55/np.linalg.norm(w)
        for v,h in zip(o.data.vertices,n):v.co=v.co*(1+h*.6)
        hd.append(o.data)
    rl=random.Random(9)
    for q in range(46):                      # a line of trees: dark core plus a skin of leaf clusters
        x=-72+q*3.2+rl.uniform(-1,1);y=rl.uniform(50,66);z=(y-14)**1.2*.018*(1+.5*math.sin(x*.05+1.));h=rl.uniform(3.2,7.2);w=h*rl.uniform(.42,.62);inst(hd[q%5],(x,y,z+h*.55),w*.86,rl.uniform(0,6))
        for e in range(210):
            d=V((rl.gauss(0,1),rl.gauss(0,1),rl.gauss(0,1))).normalized();r_=rl.uniform(.82,1.12);inst(lf[e%4],(x+d.x*w*r_,y+d.y*w*r_,z+h*.55+d.z*w*r_*1.05),rl.uniform(3.5,6.5),rl.uniform(0,6))
    haze(gr,320.);[haze(m,190.) for m in tm+lfm]
    cam.data.dof.use_dof=True;cam.data.dof.focus_distance=7.6;cam.data.dof.aperture_fstop=.55
    render(O+f"bg{A.get('tag','')}.jpg")
else:
    sc.render.film_transparent=True;sc.render.image_settings.file_format='PNG';sc.render.image_settings.color_mode='RGBA'
    bpy.ops.mesh.primitive_plane_add(size=30);bpy.context.object.is_shadow_catcher=True
if layer=='girl':
    T=RB+'Avatars/Children/Female_Child_01/Textures/cf001_'
    arm,ob=person(RB+'Avatars/Children/Female_Child_01/Export/Female_Child_01.fbx',{k:(T+k+'_color.tga',.7,T+k+'_normal.tga') for k in('body','head')})
    copypose(arm,RB+'Animations/all_animations_max_motextr_static/f_sit_chair_idle_neutral_01.max.fbx',40)
    root=bpy.data.objects.new('root',None);sc.collection.objects.link(root);root.location=PV
    s=.88;arm.scale=(.01*s,)*3;arm.rotation_mode='XYZ';arm.rotation_euler=(0,0,0)   # face +x
    arm.location=(0,0,0);bpy.context.view_layer.update()
    pre=arm.data.bones[0].name[:5];hip=arm.matrix_world@arm.pose.bones[pre+' Pelvis'].head;print('hip',hip)
    arm.location=V((-.06,0,PV.z-ROPE+.10))-hip;bpy.context.view_layer.update()
    hs=.24
    rotb(arm,pre+' Neck',__import__('mathutils').Quaternion((0,1,0),math.radians(-10)));rotb(arm,pre+' Head',__import__('mathutils').Quaternion((0,1,0),math.radians(-14)))
    def rp(x,z):return V((x,z))
    zs=PV.z-ROPE
    parts=[cube((0,0,zs),(.20,.50,.03),wood,bv=.008)]
    for y in(-hs,hs):parts.append(rod((0,y,PV.z),(0,y,zs-.02),.010,rope,10))
    for sd,y in((' R',-hs),(' L',hs)):
        ik2(arm,sd,(-.035,y*1.08,zs+.53),(-.35,y*2,-1),(.35,-y*.25,.75))
        from mathutils import Quaternion
        for f in range(5):
            for j in('','1','2'):
                b=arm.pose.bones.get(f'{pre}{sd} Finger{f}{j}')
                if b:b.rotation_mode='QUATERNION';b.rotation_quaternion=Quaternion((0,0,1),math.radians(float(A.get('cv',-60)) if f else -15))
    bpy.context.view_layer.update()
    for o in parts+[arm]:
        mw=o.matrix_world.copy();o.parent=root;o.matrix_world=mw
    fr=np.linspace(-41,41,int(A.get('n',42)));idx=[int(q) for q in A['f'].split(',')] if 'f' in A else range(len(fr))
    for i in idx:
        root.rotation_euler=(0,math.radians(-fr[i]),0);render(O+f'girl{i:03d}.png')
if layer=='dad':
    T=ROOT+'inputs/leo/leo_'
    arm,ob=person(ROOT+'inputs/leo/leo.fbx',{k:(T+k+'_color.jpg',.75,T+k+'_normal.jpg') for k in('body','head')})
    copypose(arm,ROOT+'inputs/leo/m_idle.fbx',5)
    arm.rotation_mode='XYZ';arm.rotation_euler=(0,0,0);bpy.context.view_layer.update();X=float(A.get('x',-.78));arm.location=(X,.16,arm.location.z);bpy.context.view_layer.update()
    pre=arm.data.bones[0].name[:5]
    for b in arm.data.bones:
        if 'dbg' in A and 'inger' not in b.name:print(b.name,arm.matrix_world@arm.pose.bones[b.name].head)
    sh=arm.matrix_world@arm.pose.bones[pre+' R UpperArm'].head;print('shoulder',sh)
    from mathutils import Quaternion
    base={b.name:b.matrix_basis.copy() for b in arm.pose.bones}
    R=np.linspace(.22,.74,int(A.get('n',12)));idx=[int(q) for q in A['f'].split(',')] if 'f' in A else range(len(R))
    for i in idx:
        for b in arm.pose.bones:b.matrix_basis=base[b.name]
        bpy.context.view_layer.update();ik2(arm,' R',(X+R[i]-.15,-.10,float(A.get('hz',.86))),(-.3,-.25,-1),(.75,.12,.55))
        render(O+f'dad{i:03d}.png')
