from ppl import *
from mathutils import noise as mn
R=np.random.default_rng(4)
# --- mountains and far shore
def fbm(x,y,o=6,ridged=False,seed=0):
    s=np.zeros_like(x);a=1;t=0
    for k in range(o):
        f=2**k;xx=x*f+seed*17.3+k*31;yy=y*f+k*13.7;i=np.floor(xx).astype(int);j=np.floor(yy).astype(int);u=xx-i;v=yy-j;u=u*u*(3-2*u);v=v*v*(3-2*v)
        h=lambda i,j:np.modf(np.abs(np.sin(i*127.1+j*311.7+seed)*43758.5453))[0]
        n=(h(i,j)*(1-u)+h(i+1,j)*u)*(1-v)+(h(i,j+1)*(1-u)+h(i+1,j+1)*u)*v
        if ridged:n=(1-abs(2*n-1))**1.6
        s+=a*n;t+=a;a*=.5
    return s/t
nx,ny=700,420;X=np.linspace(-9000,9000,nx);Y=np.linspace(0,1,ny)**1.5*9620+300;xx,yy=np.meshgrid(X,Y);xx=xx*(.12+yy/7000)
edge=420+60*np.sin(xx/260)+40*np.sin(xx/97+1);d=np.clip((yy-edge)/3800,0,1)
val=np.exp(-((xx+200)/900)**2)*.55 # valley opening
zz=-3+np.clip((yy-edge+14)*.45,0,5.5)+np.where(yy>edge,(yy-edge)*.05,0)*np.clip(1-val,0.3,1)+1300*d**1.15*(fbm(xx/2600,yy/2600,7,True,3)**1.5)*(1-val)*1.25
v=np.stack([xx,yy,zz],-1).reshape(-1,3);f=[(j*nx+i,j*nx+i+1,(j+1)*nx+i+1,(j+1)*nx+i) for j in range(ny-1) for i in range(nx-1)]
rock=mat('rock',(.12,.12,.12),.95);N=rock.node_tree;g=N.nodes.new('ShaderNodeNewGeometry');sp=N.nodes.new('ShaderNodeSeparateXYZ');N.links.new(g.outputs['Position'],sp.inputs[0]);nn=N.nodes.new('ShaderNodeSeparateXYZ');N.links.new(g.outputs['Normal'],nn.inputs[0])
ns=N.nodes.new('ShaderNodeTexNoise');ns.inputs['Scale'].default_value=.004;ns.inputs['Detail'].default_value=8;N.links.new(g.outputs['Position'],ns.inputs['Vector'])
def math_(op,a,b):
    m=N.nodes.new('ShaderNodeMath');m.operation=op
    for k,q in enumerate((a,b)):
        if isinstance(q,(int,float)):m.inputs[k].default_value=q
        else:N.links.new(q,m.inputs[k])
    return m.outputs[0]
snow=math_('MULTIPLY',math_('GREATER_THAN',math_('ADD',sp.outputs[2],math_('MULTIPLY',ns.outputs[0],700)),950),math_('GREATER_THAN',nn.outputs[2],.62))
mx=N.nodes.new('ShaderNodeMix');mx.data_type='RGBA';N.links.new(snow,mx.inputs[0])
r1=N.nodes.new('ShaderNodeValToRGB');N.links.new(math_('DIVIDE',sp.outputs[2],700),r1.inputs[0]);r1.color_ramp.elements[0].color=(.022,.035,.016,1);r1.color_ramp.elements[0].position=.25;r1.color_ramp.elements[1].color=(.13,.125,.12,1);r1.color_ramp.elements[1].position=.7
cs=[s for s in mx.inputs if s.type=='RGBA'];N.links.new(r1.outputs[0],cs[0]);cs[1].default_value=(.75,.78,.82,1);N.links.new([s for s in mx.outputs if s.type=='RGBA'][0],N.nodes['Principled BSDF'].inputs['Base Color'])
mesh('mtn',v.tolist(),f,rock,True)
# pines
pm=mat('pine',(.018,.032,.014),.9);PV=[]
for k in range(4):
    vv=[];ff=[]
    for l in range(13):
        zb=.10+l*.07;r=.20*(1-l/13.2)*R.uniform(.85,1.15);m=11;i0=len(vv)
        for a in range(m):
            q=2*math.pi*a/m+R.uniform(-.2,.2);rr=r*(1 if a%2 else .6)*R.uniform(.8,1.2);vv.append((rr*math.cos(q),rr*math.sin(q),zb-.05*rr/r))
        vv.append((0,0,zb+.13))
        ff+=[(i0+a,i0+(a+1)%m,i0+m) for a in range(m)]
    o=mesh('p',vv,ff,pm,False);o.location=(0,-900,-300);PV.append(o.data)
from mathutils import Euler
n=0
while n<5600:
    y=325+R.random()**1.6*1000;x=R.uniform(-1,1)*(.95*y+80)
    e=420+60*math.sin(x/260)+40*math.sin(x/97+1)
    if y<e+4:continue
    o=bpy.data.objects.new('t',PV[n%4]);h=R.uniform(13,27);o.scale=(h*.95,h*.95,h);o.rotation_euler=(0,0,R.uniform(0,6));o.location=(x,y,1.2+(y-e)*.034);sc.collection.objects.link(o);n+=1
# --- water
wm=mat('water',(.003,.008,.010),.03,ior=1.333,bump=None);N2=wm.node_tree;g2=N2.nodes.new('ShaderNodeNewGeometry');h=[]
mp=N2.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(.7,2.2,1);N2.links.new(g2.outputs['Position'],mp.inputs[0])
t=N2.nodes.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=.55;t.inputs['Detail'].default_value=3;N2.links.new(mp.outputs[0],t.inputs['Vector'])
B=N2.nodes.new('ShaderNodeBump');B.inputs['Strength'].default_value=.10;B.inputs['Distance'].default_value=.12;N2.links.new(t.outputs[0],B.inputs['Height']);N2.links.new(B.outputs[0],N2.nodes['Principled BSDF'].inputs['Normal'])
w=mesh('w',[(-6000,-60,0),(6000,-60,0),(6000,9000,0),(-6000,9000,0)],[(0,1,2,3)],wm,False)
# --- jetty
wood=mat('wood',(.2,.15,.1),.75,bump=(22,.5,6),noise=(6,(.12,.085,.055),(.30,.235,.17),(9,.5,3)))
for i in range(58):
    y=-12+i*.32
    cube((R.normal(0,.012),y,.46+R.normal(0,.003)),(1.75+R.normal(0,.03),.295,.045),wood,(R.normal(0,.004),R.normal(0,.004),R.normal(0,.006)),.008)
for x in(-.72,.72):cube((x,-3,.38),(.09,18.6,.12),wood)
for y in np.arange(-11,6.5,2.8):
    for x in(-.86,.86):cyl((x,y,.1),.075,1.5+(.0),wood,v=20)
pair(0,5.35,.485)
if not A.get('apart'):holdhands()
# lantern on the boards
met=mat('met',(.05,.05,.05),.4,1);lx,ly,lz=.62,4.75,.485
cyl((lx,ly,lz+.02),.075,.04,met,bv=.005);cyl((lx,ly,lz+.215),.07,.03,met,bv=.005);cyl((lx,ly,lz+.245),.035,.04,met)
for a in range(4):cyl((lx+.058*math.cos(a*1.571+.7),ly+.058*math.sin(a*1.571+.7),lz+.12),.004,.17,met,v=8)
tube([(lx-.06,ly,lz+.22),(lx-.05,ly,lz+.30),(lx,ly,lz+.335),(lx+.05,ly,lz+.30),(lx+.06,ly,lz+.22)],.004,met)
flame=mat('fl',(0,0,0),.5,em=(1,.50,.16),es=1);fl=sph((lx,ly,lz+.10),.020,flame,(1,1,2.1),24)
LP=light('POINT',(lx,ly,lz+.13),1,(1,.55,.22),.03)
CAM=A.get('cam','w')
cm=camera((2.6,-7.2,1.95),(2.6-2.0,10,1.95),23) if CAM=='w' else camera((.95,2.35,1.42),(.18,8,1.42),27)
cm.data.shift_y=.135 if CAM=='w' else .115
wt=sc.world.node_tree
P=A.get('pass','dome')
def em(o):
    pass
if P=='dome':
    bg((1,1,1),1);LP.data.energy=0;fl.hide_render=True
elif P=='lan':
    bg((0,0,0),0);LP.data.energy=26;flame.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=60
elif P=='vis':
    bg((1,1,1),1);LP.data.energy=0;fl.hide_render=True
    blk=mat('blk',(0,0,0),1);blk.node_tree.nodes['Principled BSDF'].inputs['Specular IOR Level'].default_value=0
    N2.nodes['Principled BSDF'].inputs['Base Color'].default_value=(0,0,0,1)
    for o in bpy.data.objects:
        if o.type in('MESH','CURVE') and o.name!='w':
            for s in o.material_slots:s.material=blk
elif P=='dusk':
    LP.data.energy=0;fl.hide_render=True
    tc=wt.nodes.new('ShaderNodeTexCoord');se=wt.nodes.new('ShaderNodeSeparateXYZ');rm=wt.nodes.new('ShaderNodeValToRGB');wt.links.new(tc.outputs['Generated'],se.inputs[0]);wt.links.new(se.outputs[2],rm.inputs[0]);wt.links.new(rm.outputs[0],BG.inputs[0]);E=rm.color_ramp.elements
    E[0].position=0;E[0].color=(1,.42,.13,1);E[1].position=.8;E[1].color=(.02,.045,.12,1);k=E.new(.07);k.color=(.9,.36,.17,1);k=E.new(.17);k.color=(.42,.27,.27,1);k=E.new(.34);k.color=(.10,.13,.25,1)
print('HOR',[proj((0,1e6,1.95 if CAM=='w' else 1.42)),proj((lx,ly,lz+.1))])
if A.get('crop'):
    x0,x1,y0,y1=map(float,A['crop'].split(','));r_=sc.render;r_.use_border=True;r_.use_crop_to_border=True;r_.border_min_x=x0;r_.border_max_x=x1;r_.border_min_y=1-y1;r_.border_max_y=1-y0
c.max_bounces=5;render(('test_' if A.get('crop') else '')+f'lake_{CAM}_{P}')
