import sys,os;ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));sys.path.insert(0,ROOT+'/bl');from lib import *;from mathutils import noise;import time
from PIL import Image,ImageDraw,ImageFont
name=sys.argv[1];W=int(sys.argv[2]);spp=int(sys.argv[3]);s=reset(W,W*9//16,spp);OUT=ROOT+('/pl/' if W>1500 else '/st/pl_');R=random.Random(5)
T0=time.time()
def N(M):return M.node_tree,M.node_tree.nodes['Principled BSDF']
def bumpy(M,scale,st,dist=.02,detail=6):
    t,b=N(M);n=t.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=scale;n.inputs['Detail'].default_value=detail;c=t.nodes.new('ShaderNodeTexCoord');t.links.new(c.outputs['Object'],n.inputs['Vector']);u=t.nodes.new('ShaderNodeBump');u.inputs['Strength'].default_value=st;u.inputs['Distance'].default_value=dist;t.links.new(n.outputs[0],u.inputs['Height']);t.links.new(u.outputs[0],b.inputs['Normal']);return n
def quartz():
    P=[((1,.80,.50),.42,.55),((1,.90,.72),.38,.8),((.95,.62,.28),.45,.45),((1,.97,.9),.28,.95),((.72,.36,.15),.5,.2),((1,.74,.42),.45,.6),((.2,.13,.09),.35,0)];o=[]
    for i,(c,r,t) in enumerate(P):
        M=mat(f'q{i}',c,r,0,t);tr,b=N(M);n=bumpy(M,2.6,.55,.12,9);q=tr.nodes.new('ShaderNodeMapRange');q.inputs[3].default_value=r-.18;q.inputs[4].default_value=r+.25;tr.links.new(n.outputs[0],q.inputs[0]);tr.links.new(q.outputs[0],b.inputs['Roughness']);o.append(M)
    return o
def shot(f):s.render.filepath=OUT+name+'_'+f+'.jpg';bpy.ops.render.render(write_still=True);print(f,time.time()-T0,flush=True)
def depth(scale):
    M=bpy.data.materials.new('d');M.use_nodes=True;t=M.node_tree;t.nodes.clear();c=t.nodes.new('ShaderNodeCameraData');m=t.nodes.new('ShaderNodeMath');m.operation='DIVIDE';m.inputs[1].default_value=scale;e=t.nodes.new('ShaderNodeEmission');o=t.nodes.new('ShaderNodeOutputMaterial');t.links.new(c.outputs['View Z Depth'],m.inputs[0]);t.links.new(m.outputs[0],e.inputs[0]);t.links.new(e.outputs[0],o.inputs[0])
    bpy.context.view_layer.material_override=M;s.cycles.samples=1;s.cycles.use_denoising=False;s.camera.data.dof.use_dof=False;s.view_settings.view_transform='Raw';s.view_settings.look='None';s.render.image_settings.file_format='PNG';s.render.image_settings.color_depth='16';s.world.node_tree.nodes['Background'].inputs[1].default_value=0
    s.render.filepath=OUT+name+'_z.png';bpy.ops.render.render(write_still=True)
def lightsoff():
    for o in s.objects:
        if o.type=='LIGHT':o.hide_render=True
    s.world.node_tree.nodes['Background'].inputs[1].default_value=0
c=bpy.data.collections.new('g');s.collection.children.link(c)
if name=='sand':
    G=grains(18);M=quartz();pts=[];d=.30
    for lay in range(3):
        for i in range(-62,63):
            for j in range(-22,95):
                x=(i+.5*(j%2)+R.uniform(-.35,.35))*d;y=(j+R.uniform(-.35,.35))*d;h=1.0*noise.noise(Vector((x*.12,y*.12,0)))+.35*noise.noise(Vector((x*.4,y*.4,3)))
                if abs(x)<4+max(0,y+4)*.42:pts.append((x,y,h-lay*.19+R.uniform(-.1,.12),R.choice((.12,.16,.19,.22,.25))*R.uniform(.9,1.1)))
    instance(c,G,M,pts,(28,24,12,20,6,14,3));sky(8,.10,-50);sun(20,-128,11,(1,.74,.46));C=cam(0,0,60);aim(C,(0,-7,3.2),(0,2,.2),7.4);C.data.dof.aperture_fstop=.16
    shot('b');depth(40)
if name=='title':
    # grains seen from above; those inside the letters glow
    G=grains(18,2);M=quartz();im=Image.new('L',(1600,900));g=ImageDraw.Draw(im);F=ROOT+'/../fonts/Fraunces-SemiBold.ttf'
    fs={'The':ImageFont.truetype(F,165),'Transistor':ImageFont.truetype(F,196)}
    for t,y in(("The",265),("Transistor",455)):g.text((800,y),t,255,font=fs[t],anchor='mm')
    A=np.asarray(im);E=[]
    for i in range(3):m=M[[0,1,3][i]].copy();b=m.node_tree.nodes['Principled BSDF'];b.inputs['Emission Color'].default_value=(1,.50,.14,1);b.inputs['Emission Strength'].default_value=0;E.append(m)
    d=.155;nx,ny=88,54;P=[];Q=[]
    for lay in range(3):
        for i in range(-nx,nx+1):
            for j in range(-ny,ny+1):
                x=(i+.5*(j%2)+R.uniform(-.3,.3))*d*.78;y=(j+R.uniform(-.3,.3))*d*.78;z=.25*noise.noise(Vector((x*.35,y*.35,0)))-lay*.1+R.uniform(-.04,.04);r=R.choice((.075,.09,.1,.115))*R.uniform(.9,1.1)
                u=int(800+x/16*1600);v=int(450-y/16*1600);on=lay<2 and 0<=u<1600 and 0<=v<900 and A[v,u]>128;(Q if on else P).append((x,y,z,r))
    print(len(P),len(Q));instance(c,G,M,P,(28,24,12,20,6,14,3));instance(c,G,E,Q,(1,1,1))
    sky(8,.07,-50);sun(24,-150,7,(1,.74,.46));C=cam(0,0,50);aim(C,(0,-5.2,15.2),(0,-.0,0));C.data.dof.aperture_fstop=1.2
    shot('b');lightsoff()
    for m in E:m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=.34
    shot('g')
if name in('phone','end'):
    # sand as a displaced sheet, 1 unit = 1 mm
    end=name=='end'
    pc=Vector((0,0,5));tilt=(math.radians(16),math.radians(-3.5),math.radians(-7));from mathutils import Euler;Rm=Euler(tilt).to_matrix();Ri=Rm.transposed()
    n=700;L=700;ys=-260;vs=[];fs=[]
    for j in range(n+1):
        for i in range(n+1):
            u=i/n*2-1;x=L*(.25*u+.75*u**3);v=j/n;y=ys+(.45*v+.55*v**3)*1500
            z=9*noise.noise(Vector((x*.012,y*.012,1)))+3.5*math.sin(y*.075+1.5*noise.noise(Vector((x*.01,y*.01,5)))*3)*noise.noise(Vector((x*.006,y*.006,8)))*1.6+2.2*noise.noise(Vector((x*.05,y*.05,2)))+.7*noise.noise(Vector((x*.21,y*.21,2)))
            q=Ri@(Vector((x,y,0))-pc);inside=max(abs(q.x)-76,abs(q.y)-38)
            # the phone sits in a shallow dent; sand is heaped over its left end
            top=(Rm@Vector((q.x,q.y,4.6))+pc).z;bot=(Rm@Vector((q.x,q.y,-4.6))+pc).z
            w=min(1,max(0,inside/26));w=w*w*(3-2*w);z=(1-w)*(bot+1.2*max(0,1.4*noise.noise(Vector((x*.06,y*.06,4)))+.8))+w*z if inside<26 else z
            z=(1-w)*min(z,bot+5.6)+w*z
            heap=(-70+10*noise.noise(Vector((x*.05,y*.05,9)))+.25*(q.y+38)*.0)-q.x
            if inside<30:
                h=top-1.2+heap*.55;
                if h>z:z=min(h,top+5.5+1.5*noise.noise(Vector((x*.04,y*.04,1)))) if inside<0 else max(z,z+(min(h,top+5)-z)*(1-w))
            vs.append((x,y,z))
    for j in range(n):
        for i in range(n):a=j*(n+1)+i;fs.append((a,a+1,a+n+2,a+n+1))
    me=bpy.data.meshes.new('sand');me.from_pydata(vs,[],fs);me.polygons.foreach_set('use_smooth',[True]*len(fs));o=bpy.data.objects.new('sand',me);c.objects.link(o)
    M=mat('ss',(.6,.42,.26),.75);t,b=N(M);tc=t.nodes.new('ShaderNodeTexCoord');vo=t.nodes.new('ShaderNodeTexVoronoi');vo.inputs['Scale'].default_value=1.7;t.links.new(tc.outputs['Object'],vo.inputs['Vector']);cr=t.nodes.new('ShaderNodeValToRGB');e=cr.color_ramp;e.elements[0].color=(.30,.18,.10,1);e.elements[1].color=(.92,.80,.62,1);k=e.elements.new(.45);k.color=(.66,.48,.30,1);se=t.nodes.new('ShaderNodeSeparateColor');t.links.new(vo.outputs['Color'],se.inputs[0]);t.links.new(se.outputs[0],cr.inputs[0]);t.links.new(cr.outputs[0],b.inputs['Base Color'])
    bu=t.nodes.new('ShaderNodeBump');bu.inputs['Strength'].default_value=.9;bu.inputs['Distance'].default_value=.5;bu.invert=True;t.links.new(vo.outputs['Distance'],bu.inputs['Height']);t.links.new(bu.outputs[0],b.inputs['Normal']);me.materials.append(M)
    def rbox(w,h,d,r,bev,m,z=0):
        cu=bpy.data.curves.new('p','CURVE');cu.dimensions='2D';cu.fill_mode='BOTH';sp=cu.splines.new('POLY');P=[]
        for cx,cy,a0 in((w/2-r,h/2-r,0),(-w/2+r,h/2-r,90),(-w/2+r,-h/2+r,180),(w/2-r,-h/2+r,270)):
            for a in range(0,91,6):P.append((cx+(r-bev)*math.cos(math.radians(a0+a)),cy+(r-bev)*math.sin(math.radians(a0+a))))
        sp.points.add(len(P)-1);[setattr(q,'co',(*p,0,1)) for q,p in zip(sp.points,P)];sp.use_cyclic_u=True;cu.extrude=max(1e-4,d/2-bev);cu.bevel_depth=bev;cu.bevel_resolution=5;cu.materials.append(m);o=bpy.data.objects.new('p',cu);c.objects.link(o);o.rotation_euler=tilt;o.location=pc+Rm@Vector((0,0,z));return o
    rbox(148,72,7.8,10,1.6,mat('fr',(.32,.33,.36),.22,1));scr=mat('scr',(.004,.004,.005),.06,0,em=(1,1,1),es=0,coat=1);rbox(143.5,67.5,.3,8.2,.1,scr,3.95)
    # loose grains on the glass and around
    G=grains(10,4,2);QM=quartz();pts=[]
    for k in range(520):
        x=-74+abs(R.gauss(0,1))*34;y=R.uniform(-34,34)
        if x<70:p=Rm@Vector((x,y,4.3))+pc;pts.append((*p,R.uniform(.22,.5)))
    if end:pts=pts[:300]
    instance(c,G,QM,pts)
    sky(5,.12,-30);sun(11,-62,6.5,(1,.55,.27),3)
    C=cam(0,0,50);loc=(8,-215,150) if not end else (0,-150,205);aim(C,loc,(0,8,0));C.data.dof.aperture_fstop=.012*50/8;C.data.dof.focus_distance=(Vector(loc)-Vector((0,-5,6))).length
    from bpy_extras.object_utils import world_to_camera_view as wc
    import json;bpy.context.view_layer.update();json.dump([list(wc(s,C,Rm@Vector((x,y,4.15))+pc))[:2] for x,y in((-71.75,-33.75),(71.75,-33.75),(71.75,33.75),(-71.75,33.75))],open(ROOT+'/pl/'+name+'.json','w'))
    shot('b');lightsoff();N(scr)[1].inputs['Emission Strength'].default_value=1.5;shot('g')
    if W>1500:depth(1500)
if name in('chipm','chipw'):
    im=bpy.data.images.load(ROOT+'/bl/die.png');ih=bpy.data.images.load(ROOT+'/bl/dieh.png');ih.colorspace_settings.name='Non-Color'
    M=mat('die',(1,1,1),.34,.9);t,b=N(M);a=t.nodes.new('ShaderNodeTexImage');a.image=im;h=t.nodes.new('ShaderNodeTexImage');h.image=ih;bu=t.nodes.new('ShaderNodeBump');bu.inputs['Strength'].default_value=.35;bu.inputs['Distance'].default_value=.01;t.links.new(h.outputs[0],bu.inputs['Height']);t.links.new(bu.outputs[0],b.inputs['Normal'])
    # thin-film colour shift with viewing angle
    lw=t.nodes.new('ShaderNodeLayerWeight');lw.inputs[0].default_value=.55;hs=t.nodes.new('ShaderNodeHueSaturation');hs.inputs['Saturation'].default_value=.95;mr=t.nodes.new('ShaderNodeMapRange');mr.inputs[3].default_value=.46;mr.inputs[4].default_value=.60;t.links.new(lw.outputs['Facing'],mr.inputs[0]);t.links.new(mr.outputs[0],hs.inputs['Hue']);t.links.new(a.outputs[0],hs.inputs['Color']);t.links.new(hs.outputs[0],b.inputs['Base Color'])
    bpy.ops.mesh.primitive_plane_add(size=10.19);d=bpy.context.object;d.data.materials.append(M)
    bpy.ops.mesh.primitive_cube_add(size=1);k=bpy.context.object;k.scale=(10.25,10.25,.5);k.location=(0,0,-.2502);k.data.materials.append(mat('si',(.12,.12,.14),.25,.6))
    bpy.ops.mesh.primitive_cube_add(size=1);k=bpy.context.object;k.scale=(15,14,.6);k.location=(0,0,-.8);k.data.materials.append(mat('pk',(.012,.03,.022),.45));gold=mat('au',(1,.66,.25),.25,1)
    for i in range(-13,14):
        for q in((i*.5,6.2,1),(i*.5,-6.2,1),(6.6,i*.44,0),(-6.6,i*.44,0)):
            bpy.ops.mesh.primitive_cube_add(size=1);k=bpy.context.object;k.scale=(.26,.7,.03) if q[2] else (.7,.26,.03);k.location=(q[0],q[1],-.49);k.data.materials.append(gold)
    bpy.ops.mesh.primitive_plane_add(size=400);k=bpy.context.object;k.location=(0,0,-1.1);k.data.materials.append(mat('tb',(.01,.01,.012),.35))
    G=grains(8,11,5);Q=quartz();z=min((v.co.z for v in G[2].data.vertices))
    g=G[2];g.hide_render=False;xs=[v.co.x for v in g.data.vertices];sc=.5/(max(xs)-min(xs));zM=max(v.co.z for v in g.data.vertices);g.scale=(sc,sc,-sc);g.location=(0,0,zM*sc-.006);g.data.materials.append(Q[1]);print('grain width',sc*(max(xs)-min(xs)))
    area((-6,5,7),(0,0,0),5,420,(1,.86,.68));area((7,3,4),(0,0,0),3,220,(.55,.72,1));area((-1.6,-1.5,1.6),(0,0,.2),.5,14,(1,.85,.62));area((0,9,5),(0,0,0),7,260,(1,1,1));s.world.node_tree.nodes['Background'].inputs[0].default_value=(.03,.035,.05,1)
    C=cam(0,0,60)
    if name=='chipm':aim(C,(0,-2.7,1.55),(0,.12,.14));C.data.dof.aperture_fstop=.4
    else:aim(C,(0,-17,16.5),(0,-.3,0));C.data.dof.aperture_fstop=.9
    from bpy_extras.object_utils import world_to_camera_view as wc
    import json;bpy.context.view_layer.update();json.dump(dict(g=list(wc(s,C,Vector((0,0,.2))))[:2],q=[list(wc(s,C,Vector((x,y,0))))[:2] for x,y in((-5.1,-5.1),(5.1,-5.1),(5.1,5.1),(-5.1,5.1))],m=[list(wc(s,C,Vector((x,y,0))))[:2] for x,y in((-1,-1),(1,-1),(1,1),(-1,1))]),open(ROOT+'/pl/'+name+'.json','w'))
    shot('b');depth(60)
print('DONE',time.time()-T0)
