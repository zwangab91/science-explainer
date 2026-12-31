from bl import *
# units: 1 = 10 cm. table top z=0
wd=wood('t',(.13,.062,.028),(.42,.24,.12),(.5,6,1),(.32,.55),1.3,.10)
for i in range(7): box((0,-6+i*1.62,-.2),(40,1.6,.4),wd,.02).data.materials
bm_,b=mat('ban',(.8,.55,.05),.38,sss=.12); b.inputs['Subsurface Radius'].default_value=(.3,.18,.04); b.inputs['Subsurface Scale'].default_value=.5
N,K=nodes(bm_)
vc=N.new('ShaderNodeVertexColor'); vc.layer_name='c'
n1=N.new('ShaderNodeTexNoise'); n1.inputs['Scale'].default_value=9; n1.inputs['Detail'].default_value=10; tc=N.new('ShaderNodeTexCoord'); K.new(tc.outputs['Object'],n1.inputs['Vector'])
vor=N.new('ShaderNodeTexVoronoi'); vor.inputs['Scale'].default_value=7.; mp=N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(.45,1.3,1.3); K.new(tc.outputs['Object'],mp.inputs[0]); K.new(mp.outputs[0],vor.inputs['Vector'])
ad=N.new('ShaderNodeMath'); ad.operation='MULTIPLY_ADD'; ad.inputs[1].default_value=.35; K.new(n1.outputs[0],ad.inputs[0]); K.new(vor.outputs['Distance'],ad.inputs[2])
cr=N.new('ShaderNodeValToRGB'); e=cr.color_ramp.elements; e[0].position=.215; e[0].color=(1,1,1,1); e[1].position=.26; e[1].color=(0,0,0,1); K.new(ad.outputs[0],cr.inputs[0])
mx=N.new('ShaderNodeMix'); mx.data_type='RGBA'; K.new(cr.outputs[0],mx.inputs[0]); K.new(vc.outputs[0],mx.inputs[6]); mx.inputs[7].default_value=(.13,.055,.015,1); K.new(mx.outputs[2],b.inputs['Base Color'])
bp=N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.10; bp.inputs['Distance'].default_value=.02; n2=N.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value=30; n2.inputs['Detail'].default_value=5; K.new(tc.outputs['Object'],n2.inputs['Vector']); K.new(n2.outputs[0],bp.inputs['Height']); K.new(bp.outputs[0],b.inputs['Normal'])
def banana(R=1.25,span=1.75,rad=.185,seed=0,m=bm_):
    # arc in xz plane, length R*span
    vs=[];cs=[];fs=[];U=90;V=48
    for i in range(U+1):
        u=i/U; 
        if u<.13: q=u/.13; w=.38+.09*(1-q)**3+ .10*q; w=w*(1) ; rr=rad*(.40+.10*(1-q)**2 + .22*q**2)
        elif u<.94:
            q=(u-.13)/.81; rr=rad*(.62+.40*math.sin(math.pi*min(1,q*1.02+.0))**.55 if 0<q<1 else .62)
            rr*=1-.30*max(0,(q-.75)/.25)**1.5
        else: q=(u-.94)/.06; rr=rad*(.42*(1-q)+.24*q)
        th=span*(u-.5); 
        c=Vector((R*math.sin(th),0,R*math.cos(th))); nrm=Vector((math.sin(th),0,math.cos(th)))
        for k in range(V):
            a=2*math.pi*k/V; pent=1+.075*math.cos(5*a+.4)*(1 if .1<u<.95 else .5)
            p=c+(nrm*math.cos(a)+Vector((0,1,0))*math.sin(a))*rr*pent*(1+.012*noise.noise(Vector((u*9,math.cos(a),seed)))); vs.append(p)
            y=Vector((.90,.53,.05)); g=Vector((.34,.42,.05)); br=Vector((.10,.05,.02))
            f=max(0,1-abs(u-.10)/.10); col=y.lerp(g,min(1,.75*f)); 
            ridge=max(0,math.cos(5*a+.4))**14; col=col.lerp(Vector((.45,.30,.04)),.45*ridge)
            if u<.018 or u>.972: col=br
            elif u>.94: col=col.lerp(br,(u-.94)/.032)
            cs.append((*col,1))
    for i in range(U):
        for k in range(V): fs.append((i*V+k,i*V+(k+1)%V,(i+1)*V+(k+1)%V,(i+1)*V+k))
    fs.append(tuple(range(V)));fs.append(tuple(U*V+k for k in range(V)))
    me=bpy.data.meshes.new('b'); me.from_pydata(vs,[],fs); at=me.color_attributes.new('c','FLOAT_COLOR','POINT')
    for i,c in enumerate(cs): at.data[i].color=c
    o=bpy.data.objects.new('b',me); sc.collection.objects.link(o); me.materials.append(m)
    for p in me.polygons: p.use_smooth=True
    return o
def place(o,loc,rx,rz,ry=0):
    o.rotation_euler=(rx,ry,rz); bpy.context.view_layer.update(); z=min((o.matrix_world@v.co).z for v in o.data.vertices); o.location=(loc[0],loc[1],loc[2]-z)
b1=banana(); place(b1,(.0,-.0,.0),math.radians(-78),math.radians(8))
# bowl
cer,_=mat('cer',(.055,.13,.20),.22,coat=.5)
def bowl(loc):
    pts=[(0,.10),(.55,.10),(.62,0),(.70,0),(.72,.12),(1.25,.42),(1.62,.95),(1.72,1.28),(1.68,1.30),(1.55,.95),(1.18,.52),(.6,.24),(0,.2)]
    o=lathe(pts,cer,loc); s=o.modifiers.new('s','SUBSURF'); s.levels=s.render_levels=2; o.modifiers.remove(o.modifiers['e']) if 'e' in o.modifiers else 0
BX,BY=2.35,4.0
bowl((BX,BY,0))
org,ob=mat('org',(.85,.27,.02),.42,sss=.1); NN,KK=nodes(org); t=NN.new('ShaderNodeTexVoronoi'); t.inputs['Scale'].default_value=26; tc2=NN.new('ShaderNodeTexCoord'); KK.new(tc2.outputs['Object'],t.inputs['Vector']); bq=NN.new('ShaderNodeBump'); bq.inputs['Strength'].default_value=.25; bq.inputs['Distance'].default_value=.01; KK.new(t.outputs['Distance'],bq.inputs['Height']); KK.new(bq.outputs[0],ob.inputs['Normal'])
app,ab=mat('app',(.45,.03,.02),.25,coat=.4); ramp(app,ab,(2.5,2.5,.4),2.2,8,(.50,.025,.02),(.66,.30,.06),.45,.75)
for x,y,z,s,m in((-.62,-.35,.98,.42,org),(.32,-.62,.98,.43,app),(.75,.25,1.02,.42,org),(-.2,.55,1.02,.42,app),(.05,-.05,1.45,.41,org)): ball((BX+x,BY+y,z),s,m)
for i,(rx,rz) in enumerate(((-62,-150),(-50,-165),)):
    o=banana(1.25,1.7,.18,i+2); place(o,(BX-.55+.3*i,BY-.55+.35*i,1.12+.08*i),math.radians(rx),math.radians(rz))
# background: counter, wall, window glow, shelf blur
wall,_=mat('w',(.50,.46,.40),.9); box((0,16,5),(60,.3,30),wall,0)
cl=mat('cl',(0,0,0),1,em=(.80,.90,1),es=5.5)[0]; fr=mat('fr',(.75,.72,.66),.5)[0]
for x in(-7.7,-4.1): box((x,15.7,6.2),(3.2,.1,6.4),cl,0)
box((-5.9,15.6,6.2),(.35,.3,7.2),fr,.03);box((-5.9,15.6,9.6),(7.8,.3,.4),fr,.03);box((-5.9,15.6,2.8),(7.8,.6,.35),fr,.03);box((-9.6,15.6,6.2),(.4,.3,7.2),fr,.03);box((-2.2,15.6,6.2),(.4,.3,7.2),fr,.03)
sh=wood('s',(.10,.05,.02),(.30,.17,.08)); box((6,14.8,7),(9,1.6,.25),sh,.02)
random.seed(3)
for i in range(9):
    c=random.choice([(.55,.22,.08),(.75,.70,.60),(.10,.22,.20),(.65,.42,.12),(.25,.10,.06)]); m=mat('j%d'%i,c,.3)[0]; h=random.uniform(.9,2.0); q=random.uniform(.3,.5); lathe([(0,0),(q,0),(q,h*.8),(q*.6,h*.92),(q*.6,h),(0,h)],m,(2.2+i*.95,14.7,7.13),32)
pl=mat('pl',(.06,.20,.05),.5)[0]; pot=mat('pot',(.5,.2,.1),.8)[0]; lathe([(0,0),(.5,0),(.7,1.1),(0,1.1)],pot,(-8.4,14.8,3))
for i in range(40):
    a=random.uniform(0,6.28);h=random.uniform(.8,2.6);bpy.ops.mesh.primitive_uv_sphere_add(radius=1,location=(-8.4+math.cos(a)*h*.4,14.8+math.sin(a)*h*.3,4+h),segments=16,ring_count=8,rotation=(random.uniform(-1,1),random.uniform(-1,1),a));o=bpy.context.object;o.scale=(.45,.16,.05);o.data.materials.append(pl)
L=[light((-7,5.5,5.5),(0,0,0),3.5,1150,(1,.80,.56),3.2),light((-2,-7,7),(0,0,0),7,170,(.62,.78,1)),light((8,3,6),(1,1,0),4,170,(1,.75,.5)),light((-3,8,7),(0,16,6),6,500,(1,.88,.7))]
bg=world((.5,.6,.8),.22)
c=cam((-.35,-4.3,2.35),(.50,1.55,.36),47,5.65,.5)
fl=Vector((.12,-.08,.36))
print(json.dumps({'flash':proj(c,(.12,1.12,.22)),'ban':[proj(c,(x,-.9,.18)) for x in(-.8,0,.8)]}))
if 'a' in arg('p','ab'): render(arg('o','hi/kitchen.exr'))
if 'b' in arg('p','ab'):
    for o in L: o.data.energy=0
    bg.inputs[1].default_value=0; cl.node_tree.nodes; next(x for x in cl.node_tree.nodes if x.type=='BSDF_PRINCIPLED').inputs['Emission Strength'].default_value=0
    # flash light: just above the peel, facing camera
    for o in (bpy.data.objects.get('b'),): pass
    dg=bpy.context.evaluated_depsgraph_get(); C=c.location; hit=None
    import itertools
    tgt=Vector((.12,1.12,.22)); h,loc,nn,_,ob_,_=sc.ray_cast(dg,C,(tgt-C).normalized()); print('hit',ob_.name if ob_ else None,loc[:],proj(c,loc)); p=loc+(C-loc).normalized()*.22;print('L',p[:])
    light(p,None,.05,14,(.55,.75,1),kind='POINT'); render(arg('o2','hi/kitchen_fl.exr'))
