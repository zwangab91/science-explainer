import bpy,numpy as np,sys,os,time,math
HERE=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,HERE)
import traj
from mathutils import Vector,Matrix
from scipy.spatial.transform import Rotation as Ro
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;sc.render.engine='CYCLES';cy=sc.cycles
cy.device='CPU';cy.use_denoising=True;cy.denoiser='OPENIMAGEDENOISE';cy.use_adaptive_sampling=True;cy.adaptive_threshold=.05;cy.max_bounces=6;cy.transmission_bounces=5;cy.caustics_reflective=False;cy.caustics_refractive=False
def mat(n,**k):
    m=bpy.data.materials.new(n);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF']
    for a,v in k.items():b.inputs[a.replace('_',' ')].default_value=v
    return m,b,m.node_tree
def N(t,ty,**k):
    n=t.nodes.new(ty)
    for a,v in k.items():
        if a[0]=='i' and a[1:].isdigit():n.inputs[int(a[1:])].default_value=v
        else:setattr(n,a,v)
    return n
# floor: honed dark stone tiles
fm,b,t=mat('floor',Roughness=.4,Specular_IOR_Level=.32);tc=N(t,'ShaderNodeTexCoord');n1=N(t,'ShaderNodeTexNoise');n1.inputs['Scale'].default_value=.09;n1.inputs['Detail'].default_value=12;n1.inputs['Roughness'].default_value=.62
t.links.new(tc.outputs['Object'],n1.inputs['Vector']);cr=N(t,'ShaderNodeValToRGB');e=cr.color_ramp.elements;e[0].position=.3;e[0].color=(.012,.020,.026,1);e[1].position=.75;e[1].color=(.055,.078,.088,1);t.links.new(n1.outputs[0],cr.inputs[0]);
br=N(t,'ShaderNodeTexBrick',offset=0);br.inputs['Scale'].default_value=1;br.inputs['Brick Width'].default_value=30;br.inputs['Row Height'].default_value=30;br.inputs['Mortar Size'].default_value=.18;br.inputs['Color1'].default_value=(1,1,1,1);br.inputs['Color2'].default_value=(.8,.8,.8,1);br.inputs['Mortar'].default_value=(.15,.14,.13,1)
mp=N(t,'ShaderNodeMapping');mp.inputs['Location'].default_value=(9,-1.5,0);mp.inputs['Rotation'].default_value=(0,0,.22);t.links.new(tc.outputs['Object'],mp.inputs[0]);t.links.new(mp.outputs[0],br.inputs['Vector'])
mx=N(t,'ShaderNodeMix',data_type='RGBA',blend_type='MULTIPLY');mx.inputs[0].default_value=1;t.links.new(cr.outputs[0],mx.inputs[6]);t.links.new(br.outputs[0],mx.inputs[7]);t.links.new(mx.outputs[2],b.inputs['Base Color'])
bu=N(t,'ShaderNodeBump');bu.inputs['Strength'].default_value=.25;bu.inputs['Distance'].default_value=.15;t.links.new(br.outputs[0],bu.inputs['Height']);t.links.new(bu.outputs[0],b.inputs['Normal'])
rr=N(t,'ShaderNodeMapRange');rr.inputs[3].default_value=.3;rr.inputs[4].default_value=.55;t.links.new(n1.outputs[0],rr.inputs[0]);t.links.new(rr.outputs[0],b.inputs['Roughness'])
bpy.ops.mesh.primitive_plane_add(size=600,location=(0,0,0));bpy.context.object.data.materials.append(fm)
# bench
wm,b,t=mat('wood',Roughness=.42,Coat_Weight=.15);im=N(t,'ShaderNodeTexImage',projection='BOX',projection_blend=.1);im.image=bpy.data.images.load(HERE+'/wood.jpg');tc=N(t,'ShaderNodeTexCoord');mp=N(t,'ShaderNodeMapping');mp.inputs['Scale'].default_value=(.035,.035,.035);t.links.new(tc.outputs['Object'],mp.inputs[0]);t.links.new(mp.outputs[0],im.inputs[0])
hs=N(t,'ShaderNodeHueSaturation');hs.inputs['Value'].default_value=.6;hs.inputs['Saturation'].default_value=1.05;t.links.new(im.outputs[0],hs.inputs['Color']);t.links.new(hs.outputs[0],b.inputs['Base Color'])
def box(x0,x1,y0,y1,z0,z1,m,bev=.35):
    bpy.ops.mesh.primitive_cube_add(size=1,location=((x0+x1)/2,(y0+y1)/2,(z0+z1)/2));o=bpy.context.object;o.scale=(x1-x0,y1-y0,z1-z0);bpy.ops.object.transform_apply(location=False,scale=True);q=o.modifiers.new('b','BEVEL');q.width=bev;q.segments=5;o.data.materials.append(m)
    for p in o.data.polygons:p.use_smooth=True
    return o
X=traj.XE;Z=traj.ZB
box(X-46,X,-22,46,Z-3,Z,wm);box(X-6,X-2.2,-18,-14,0,Z-3,wm);box(X-6,X-2.2,36,40,0,Z-3,wm);box(X-5,X-3.4,-14,36,Z-8,Z-3,wm)
# egg materials
sm,b,t=mat('shell',Roughness=.42,Subsurface_Weight=.25,Subsurface_Scale=.25,Subsurface_Radius=(1,.55,.35));n1=N(t,'ShaderNodeTexNoise');n1.inputs['Scale'].default_value=6;n1.inputs['Detail'].default_value=8
at=N(t,'ShaderNodeAttribute',attribute_name='rest');t.links.new(at.outputs['Vector'],n1.inputs['Vector']);cr=N(t,'ShaderNodeValToRGB');e=cr.color_ramp.elements;e[0].position=.25;e[0].color=(.50,.24,.12,1);e[1].position=.62;e[1].color=(.74,.42,.245,1);t.links.new(n1.outputs[0],cr.inputs[0])
ins=N(t,'ShaderNodeAttribute',attribute_name='inner');mx=N(t,'ShaderNodeMix',data_type='RGBA');mx.inputs[7].default_value=(.82,.74,.66,1);t.links.new(ins.outputs['Fac'],mx.inputs[0]);t.links.new(cr.outputs[0],mx.inputs[6]);t.links.new(mx.outputs[2],b.inputs['Base Color'])
n2=N(t,'ShaderNodeTexNoise');n2.inputs['Scale'].default_value=9;n2.inputs['Detail'].default_value=3;t.links.new(at.outputs['Vector'],n2.inputs['Vector']);bu=N(t,'ShaderNodeBump');bu.inputs['Strength'].default_value=.05;bu.inputs['Distance'].default_value=.05;t.links.new(n2.outputs[0],bu.inputs['Height']);t.links.new(bu.outputs[0],b.inputs['Normal'])
ym,b,t=mat('yolk',Base_Color=(1,.33,.012,1),Roughness=.16,Subsurface_Weight=.7,Subsurface_Scale=.45,Subsurface_Radius=(1,.45,.08),Coat_Weight=.6,Coat_Roughness=.05)
gm,b,t=mat('white',Base_Color=(.98,.94,.78,1),Roughness=.05,Transmission_Weight=.9,IOR=1.36)
lp=N(t,'ShaderNodeLightPath');tr=N(t,'ShaderNodeBsdfTransparent');tr.inputs[0].default_value=(.93,.92,.86,1);ms=N(t,'ShaderNodeMixShader');out=t.nodes['Material Output'];t.links.new(lp.outputs['Is Shadow Ray'],ms.inputs[0]);t.links.new(b.outputs[0],ms.inputs[1]);t.links.new(tr.outputs[0],ms.inputs[2]);t.links.new(ms.outputs[0],out.inputs[0])
va=N(t,'ShaderNodeVolumeAbsorption');va.inputs['Color'].default_value=(.97,.93,.70,1);va.inputs['Density'].default_value=.12;t.links.new(va.outputs[0],out.inputs['Volume'])
# lights
def area(loc,look,size,p,col,sy=None):
    d=bpy.data.lights.new('a','AREA');d.size=size;d.energy=p;d.color=col
    if sy:d.shape='RECTANGLE';d.size_y=sy
    o=bpy.data.objects.new('a',d);sc.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector(look)-Vector(loc)).to_track_quat('-Z','Y').to_euler();return o
area((-85,80,75),(12,14,5),42,300000,(1,.80,.58),60);area((70,-30,60),(12,14,5),60,60000,(.55,.72,1));area((60,70,25),(12,14,6),14,60000,(1,.62,.32),30)
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.10,.16,.24,1);w.node_tree.nodes['Background'].inputs[1].default_value=.5
# far wall + bokeh
bm,b,t=mat('wall',Base_Color=(.03,.045,.055,1),Roughness=.9);box(-400,400,230,240,0,300,bm)
rg=np.random.default_rng(4)
for i in range(26):
    c=[(1,.55,.2),(1,.7,.4),(1,.42,.15)][i%3];m,b,t=mat(f'k{i}',Emission_Color=(*c,1),Emission_Strength=float(rg.uniform(14,45)));m.cycles.emission_sampling='NONE'
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1.1,location=(rg.uniform(-190,230),rg.uniform(170,225),rg.uniform(8,130)));bpy.context.object.data.materials.append(m)
cam=bpy.data.objects.new('c',bpy.data.cameras.new('c'));sc.collection.objects.link(cam);sc.camera=cam;cam.data.dof.use_dof=True;cam.data.sensor_width=36
E=np.load(HERE+'/m/egg.npz');SH=np.load(HERE+'/m/shell.npz');SI=(np.concatenate([np.r_[np.zeros(np.sum(SH['L']==s)//2),np.ones(np.sum(SH['L']==s)//2)] for s in np.unique(SH['L'])])).astype('f4')
def me(name,v,f,m,rest=None,inner=None):
    d=bpy.data.meshes.new(name);d.vertices.add(len(v));d.vertices.foreach_set('co',np.asarray(v,'f4').ravel());d.loops.add(3*len(f));d.loops.foreach_set('vertex_index',np.asarray(f,'i4').ravel());d.polygons.add(len(f));d.polygons.foreach_set('loop_start',np.arange(0,3*len(f),3,dtype='i4'));d.polygons.foreach_set('use_smooth',np.ones(len(f),bool));d.update(calc_edges=True)
    if rest is not None:a=d.attributes.new('rest','FLOAT_VECTOR','POINT');a.data.foreach_set('vector',np.asarray(rest,'f4').ravel());a=d.attributes.new('inner','FLOAT','POINT');a.data.foreach_set('value',np.asarray(inner,'f4'))
    if name=='shell':d.set_sharp_from_angle(angle=math.radians(50))
    d.materials.append(m);o=bpy.data.objects.new(name,d);sc.collection.objects.link(o);return o
def simidx(t):return int(round(t*720)) if t<96/720 else int(min(140,round(96+(t-96/720)*240)))
def _kf():
    from scipy.ndimage import gaussian_filter1d as G
    M=len(traj.C);ti=np.searchsorted(traj.C,0);z=np.array([traj.pose(min(t,0))[1] for t in traj.C]);k=1-(z-z[ti])/(z[0]-z[ti]);k=np.r_[np.zeros(30),k];sg=5;kk=G(k,sg,mode='nearest')[30:]
    sh=kk;u=np.clip((np.arange(M)-44)/14,0,1);u=u*u*(3-2*u);return sh*(1-u)+u
KF=_kf()
def camera(n):
    M=len(traj.C);ti=np.searchsorted(traj.C,0);s=lambda a,b:(lambda x:x*x*(3-2*x))(np.clip((n-a)/(b-a),0,1))
    tf=np.searchsorted(traj.C,traj.Tl)
    k=KF[n]                      # follow the fall
    look=np.array([X+0.5,13,Z+1.6])*(1-k)+np.array([12.3,12.6,.4])*k
    dist=42*(1-k)+38*k-5*s(ti-5,M+20);el=math.radians(9*(1-k)+20*k+12*s(ti,M));az=math.radians(-58+16*n/M)
    p=look+dist*np.array([math.cos(el)*math.cos(az),math.cos(el)*math.sin(az),math.sin(el)])
    return p,look,dist
tmp=[]
def setup(n):
    global tmp
    for o in tmp:
        d=o.data;bpy.data.objects.remove(o);bpy.data.meshes.remove(d)
    tmp=[];t=traj.C[n]
    if t<1.5/720:
        x,z,r=traj.pose(t);v=Ro.from_euler('y',r).apply(E['V'])+[x,14,z];tmp.append(me('egg',v,E['T'],sm,E['V'],np.zeros(len(v))));fz=np.array([x,14,z])
    else:
        q=np.load(f'{HERE}/m/f{simidx(t):03d}.npz');tmp+=[me('shell',q['s'],SH['T'],sm,SH['V'],SI),me('w',q['w'],q['tw'],gm),me('y',q['y'],q['ty'],ym)];fz=np.array([12,14,.8])
    p,l,d=camera(n);cam.location=p;cam.rotation_euler=(Vector(l)-Vector(p)).to_track_quat('-Z','Y').to_euler();cam.data.lens=62;cam.data.dof.focus_distance=float(np.linalg.norm(p-fz))-1.2;cam.data.dof.aperture_fstop=.55;cam.data.lens_unit='MILLIMETERS'
sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';sc.view_settings.exposure=.4
sc.render.image_settings.file_format='JPEG';sc.render.image_settings.quality=95
def go(n,path,W=1920,spp=48):
    setup(n);sc.render.resolution_x=W;sc.render.resolution_y=W*9//16;sc.render.resolution_percentage=100;cy.samples=spp;sc.render.filepath=path;t=time.time();bpy.ops.render.render(write_still=True);print('R',n,round(time.time()-t,1),flush=True)
if __name__=='__main__':
    a=sys.argv[1:];W=int(a[1]);spp=int(a[2]);os.makedirs(a[3],exist_ok=True)
    for n in eval(a[0]):
        f=f'{a[3]}/{n:04d}.jpg'
        if not os.path.exists(f) or len(a)>4:go(n,f,W,spp)
