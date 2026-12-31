from lib import *
from PIL import Image
rng=np.random.default_rng(4)
def nz(x,y,s,seed,o=5):
    from mathutils import noise
    return noise.fractal(V((x*s+seed,y*s-seed,seed*1.7)),1.0,2.1,o)
# wall
M=bpy.data.materials.new('wall');M.use_nodes=True;N=M.node_tree;L=N.links.new;b=N.nodes['Principled BSDF'];b.inputs['Roughness'].default_value=.72;b.inputs['Specular IOR Level'].default_value=.35
def node(t,**k):
    n=N.nodes.new(t)
    for a,v in k.items():
        (setattr(n,a,v) if not a.startswith('i_') else n.inputs[a[2:].replace('_',' ')].__setattr__('default_value',v))
    return n
tc=node('ShaderNodeTexCoord');n1=node('ShaderNodeTexNoise',i_Scale=1.6,i_Detail=9,i_Roughness=.62);L(tc.outputs['Object'],n1.inputs['Vector'])
r=node('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].position=.30;e[0].color=(.36,.20,.09,1);e[1].position=.68;e[1].color=(.78,.62,.42,1);q=e.new(.48);q.color=(.66,.46,.26,1);L(n1.outputs[0],r.inputs[0])
n2=node('ShaderNodeTexNoise',i_Scale=22,i_Detail=8,i_Roughness=.7);L(tc.outputs['Object'],n2.inputs['Vector'])
mx=node('ShaderNodeMixRGB',blend_type='MULTIPLY');mx.inputs[0].default_value=.55;L(r.outputs[0],mx.inputs[1]);r2=node('ShaderNodeValToRGB');r2.color_ramp.elements[0].position=.3;r2.color_ramp.elements[0].color=(.45,.4,.35,1);r2.color_ramp.elements[1].position=.65;L(n2.outputs[0],r2.inputs[0]);L(r2.outputs[0],mx.inputs[2])
im=node('ShaderNodeTexImage');im.image=bpy.data.images.load(os.path.join(HERE,'horse.png'));im.image.colorspace_settings.name='Non-Color';im.extension='CLIP';mp=node('ShaderNodeMapping');mp.vector_type='POINT'
HW=2.35;HH=HW*.7;OX,OZ=-.98,.02
mp.inputs['Location'].default_value=(-OX/HW,-OZ/HH,0);mp.inputs['Scale'].default_value=(1/HW,1/HH,1);sx=node('ShaderNodeSeparateXYZ');cx=node('ShaderNodeCombineXYZ');L(tc.outputs['Object'],sx.inputs[0]);L(sx.outputs[0],cx.inputs[0]);L(sx.outputs[2],cx.inputs[1]);L(cx.outputs[0],mp.inputs[0]);L(mp.outputs[0],im.inputs[0])
m3=node('ShaderNodeMixRGB');mm=node('ShaderNodeMath',operation='MULTIPLY');mm.inputs[1].default_value=.93;L(im.outputs[0],mm.inputs[0]);L(mm.outputs[0],m3.inputs[0]);L(mx.outputs[0],m3.inputs[1]);m3.inputs[2].default_value=(.012,.011,.011,1);L(m3.outputs[0],b.inputs['Base Color'])
bp=node('ShaderNodeBump',i_Strength=.55,i_Distance=.02);L(n2.outputs[0],bp.inputs['Height']);L(bp.outputs[0],b.inputs['Normal'])
nx,nzv=420,260;v=[];f=[]
for j in range(nzv):
    for i in range(nx):
        x=-3.6+7.2*i/(nx-1);z=-1.6+4.4*j/(nzv-1);y=-.32*nz(x,z,.42,3.1,3)-.055*nz(x,z,2.2,7.7,6)-.010*nz(x,z,11,1.3,4)-.10*max(0,abs(x)-1.6)**1.6
        v.append((x,y,z))
for j in range(nzv-1):
    for i in range(nx-1):a=j*nx+i;f.append((a,a+1,a+nx+1,a+nx))
mesh('wall',v,f,M)
# rock ledge in front
Rk=mat('rk',(.42,.29,.17),.85,bump=(30,.5,8),noise=(3,(.20,.12,.06),(.55,.40,.25),(1,1,1)))
v=[];f=[];nx,ny=300,120
for j in range(ny):
    for i in range(nx):
        x=-3.4+6.8*i/(nx-1);y=-2.6+2.9*j/(ny-1);v.append((x,y,-.34+.10*nz(x,y,.9,5.5,4)+.018*nz(x,y,7,2.5,5)+.05*max(0,y+.6)))
for j in range(ny-1):
    for i in range(nx-1):a=j*nx+i;f.append((a,a+1,a+nx+1,a+nx))
led=mesh('ledge',v,f,Rk)
def gz(x,y): return -.34+.10*nz(x,y,.9,5.5,4)+.018*nz(x,y,7,2.5,5)+.05*max(0,y+.6)
from mathutils import noise as MN
CM=bpy.data.materials.new('stick');CM.use_nodes=True;n_=CM.node_tree;l_=n_.links.new;pb=n_.nodes['Principled BSDF'];pb.inputs['Specular IOR Level'].default_value=.45
def nd(t):return n_.nodes.new(t)
tc=nd('ShaderNodeTexCoord');sp=nd('ShaderNodeSeparateXYZ');l_(tc.outputs['Object'],sp.inputs[0])
nn=nd('ShaderNodeTexNoise');nn.inputs['Scale'].default_value=22;nn.inputs['Detail'].default_value=6;l_(tc.outputs['Object'],nn.inputs['Vector'])
ad=nd('ShaderNodeMath');ad.operation='MULTIPLY_ADD';ad.inputs[1].default_value=.16;l_(nn.outputs[0],ad.inputs[0]);l_(sp.outputs[0],ad.inputs[2])  # x + noise
bu=nd('ShaderNodeMapRange');bu.inputs[1].default_value=.16;bu.inputs[2].default_value=.30;l_(ad.outputs[0],bu.inputs[0]) # 0 burnt .. 1 wood
mp2=nd('ShaderNodeMapping');mp2.inputs['Scale'].default_value=(5,46,46);l_(tc.outputs['Object'],mp2.inputs[0]);gr=nd('ShaderNodeTexNoise');gr.inputs['Scale'].default_value=1.6;gr.inputs['Detail'].default_value=8;l_(mp2.outputs[0],gr.inputs['Vector'])
wr=nd('ShaderNodeValToRGB');wr.color_ramp.elements[0].position=.32;wr.color_ramp.elements[0].color=(.10,.052,.026,1);wr.color_ramp.elements[1].position=.68;wr.color_ramp.elements[1].color=(.40,.27,.16,1);l_(gr.outputs[0],wr.inputs[0])
vo=nd('ShaderNodeTexVoronoi');vo.feature='DISTANCE_TO_EDGE';mp3=nd('ShaderNodeMapping');mp3.inputs['Scale'].default_value=(52,78,78);l_(tc.outputs['Object'],mp3.inputs[0]);l_(mp3.outputs[0],vo.inputs['Vector']);vo.inputs['Scale'].default_value=1.
cr=nd('ShaderNodeMapRange');cr.inputs[1].default_value=0;cr.inputs[2].default_value=.16;l_(vo.outputs[0],cr.inputs[0])
an=nd('ShaderNodeTexNoise');an.inputs['Scale'].default_value=60;an.inputs['Detail'].default_value=5;l_(tc.outputs['Object'],an.inputs['Vector']);ar=nd('ShaderNodeValToRGB');ar.color_ramp.elements[0].position=.52;ar.color_ramp.elements[0].color=(.010,.010,.011,1);ar.color_ramp.elements[1].position=.74;ar.color_ramp.elements[1].color=(.20,.19,.18,1);l_(an.outputs[0],ar.inputs[0])
mc=nd('ShaderNodeMixRGB');l_(bu.outputs[0],mc.inputs[0]);l_(ar.outputs[0],mc.inputs[1]);l_(wr.outputs[0],mc.inputs[2]);l_(mc.outputs[0],pb.inputs['Base Color']);pb.inputs['Roughness'].default_value=.62
hm=nd('ShaderNodeMixRGB');l_(bu.outputs[0],hm.inputs[0]);l_(cr.outputs[0],hm.inputs[1]);l_(gr.outputs[0],hm.inputs[2]);b2=nd('ShaderNodeBump');b2.inputs['Strength'].default_value=1.;b2.inputs['Distance'].default_value=.0045;l_(hm.outputs[0],b2.inputs['Height']);l_(b2.outputs[0],pb.inputs['Normal'])
def stick(x,y,ln,r,ang,seed):
    n=260;k=72;v=[];f=[];zs=[]
    for i in range(n):
        u=i/(n-1);X_=ln*(u-.5);bx=.030*math.sin(2.3*u+seed)+.007*math.sin(9*u+seed);rr=r*(.62+.50*u)*(min(1,.30+7*u) if u<.1 else 1);rr*=1+.10*math.exp(-((u-.55)/.02)**2)+.08*math.exp(-((u-.27)/.02)**2)
        for j in range(k):
            t=2*math.pi*j/k;q=MN.noise(V((X_*30,math.cos(t)*1.5,math.sin(t)*1.5+seed)))*.13+.05*math.cos(3*t+1);jag=.03*MN.noise(V((9*math.cos(t),9*math.sin(t),seed))) if i in(0,n-1) else 0
            v.append((X_+jag,bx+rr*(1+q)*math.cos(t),rr*(1+q)*math.sin(t)))
    for i in range(n-1):
        for j in range(k):f.append((i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j))
    f.append(tuple(range(k)));f.append(tuple((n-1)*k+j for j in reversed(range(k))))
    o=mesh('s',v,f,CM,True);o.modifiers.new('e','EDGE_SPLIT').split_angle=.9
    a,b=(x-ln/2*math.cos(ang),y-ln/2*math.sin(ang)),(x+ln/2*math.cos(ang),y+ln/2*math.sin(ang));za,zb=gz(*a),gz(*b);lift=max(gz(x+(q-.5)*ln*math.cos(ang),y+(q-.5)*ln*math.sin(ang))-(za+(zb-za)*q) for q in np.linspace(0,1,21))
    o.location=(x,y,(za+zb)/2+lift+r*.5);o.rotation_euler=(0,-math.atan2(zb-za,ln),ang);bpy.context.view_layer.update();return o
S_=stick(.36,-1.60,.98,.030,.20,1.3)
def mx_(u,dz=0):return proj(S_.matrix_world@V((.98*(u-.5),.030*math.sin(2.3*u+1.3),dz)))
bl=mat('sh',(.012,.012,.013),.5)
for i in range(46):
    x,y=rng.normal(.02,.13),rng.normal(-1.66,.055);r=abs(rng.normal(0,.006))+.0022;bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1,radius=r,location=(x,y,gz(x,y)+r*.4),rotation=tuple(rng.uniform(0,6,3)));o=bpy.context.object;o.scale=(rng.uniform(.8,2.2),rng.uniform(.5,1),rng.uniform(.4,.9));o.data.materials.append(bl)
if A.get('cam')=='c': camera((.30,-2.50,.22),(.30,-1.58,gz(.3,-1.6)+.04),36,4,(.2,-1.63,gz(.2,-1.62)+.03))
else: camera((.25,-3.75,.62),(.12,0,.62),34,5.6,(.2,-.1,.7))
import json
if A.get('cam')=='c':json.dump(dict(a=mx_(.02),b=mx_(.98),up=mx_(.3,.018),mid=mx_(.3),e=mx_(.58),s=mx_(.05)),open(os.path.join(OUT,'stick.json'),'w'))
sfx='c' if A.get('cam')=='c' else 'w'
bg((.05,.07,.12),.22);render('cave_%s_amb'%sfx);bg((0,0,0),0)
a=light('POINT',(-1.25,-1.55,1.05),58,(1,.50,.17),.07);render('cave_%s_t1'%sfx);a.location=(-1.05,-1.70,1.22)
if sfx=='w':render('cave_w_t2')
