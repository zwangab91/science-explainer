from lib import *
import json
random.seed(11);R=np.random.default_rng(5)
bark=mat('bark',(.12,.085,.06),.9,bump=(14,1.,8),noise=(5,(.05,.036,.026),(.17,.125,.09),(1,1,.25)))
leaf=mat('leaf',(.10,.20,.035),.5);I=leaf.node_tree.nodes['Principled BSDF'].inputs
nt=leaf.node_tree;oi=nt.nodes.new('ShaderNodeTexNoise');oi.inputs['Scale'].default_value=1.4;g=nt.nodes.new('ShaderNodeNewGeometry');nt.links.new(g.outputs['Position'],oi.inputs['Vector']);rp=nt.nodes.new('ShaderNodeValToRGB');rp.color_ramp.elements[0].color=(.05,.12,.02,1);rp.color_ramp.elements[1].color=(.26,.33,.05,1);rp.color_ramp.elements[0].position=.35;rp.color_ramp.elements[1].position=.65;nt.links.new(oi.outputs[0],rp.inputs[0]);nt.links.new(rp.outputs[0],I['Base Color'])
tr=nt.nodes.new('ShaderNodeBsdfTranslucent');nt.links.new(rp.outputs[0],tr.inputs[0]);ms=nt.nodes.new('ShaderNodeMixShader');ms.inputs[0].default_value=.4;out=nt.nodes['Material Output'];nt.links.new(nt.nodes['Principled BSDF'].outputs[0],ms.inputs[1]);nt.links.new(tr.outputs[0],ms.inputs[2]);nt.links.new(ms.outputs[0],out.inputs[0])
v=[];f=[];SK=[];TIPS=[]
def ring(c,d,r,k):
    d=d.normalized();a=d.orthogonal().normalized();b_=d.cross(a);i0=len(v)
    for j in range(k):
        t=2*math.pi*j/k;v.append(tuple(c+(a*math.cos(t)+b_*math.sin(t))*r))
    return i0
def branch(p,d,L,r,dep):
    k=max(5,int(16*r**.4*1.6));n=max(3,int(L/.22));prev=None;c=p.copy();ref=V((.3,.7,.2)).normalized()
    a=d.orthogonal().normalized()
    for i in range(n+1):
        u=i/n;rr=r*(1-.42*u)*(1+(.55*max(0,1-u*7) if dep==0 else 0));dn=d.normalized();a=(a-dn*a.dot(dn)).normalized();b_=dn.cross(a);i0=len(v)
        for j in range(k):
            t=2*math.pi*j/k;q=1+(.10*math.sin(3*t+u*4) if dep==0 else 0);v.append(tuple(c+(a*math.cos(t)+b_*math.sin(t))*rr*q))
        if prev is not None:
            for j in range(k):f.append((prev+j,prev+(j+1)%k,i0+(j+1)%k,i0+j))
        prev=i0;SK.append((c.x,c.y,c.z,rr))
        if i<n:
            d=(d.normalized()+V((random.gauss(0,.11),random.gauss(0,.11),random.gauss(.02,.07)))).normalized();c=c+d*L/n
            if dep>=1 and i>0 and random.random()<.5 and dep<5:sub(c,d,L*.62,r*(1-.42*u)*.42,dep+1)
        if dep>=4:TIPS.append(tuple(c))
    if dep<5:
        m=4 if dep==0 else random.choice((2,3))
        ph=random.uniform(0,6.28)
        for q in range(m):sub(c,d,L*random.uniform(.68,.86) if dep else 1.75*random.uniform(.85,1.15),r*.58*(.88 if m>2 else 1),dep+1,ph+q*6.28/m,.62 if dep==0 else .55)
def sub(c,d,L,r,dep,ph=None,sp=.8):
    if L<.12 or r<.003:TIPS.append(tuple(c));return
    ph=random.uniform(0,6.28) if ph is None else ph;a=d.orthogonal().normalized();b_=d.normalized().cross(a);s=sp*random.uniform(.75,1.25)
    e=(d.normalized()*math.cos(s)+(a*math.cos(ph)+b_*math.sin(ph))*math.sin(s)).normalized();e.z=e.z*.85+.10;branch(c,e.normalized(),L,r,dep)
branch(V((0,0,-.1)),V((.03,0,1)),1.55,.30,0)
mesh('tree',v,f,bark)
T=np.array(TIPS);print('tips',len(T),T.min(0),T.max(0),flush=True)
nl=int(min(170000,len(T)*16));ix=R.integers(0,len(T),nl);P=T[ix]+R.normal(0,.085,(nl,3))
n=R.normal(size=(nl,3));n[:,2]+=.6;n/=np.linalg.norm(n,axis=1,keepdims=True);a=np.cross(n,R.normal(size=(nl,3)));a/=np.linalg.norm(a,axis=1,keepdims=True);b2=np.cross(n,a);s=R.uniform(.030,.055,(nl,1))
VV=np.stack([P-a*s,P-b2*s*.5+n*s*.12,P+a*s,P+b2*s*.5+n*s*.12],1).reshape(-1,3);FF=(np.arange(nl)[:,None]*4+np.arange(4)).tolist()
lv=mesh('leaves',VV.tolist(),FF,leaf,False)
# meadow
gm=mat('gm',(.05,.07,.02),1);
def gh(x,y):return -.045*(x*x*.18+y*y*.10)+.05*math.sin(x*.7+1)*math.cos(y*.5)
nx=160;vv=[];ff=[]
for j in range(nx):
    for i in range(nx):x=-22+44*i/(nx-1);y=-9+44*j/(nx-1);vv.append((x,y,gh(x,y)))
for j in range(nx-1):
    for i in range(nx-1):q=j*nx+i;ff.append((q,q+1,q+nx+1,q+nx))
mesh('gr',vv,ff,gm)
gb=mat('gb',(.10,.14,.03),.6,noise=(.9,(.055,.085,.018),(.20,.20,.06),(1,1,1)));m=190000
y=-7.2+17*R.random(m)**1.7;x=R.uniform(-1,1,m)*(3.2+(y+8.5)*.62);z=np.array([gh(p,q) for p,q in zip(x,y)]);h=R.uniform(.05,.17,m);an=R.uniform(0,6.28,m);lx,ly=R.normal(.03,.04,m),R.normal(0,.04,m);w=.006
B=np.stack([np.stack([x-w*np.cos(an),y-w*np.sin(an),z],1),np.stack([x+w*np.cos(an),y+w*np.sin(an),z],1),np.stack([x+lx,y+ly,z+h],1)],1).reshape(-1,3);mesh('blades',B.tolist(),(np.arange(m)[:,None]*3+np.arange(3)).tolist(),gb,False)
camera((.55,-13.2,1.25),(.55,0,3.05),33)
# sky
w=sc.world.node_tree;tc=w.nodes.new('ShaderNodeTexCoord');se=w.nodes.new('ShaderNodeSeparateXYZ');rm=w.nodes.new('ShaderNodeValToRGB');w.links.new(tc.outputs['Generated'],se.inputs[0]);w.links.new(se.outputs[2],rm.inputs[0]);w.links.new(rm.outputs[0],BG.inputs[0]);E=rm.color_ramp.elements
E[0].position=0;E[0].color=(1,.46,.17,1);E[1].position=.62;E[1].color=(.035,.075,.20,1);k=E.new(.10);k.color=(.78,.36,.24,1);k=E.new(.26);k.color=(.20,.19,.32,1)
import bpy_extras
P=[(proj(s[:3])+(s[3],)) for s in SK];json.dump(dict(sk=P,tips=[proj(p) for p in T[R.integers(0,len(T),1500)]]),open(os.path.join(OUT,'tree.json'),'w'))
sun=light('SUN',(0,0,5),3.2,(1,.56,.26),.03,None);sun.rotation_euler=(math.radians(74),0,math.radians(-52))
BG.inputs[1].default_value=.55;print(len(SK));render('tree_live')
lv.hide_render=True;render('tree_bare')
