from lib import *
from lib import _m
from mathutils import noise
R=np.random.default_rng(3)
def grain(loc,rad,M,sd):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=6,radius=1,location=loc);o=bpy.context.object;g=np.random.default_rng(sd);ax=g.uniform(.78,1.2,3)
    pl=g.normal(size=(11,3));pl/=np.linalg.norm(pl,axis=1)[:,None];ds=g.uniform(.74,.96,11)
    for v in o.data.vertices:
        p=np.array(v.co);d=pl@p;t=np.where(d>1e-3,ds/np.maximum(d,1e-3),9);r=-np.log(np.exp(-t*14).sum()+math.exp(-14*1.02))/14
        r+=.030*noise.noise(V(p*2.5+sd))+.012*noise.noise(V(p*8+sd))+.004*noise.noise(V(p*28+sd));v.co=V(p*r*ax*rad)
    o.rotation_euler=g.uniform(0,6,3);bpy.context.view_layer.update();mz=min((o.matrix_world@v.co).z for v in o.data.vertices);o.location.z-=mz;return _m(o,M)
def q(n,c,ab):
    M=mat(n,c,.22,tr=.93,ior=1.54,bump=(5,.10,8));N=M.node_tree;v=N.nodes.new('ShaderNodeVolumeAbsorption');v.inputs[0].default_value=(*ab,1);v.inputs[1].default_value=1.3;s=N.nodes.new('ShaderNodeVolumeScatter');s.inputs[0].default_value=(*ab,1);s.inputs[1].default_value=.55;a=N.nodes.new('ShaderNodeAddShader');N.links.new(v.outputs[0],a.inputs[0]);N.links.new(s.outputs[0],a.inputs[1]);N.links.new(a.outputs[0],N.nodes['Material Output'].inputs['Volume']);return M
Ms=[q('a',(1,.93,.80),(1,.80,.50)),q('b',(1,.97,.92),(1,.92,.80)),q('c',(1,.80,.55),(1,.62,.28)),q('d',(1,.95,.85),(1,.87,.66))]
# unit = 1 mm. five grains, 1 mm across
for i,(x,y) in enumerate(((-1.25,.05),(-.12,.42),(.18,-.72),(1.12,.12),(1.95,-.75))):grain((x,y,.5),(.5,.52,.47,.51,.40)[i],Ms[i%4],20+i)
fl=mat('fl',(.008,.010,.014),.46,coat=.0,bump=(1.2,.05,6));cube((0,0,-.5),(80,80,1),fl)
def area(loc,to,sz,e,c):
    l=bpy.data.lights.new('a','AREA');l.energy=e;l.color=c;l.size=sz;o=bpy.data.objects.new('a',l);o.location=loc;o.rotation_euler=(V(to)-V(loc)).to_track_quat('-Z','Y').to_euler();sc.collection.objects.link(o)
area((-3.5,5,4.2),(0,0,.4),2.2,620,(1,.90,.76));area((5,2.5,3),(0,0,.3),2.5,260,(.55,.75,1));area((0,-4,7),(0,0,0),5,90,(.8,.88,1))
bg((.02,.03,.05),.5)
cam=bpy.data.cameras.new('c');cam.sensor_width=36;cam.lens=70;o=bpy.data.objects.new('c',cam);sc.collection.objects.link(o);o.location=(.35,-8.6,3.6);o.rotation_euler=(V((.35,-.1,.32))-o.location).to_track_quat('-Z','Y').to_euler();sc.camera=o;cam.dof.use_dof=True;cam.dof.focus_distance=9.2;cam.dof.aperture_fstop=2.2/10
cam.dof.aperture_fstop=1.4
sc.cycles.volume_bounces=2
sc.render.filepath='/root/f/a/sand.exr';bpy.ops.render.render(write_still=True)
