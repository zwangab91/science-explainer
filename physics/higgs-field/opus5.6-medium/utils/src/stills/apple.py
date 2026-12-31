import re,os
s=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'tea.py')).read()
i=s.index('# balance'); j=s.index('def light('); k=s.index('cam(*SH[SHOT])')
head=s[:i]; mid=s[j:k]
mid=mid.replace("for s in(-1,1):\n    o=light((s*2.7","for s in():\n    o=light((s*2.7").replace("light((-9,1.5,7),(0,0,2.2),3.2,1500","light((-7,-1.5,6.5),(0,0,.9),2.2,800").replace("light((7,6,6),(0,0,2.5),2.5,1500","light((7,6,5),(0,0,1),2.2,1100").replace("light((1,-9,9),(0,0,2),5,230","light((1.5,-9,7),(0,0,1),4,130")
tail='''
from math import *
def apple(loc=(0,0,0)):
    N,Mv=240,160; v=[];f=[];uv=[]
    for a in range(N+1):
        t=2*pi*a/N
        for b in range(Mv+1):
            p=pi*b/Mv
            up=.5+.5*cos(p)
            R=sin(p)**.92*(.93+.13*up)*(1+.022*cos(5*t+.6)*(1-up)**2+.022*sin(2*t+1)+.018*cos(3*t+.5))
            z=.94*cos(p)-.46*exp(-(p/.27)**2)+.20*exp(-((pi-p)/.24)**2)+.035*cos(5*t+.6)*exp(-((p-2.75)/.25)**2)*-1+.045*sin(t+2)*sin(p)*up
            v.append((R*cos(t),R*sin(t),z)); uv.append((a/N,b/Mv))
    W=Mv+1
    for a in range(N):
        for b in range(Mv): f.append((a*W+b,a*W+b+1,(a+1)*W+b+1,(a+1)*W+b))
    me=bpy.data.meshes.new('ap'); me.from_pydata(v,[],f); L=me.uv_layers.new(name='u')
    for l in me.loops: L.data[l.index].uv=uv[l.vertex_index]
    for p in me.polygons: p.use_smooth=True
    m,b=mat('skin',(.5,.03,.03),.28); nt=m.node_tree; nd=nt.nodes.new; lk=nt.links.new
    u=nd('ShaderNodeUVMap'); u.uv_map='u'
    def noi(sx,sy,sc_,det,dist=0):
        mp=nd('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(sx,sy,1); lk(u.outputs[0],mp.inputs[0]); n=nd('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=sc_; n.inputs['Detail'].default_value=det; n.inputs['Distortion'].default_value=dist; lk(mp.outputs[0],n.inputs['Vector']); return n.outputs[0]
    def ramp(x,els):
        c=nd('ShaderNodeValToRGB'); e=c.color_ramp.elements; e[0].position,e[0].color=els[0]; e[1].position,e[1].color=els[-1]
        for q in els[1:-1]: z=e.new(q[0]); z.color=q[1]
        lk(x,c.inputs[0]); return c.outputs[0]
    def mix(a,b_,fac):
        q=nd('ShaderNodeMix'); q.data_type='RGBA'; lk(a,q.inputs[6]); lk(b_,q.inputs[7]); lk(fac,q.inputs[0]); return q.outputs[2]
    red=ramp(noi(5,1.2,2,5),[(.3,(.20,.006,.010,1)),(.7,(.47,.022,.016,1))])
    yel=ramp(noi(60,3,1,4),[(.3,(.62,.24,.03,1)),(.7,(.72,.44,.07,1))])
    st=ramp(noi(70,1.3,1,8,.3),[(.50,(0,0,0,1)),(.74,(.75,.75,.75,1))])
    pat=ramp(noi(3.2,1.6,1,3),[(.47,(0,0,0,1)),(.68,(1,1,1,1))])
    mm=nd('ShaderNodeMath'); mm.operation='MULTIPLY'; lk(st,mm.inputs[0]); 
    ad=nd('ShaderNodeMath'); ad.operation='ADD'; ad.use_clamp=True; ad.inputs[1].default_value=.22; lk(pat,ad.inputs[0]); lk(ad.outputs[0],mm.inputs[1])
    c=mix(red,yel,mm.outputs[0])
    sx=nd('ShaderNodeSeparateXYZ'); lk(u.outputs[0],sx.inputs[0])
    top=ramp(sx.outputs[1],[(.0,(1,1,1,1)),(.08,(.8,.8,.8,1)),(.19,(0,0,0,1)),(.88,(0,0,0,1)),(1,(.8,.8,.8,1))])
    g=nd('ShaderNodeRGB'); g.outputs[0].default_value=(.36,.30,.045,1); c=mix(c,g.outputs[0],top)
    vo=nd('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value=19; tc=nd('ShaderNodeTexCoord'); lk(tc.outputs['Object'],vo.inputs['Vector'])
    sp=ramp(vo.outputs['Distance'],[(.055,(.75,.75,.75,1)),(.10,(0,0,0,1))]); w_=nd('ShaderNodeRGB'); w_.outputs[0].default_value=(.72,.50,.24,1); c=mix(c,w_.outputs[0],sp)
    lk(c,b.inputs['Base Color']); b.inputs['Subsurface Weight'].default_value=.06; b.inputs['Subsurface Radius'].default_value=(.2,.06,.03); b.inputs['Coat Weight'].default_value=.35; b.inputs['Coat Roughness'].default_value=.12
    bp=nd('ShaderNodeBump'); bp.inputs['Strength'].default_value=.05; lk(noi(40,25,2,6),bp.inputs['Height']); lk(bp.outputs[0],b.inputs['Normal'])
    o=bpy.data.objects.new('apple',me); sc.collection.objects.link(o); me.materials.append(m)
    zmin=min(q[2] for q in v); o.location=(loc[0],loc[1],loc[2]-zmin)
    sm,_=mat('stem',(.10,.055,.025),.75); cu=bpy.data.curves.new('s','CURVE'); cu.dimensions='3D'; cu.bevel_depth=.034; cu.bevel_resolution=6; cu.use_fill_caps=True; sp_=cu.splines.new('BEZIER'); sp_.bezier_points.add(2)
    for q,(co_,ra) in zip(sp_.bezier_points,[((0,0,.33),.9),((.03,0,.66),.8),((.17,-.03,.98),1.45)]): q.co=co_; q.radius=ra; q.handle_left_type=q.handle_right_type='AUTO'
    so=bpy.data.objects.new('stem',cu); sc.collection.objects.link(so); cu.materials.append(sm); so.parent=o; o.rotation_euler=(radians(-7),radians(4),radians(200)); return [o,so]
r.image_settings.file_format='PNG'; r.image_settings.color_mode='RGBA'
def go(n):
    r.filepath=os.path.abspath(n+'.png'); t0=time.time(); bpy.ops.render.render(write_still=True); print('R',n,round(time.time()-t0,1),flush=True)
WH=arg('what','both')
if WH=='scale':
    st,_=mat('st',(.72,.74,.78),.30,1); dk,_=mat('dk',(.012,.013,.017),.25); lcd,_=mat('lcd',(.0,.0,.0),.35,0,0,1.45,(.10,.13,.15),.35)
    def box(l,s_,m,bv):
        bpy.ops.mesh.primitive_cube_add(size=1,location=l); q=bpy.context.object; q.scale=s_; bpy.ops.object.transform_apply(scale=True,location=False); q.data.materials.append(m); z=q.modifiers.new('b','BEVEL'); z.width=bv; z.segments=5; 
        for p in q.data.polygons: p.use_smooth=True
        q.modifiers.new('w','WEIGHTED_NORMAL'); return q
    box((0,0,.28),(3.7,3.7,.42),dk,.13); 
    q=box((0,-1.89,.28),(1.7,.03,.30),lcd,.012)
    lathe(rnd([(0,.50),(.5,.50),(.5,.62),(1.62,.64),(1.68,.72),(1.62,.72),(1.5,.70),(0,.70)],.03),st,'plate')
    apple((0,0,.70)); light((0,-5,1.2),(0,-1.8,.4),1.2,22,(.8,.9,1)); cam((0,-12.5,3.0),(0,0,1.18),74,.13,11.3); go('scale'+arg('sfx',''))
else:
    A=apple(); cam((0,-15,3.1),(0,0,1.42),64,.16,14.5); sfx=arg('sfx','')
    if WH in('table','all'):
        for q in A: q.hide_render=True
        go('table'+sfx)
        for q in A: q.hide_render=False
    if WH in('both','all'): go('both'+sfx)
    if WH in('cut','all'):
        r.film_transparent=True
        for q in bpy.data.objects:
            if q not in A and q.type=='MESH': q.visible_camera=False
        go('cut'+sfx)
    print('contact',world_to_camera_view(sc,co,Vector((0,0,0)))[:],'top',world_to_camera_view(sc,co,Vector((0,0,1.7)))[:])
'''
exec(compile(head+mid+tail,'apple','exec'))
