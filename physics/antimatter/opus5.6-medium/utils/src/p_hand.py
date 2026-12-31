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
# bowl
import numpy as np
H=np.load('cache/hand.npz'); v=np.stack([H['v'][:,0],-H['v'][:,2],-H['v'][:,1]],1)/10; f=H['f']
me=bpy.data.meshes.new('h'); me.from_pydata((v-[0,0,v[:,2].min()]).tolist(),[],f.tolist())
sk,sb=mat('sk',(.60,.33,.23),.45,sss=.35); sb.inputs['Subsurface Radius'].default_value=(1,.35,.18); sb.inputs['Subsurface Scale'].default_value=.09
ramp(sk,sb,(1,1,1),3.2,8,(.58,.27,.19),(.68,.41,.31),.3,.7); N,K=nodes(sk)
R=np.load('cache/ridge.npz'); from scipy.ndimage import zoom,gaussian_filter
M=2048; cr=R['crease']; q=cr.shape[0]//M or 1
h=(-.9*zoom(cr,M/cr.shape[0],order=1)+.06*np.tanh(1.4*zoom(R['raw'],M/R['raw'].shape[0],order=1))*(1-.8*zoom(R['cs'],M/R['cs'].shape[0],order=1))).astype('f4')
im=bpy.data.images.new('h',M,M,float_buffer=True,is_data=True); im.pixels.foreach_set(np.repeat(h[...,None],4,-1).ravel()); im.update()
tc=N.new('ShaderNodeTexCoord'); mp=N.new('ShaderNodeMapping'); mp.inputs['Location'].default_value=(6.2/17.2,3.2/17.2,0); mp.inputs['Scale'].default_value=(10/17.2,10/17.2,1); K.new(tc.outputs['Object'],mp.inputs[0])
t=N.new('ShaderNodeTexImage'); t.image=im; t.extension='EXTEND'; K.new(mp.outputs[0],t.inputs[0]); q=N.new('ShaderNodeBump'); q.inputs['Strength'].default_value=.8; q.inputs['Distance'].default_value=.02; K.new(t.outputs[0],q.inputs['Height']); K.new(q.outputs[0],sb.inputs['Normal'])
o=bpy.data.objects.new('h',me); sc.collection.objects.link(o); me.materials.append(sk)
for p in me.polygons: p.use_smooth=True
j=np.stack([H['j'][:,0],-H['j'][:,2],-H['j'][:,1]],1)/10-[0,0,v[:,2].min()]; c0=(v.min(0)+v.max(0))/2; print('ext',v.min(0),v.max(0)); o.rotation_euler=(0,0,.12)
light((-4,4,4),(0,0,0),2.5,520,(1,.80,.56),3); light((3,-5,6),(0,0,0),6,110,(.62,.78,1)); light((5,3,4),(0,0,.3),3,90,(1,.75,.5)); world((.5,.6,.8),.15)
c=cam((.35,-.9,2.9),(.06,.55,.1),44,3.1,.9)
print('T',json.dumps([proj(c,o.matrix_world@Vector(a)) for a in j]))
render('hi/hand.exr')
