from bl import *
import json,time
W=int(os.environ.get('RW',1920));s=reset(W,W*9//16,int(os.environ.get('SPP',16)),3)
rng=np.random.default_rng(4)
F0=28.3;F1=54.2
# arrow through sphere : single mesh, two material slots by attribute colour (mix by facing)
sph=mat('s',(.32,.35,.42),1,.32)
def spinmat():
    m=bpy.data.materials.new('sp');m.use_nodes=True;nt=m.node_tree;b=nt.nodes['Principled BSDF']
    oi=nt.nodes.new('ShaderNodeObjectInfo')
    nt.links.new(oi.outputs['Color'],b.inputs['Base Color']);nt.links.new(oi.outputs['Color'],b.inputs['Emission Color'])
    b.inputs['Metallic'].default_value=.6;b.inputs['Roughness'].default_value=.3;b.inputs['Emission Strength'].default_value=.55
    return m
sm=spinmat()
prof=[(0,-.62),(.055,-.62),(.055,.38),(.15,.38),(0,.80)]
arrow=lathe('arrow',prof,20,sm);ball=lathe('ball',[(.27*math.sin(a),-.27*math.cos(a)) for a in np.linspace(0,math.pi,20)],32,sph)
arrow.data.polygons.foreach_set('use_smooth',[False]*len(arrow.data.polygons))
for o in(arrow,ball):o.hide_render=True
A=[];nx,ny,nz=9,13,5
for i in range(-nx,nx+1):
  for j in range(-2,ny+1):
    for k in range(-nz,nz+1):
      for b in(0,.5):
        p=Vector(((i+b)*1.75,(j+b)*1.75,(k+b)*1.75))
        o=bpy.data.objects.new('a',arrow.data);q=bpy.data.objects.new('b',ball.data)
        for x in(o,q):bpy.context.collection.objects.link(x);x.location=p
        d=rng.normal(size=3);d/=np.linalg.norm(d)
        o.rotation_mode='QUATERNION'
        A.append((o,d,rng.normal(size=(2,3)),rng.uniform(.6,1.6,2),rng.uniform(0,6,2),p))
area((-12,-8,14),(0,6,0),10,2600,(1,.86,.7));area((14,2,-8),(0,8,0),10,1800,(.35,.55,1));area((0,-9,2),(0,6,0),6,260)
# fog via depth: dark world + falloff handled in post w/ mist
s.view_layers[0].use_pass_mist=False
c=cam((0,-9,0),(0,6,0),38,1.6,9)
def state(t):
    # t absolute seconds. align amount
    al=smooth((t-40.4)/2.2)*(1-0)
    # a5: brief scramble then neighbours agree spreading from the centre
    return al
def frame(t):
    al=state(t);u=(t-F0)/(F1-F0)
    dolly=smooth((t-F0)/3.2)
    ang=.42*math.sin(u*2.6-.7)
    R=15-4.8*dolly-1.2*u;y=6
    loc=(R*math.sin(ang),y-R*math.cos(ang),1.2+2.0*math.sin(u*2.2))
    aim(c,loc,(0,y,0));c.data.dof.focus_distance=max(2,R-5.2)
    for o,d,w,f,ph,p in A:
        jig=(1-al)*.55+.07
        v=d+ .0
        v=v+w[0]*jig*.6*math.sin(t*f[0]*2.2+ph[0])+w[1]*jig*.6*math.sin(t*f[1]*2.7+ph[1])
        a=al
        if t>45.4: # "nobody": scatter again, then agreement spreads outward from one spot
            sc=smooth((t-45.5)/1.0);r=(p-Vector((0,2,0))).length
            sp=smooth((t-48.6-r*.24)/.9);a=max(1-sc,sp)
            v=d+w[0]*.33*math.sin(t*f[0]*2.2+ph[0])*(1-.8*sp)+w[1]*.33*math.sin(t*f[1]*2.7+ph[1])*(1-.8*sp)
        v=v/np.linalg.norm(v)
        jit=np.array((w[0][0]*math.sin(t*3*f[0]+ph[0]),w[0][1]*math.sin(t*3*f[1]+ph[1]),0))*.035
        tv=np.array((0,0,1.))+jit
        v=(1-a)*v+a*tv*1.0
        if a>0 and a<1: v=v+np.array((.25,.12,0))*math.sin(a*math.pi)
        v=v/np.linalg.norm(v)
        o.rotation_quaternion=Vector(v).to_track_quat('Z','Y')
        g=.5+.5*v[2];g=smooth(g)
        o.color=(*[BLUE[i]*(1-g)+GOLD[i]*g for i in range(3)],1)
