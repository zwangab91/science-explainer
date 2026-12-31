import os as _os;_ROOT=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
from lib import *
R=np.random.default_rng(int(A.get('seed',7)));random.seed(3)
bark=mat('bark',(.12,.1,.08),.9,noise=(3,(.045,.036,.028),(.17,.145,.115),(2.5,2.5,.35)));N=bark.node_tree
# bark bump: vertical ridges
t=N.nodes.new('ShaderNodeTexVoronoi');t.feature='DISTANCE_TO_EDGE';mp=N.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(14,14,2.2);tc=N.nodes.new('ShaderNodeTexCoord');N.links.new(tc.outputs['Object'],mp.inputs[0]);N.links.new(mp.outputs[0],t.inputs['Vector'])
B=N.nodes.new('ShaderNodeBump');B.inputs['Strength'].default_value=.9;B.inputs['Distance'].default_value=.03;N.links.new(t.outputs[0],B.inputs['Height']);N.links.new(B.outputs[0],N.nodes['Principled BSDF'].inputs['Normal'])
leaf=mat('leaf',(.10,.17,.03),.6);nt=leaf.node_tree;oi=nt.nodes.new('ShaderNodeObjectInfo');rp=nt.nodes.new('ShaderNodeValToRGB');rp.color_ramp.elements[0].color=(.06,.12,.02,1);rp.color_ramp.elements[1].color=(.20,.24,.04,1);nt.links.new(oi.outputs['Random'],rp.inputs[0]);nt.links.new(rp.outputs[0],nt.nodes['Principled BSDF'].inputs['Base Color'])
tr=nt.nodes.new('ShaderNodeBsdfTranslucent');tr.inputs[0].default_value=(.22,.30,.05,1);ms=nt.nodes.new('ShaderNodeMixShader');ms.inputs[0].default_value=.45;nt.links.new(nt.nodes['Principled BSDF'].outputs[0],ms.inputs[1]);nt.links.new(tr.outputs[0],ms.inputs[2]);nt.links.new(ms.outputs[0],nt.nodes['Material Output'].inputs[0])
def tree(k):
    v=[];f=[];tips=[]
    def limb(p,d,L,r,dep):
        n=max(4,int(L/(1.1 if dep==0 else .45)));m=22 if dep==0 else 7;prev=None;c=np.array(p,float);d=np.array(d,float)
        for i in range(n+1):
            u=i/n;rr=r*(1-.62*u if dep==0 else 1-.8*u)
            if dep==0:rr*=1+.55*max(0,1-c[2]/1.1)**2.2
            d/=np.linalg.norm(d);a=np.cross(d,[.3,.9,.1]);a/=np.linalg.norm(a);b=np.cross(d,a);i0=len(v)
            for j in range(m):
                q=2*math.pi*j/m;w=1+(.06*math.sin(3*q+k+c[2]*.3)+.05*math.sin(5*q+2*k)*(1+2*max(0,1-c[2])) if dep==0 else 0);v.append(tuple(c+(a*math.cos(q)+b*math.sin(q))*rr*w))
            if prev is not None:f.extend((prev+j,prev+(j+1)%m,i0+(j+1)%m,i0+j) for j in range(m))
            prev=i0
            if dep==0 and c[2]>H*.42 and i<n:
                for _ in range(2):
                    q=random.uniform(0,6.28);limb(c,(math.cos(q),math.sin(q),random.uniform(.25,.9)),random.uniform(2.2,4.6)*(1.15-.6*u),rr*.33,1)
            if dep==1 and i>1:
                tips.append(tuple(c))
                if random.random()<.6:q=random.uniform(0,6.28);limb(c,(d[0]+.8*math.cos(q),d[1]+.8*math.sin(q),d[2]+.2),L*.4,rr*.5,2)
            if dep==2:tips.append(tuple(c))
            c=c+d*L/n;d=d+np.array([random.gauss(0,.03 if dep==0 else .14) for _ in range(3)])*(1,1,.3)
    H=random.uniform(20,27);limb((0,0,-.3),(random.gauss(0,.025),random.gauss(0,.025),1),H,random.uniform(.20,.34),0)
    o=mesh('tr',v,f,bark);T=np.array(tips);nl=9000;P=T[R.integers(0,len(T),nl)]+R.normal(0,.38,(nl,3));n=R.normal(size=(nl,3));n[:,2]+=.8;n/=np.linalg.norm(n,axis=1,keepdims=True);a=np.cross(n,R.normal(size=(nl,3)));a/=np.linalg.norm(a,axis=1,keepdims=True);b=np.cross(n,a);s=R.uniform(.07,.14,(nl,1))
    V4=np.stack([P-a*s,P-b*s*.6,P+a*s,P+b*s*.6],1).reshape(-1,3);l=mesh('lv',V4.tolist(),(np.arange(nl)[:,None]*4+np.arange(4)).tolist(),leaf,False);return o,l
TR=[tree(k) for k in range(7)]
for o,l in TR:o.location=l.location=(0,-500,-100)
def gh(x,y):return .35*np.sin(x*.09+1)*np.cos(y*.07)+.12*np.sin(x*.31)*np.sin(y*.27+2)
# trees: random positions in a wedge, min spacing
Rm=420;pts=[];grid={}
dens=.032
M=int(dens*2*(Rm*Rm)*.62);xy=np.stack([R.uniform(-1,1,M*2)*Rm,R.uniform(0,1,M*2)*Rm],1);ok=(np.abs(xy[:,0])<xy[:,1]*.92+9)&(np.hypot(*xy.T)<Rm)&(np.hypot(*xy.T)>4.2)
for x,y in xy[ok]:
    if abs(x-.3)<1.5 and y<13:continue
    k=(int(x//2.2),int(y//2.2))
    if any(((x-p)**2+(y-q)**2)<4.4 for i in(-1,0,1) for j in(-1,0,1) for p,q in grid.get((k[0]+i,k[1]+j),[])):continue
    grid.setdefault(k,[]).append((x,y));pts.append((x,y))
print('trees',len(pts),'density',len(pts)/(.5*2*Rm*Rm*.8))
P=A.get('pass','full')
if P=='full':
    for x,y in pts:
        k=R.integers(0,7);z=float(gh(x,y));s=R.uniform(.8,1.2);ro=R.uniform(0,6.28);dd=math.hypot(x,y)
        for m in TR[k]:
            o=bpy.data.objects.new('i',m.data);o.location=(x,y,z);o.scale=(s*R.uniform(.9,1.1),)*2+(s,);o.rotation_euler=(R.normal(0,.02),R.normal(0,.02),ro);sc.collection.objects.link(o)
            if m is TR[k][1]:o.visible_shadow=False
# ground
gm=mat('gm',(.08,.06,.03),1,noise=(1.7,(.045,.04,.016),(.13,.10,.045),(1,1,1)),bump=(9,.8,8))
n=420;xs=np.linspace(-1,1,n);ys=np.linspace(0,1,n)**2.2*900-3;xx,yy=np.meshgrid(xs,ys);xx=xx*(yy*1.1+14);zz=gh(xx,yy)*np.clip(1.4-yy/600,0,1);mesh('g',np.stack([xx,yy,zz],-1).reshape(-1,3).tolist(),[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(n-1) for i in range(n-1)],gm)
gr=mat('gr',(.10,.16,.03),.7,noise=(.6,(.06,.11,.02),(.20,.22,.06),(1,1,1)))
def blades(m,ya,yb,h0,h1,mt,w,flat=0):
    y=ya+(yb-ya)*R.random(m)**2.;x=R.uniform(-1,1,m)*(y*.75+2.5);z=gh(x,y);h=R.uniform(h0,h1,m);an=R.uniform(0,6.28,m);lx,ly=R.normal(.0,h*.5),R.normal(0,h*.5);ww=w*(1+y*.05)
    B=np.stack([np.stack([x-ww*np.cos(an),y-ww*np.sin(an),z-.01],1),np.stack([x+ww*np.cos(an),y+ww*np.sin(an),z-.01],1),np.stack([x+lx,y+ly,z+h],1)],1).reshape(-1,3);mesh('b',B.tolist(),(np.arange(m)[:,None]*3+np.arange(3)).tolist(),mt,False)
blades(260000,1.2,75,.05,.26,gr,.007)
lit=mat('lit',(.2,.12,.05),.8,noise=(3,(.14,.07,.02),(.32,.20,.08),(1,1,1)));m=130000
y=1+45*R.random(m)**2;x=R.uniform(-1,1,m)*(y*.75+2.5);p=np.stack([x,y,gh(x,y)+.015],1);a=R.normal(size=(m,3));a[:,2]*=.25;a/=np.linalg.norm(a,axis=1,keepdims=True);q=np.cross(a,[0,0,1.]);s=R.uniform(.025,.05,(m,1));mesh('l',np.stack([p-a*s,p-q*s*.6,p+a*s,p+q*s*.6],1).reshape(-1,3).tolist(),(np.arange(m)[:,None]*4+np.arange(4)).tolist(),lit,False)
cm=camera((.3,-.6,1.65),(.3,30,1.65),25);cm.data.shift_y=.06
bg((.80,.86,.95),.8);sun=light('SUN',(0,0,5),3.0,(1,.72,.42),.03,None);sun.rotation_euler=(math.radians(66),0,math.radians(158))
sc.view_layers[0].use_pass_z=True
nt=None;c.max_bounces=5;c.transparent_max_bounces=2
# depth is written as an extra multilayer file
sc.render.image_settings.media_type='MULTI_LAYER_IMAGE';sc.render.image_settings.file_format='OPEN_EXR_MULTILAYER';sc.render.image_settings.color_depth='32'
sc.render.filepath=f'{_ROOT}/bl/t/forest_{P}.exr';bpy.ops.render.render(write_still=True);print('DONE',P)
