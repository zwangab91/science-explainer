from lib import *
R=np.random.default_rng(5)
sc.render.film_transparent=True
def gh(x,y):return .10*np.sin(x*.35+1)*np.cos(y*.22)+.05*np.sin(x*.9)*np.sin(y*.7)+np.clip((y-14)*.012,0,2)
nx=200;vv=[];ff=[]
gx=np.linspace(-1,1,nx)
for j in range(nx):
    y=.2+90*(j/(nx-1))**1.8
    for i in range(nx):
        x=gx[i]*(8+y*1.1);vv.append((x,y,float(gh(x,y))))
for j in range(nx-1):
    for i in range(nx-1):q=j*nx+i;ff.append((q,q+1,q+nx+1,q+nx))
gm=mat('gm',(.03,.045,.014),1,noise=(.5,(.03,.05,.012),(.10,.10,.035),(1,1,1)));mesh('gr',vv,ff,gm)
gb=mat('gb',(.10,.14,.03),.55,noise=(.5,(.05,.095,.018),(.22,.21,.07),(1,1,1)))
nt=gb.node_tree;tr=nt.nodes.new('ShaderNodeBsdfTranslucent');rp=[n for n in nt.nodes if n.type=='VALTORGB'][0];nt.links.new(rp.outputs[0],tr.inputs[0]);ms=nt.nodes.new('ShaderNodeMixShader');ms.inputs[0].default_value=.45;o=nt.nodes['Material Output'];nt.links.new(nt.nodes['Principled BSDF'].outputs[0],ms.inputs[1]);nt.links.new(tr.outputs[0],ms.inputs[2]);nt.links.new(ms.outputs[0],o.inputs[0])
m=420000;y=.7+48*R.random(m)**2.3;x=R.uniform(-1,1,m)*(1.2+y*.75);z=gh(x,y);h=R.gamma(5,.05,m)*(.6+.5*np.sin(x*1.3)*np.cos(y*.9)+.4).clip(.35,1.4);an=R.uniform(0,6.28,m);ben=R.normal(.10,.10,(m,2))*h[:,None]*2.2;w=.0028+.0005*y*.5
dx,dy=w*np.cos(an),w*np.sin(an)
P=[np.stack([x-dx,y-dy,z],1),np.stack([x+dx,y+dy,z],1),np.stack([x+dx*.7+ben[:,0]*.35,y+dy*.7+ben[:,1]*.35,z+h*.55],1),np.stack([x-dx*.7+ben[:,0]*.35,y-dy*.7+ben[:,1]*.35,z+h*.55],1),np.stack([x+ben[:,0],y+ben[:,1],z+h],1)]
B=np.stack(P,1).reshape(-1,3);k=np.arange(m)[:,None]*5
me=bpy.data.meshes.new('b');F=np.concatenate([k+[0,1,2],k+[0,2,3],k+[3,2,4]]);me.vertices.add(len(B));me.vertices.foreach_set('co',B.astype('f4').ravel());me.loops.add(F.size);me.loops.foreach_set('vertex_index',F.ravel().astype('i4'));me.polygons.add(len(F));me.polygons.foreach_set('loop_start',np.arange(len(F),dtype='i4')*3);me.polygons.foreach_set('loop_total',np.full(len(F),3,'i4'));me.update();me.validate();ob=bpy.data.objects.new('b',me);sc.collection.objects.link(ob);me.materials.append(gb)
# flowers
fl=mat('fl',(.85,.80,.66),.6);ye=mat('ye',(.8,.5,.06),.6)
for i in range(150):
    yy=1.6+16*R.random()**1.8;xx=R.uniform(-1,1)*(1+yy*.7);zz=float(gh(xx,yy))+R.uniform(.22,.42);s=R.uniform(.010,.017);sph((xx,yy,zz),s,ye,(1,1,.6),12)
    v=[];f=[]
    for q in range(11):
        a=q*6.283/11+R.uniform(-.1,.1);c,d=math.cos(a),math.sin(a);n=len(v);v+=[(xx+c*s*.6-d*s*.3,yy+d*s*.6+c*s*.3,zz),(xx+c*s*.6+d*s*.3,yy+d*s*.6-c*s*.3,zz),(xx+c*s*2.6,yy+d*s*2.6,zz+s*.35)];f.append((n,n+1,n+2))
    mesh('f',v,f,fl,False)
# tree line
lf=mat('lf',(.035,.055,.018),.7);tk=mat('tk',(.05,.035,.025),.9);Q=[]
for i in range(95):
    yy=R.uniform(75,135);xx=R.uniform(-1,1)*yy*.95
    if abs(xx-6)<13 and R.random()<.75:continue
    H_=R.uniform(5,12);r=H_*R.uniform(.30,.45);base=float(np.clip((yy-14)*.012,0,2));cyl((xx,yy,base+H_*.25),.22,H_*.5,tk,v=8)
    for b in range(16):
        c=np.array([xx,yy,base+H_*.52])+R.normal(0,1,3)*[r*.55,r*.55,H_*.19];n=560;p=R.normal(0,1,(n,3));p*=((R.random(n)**.4)/np.linalg.norm(p,axis=1))[:,None]*r*.52;Q.append(c+p)
Q=np.concatenate(Q);n=len(Q);a=R.normal(size=(n,3));a/=np.linalg.norm(a,axis=1)[:,None];b=np.cross(a,R.normal(size=(n,3)));b/=np.linalg.norm(b,axis=1)[:,None];s=.22
mesh('lv',np.stack([Q-a*s,Q-b*s*.6,Q+a*s,Q+b*s*.6],1).reshape(-1,3).tolist(),(np.arange(n)[:,None]*4+np.arange(4)).tolist(),lf,False)
# far ridges
for D,Hh,c,sd in((420,17,(.055,.055,.085),3),(800,46,(.13,.10,.13),7),(1500,115,(.27,.17,.17),9)):
    M=mat('r%d'%D,(0,0,0),1,em=c,es=1);xs=np.linspace(-D*1.1,D*1.1,400);g=np.random.default_rng(sd);y_=sum(np.sin(xs/D*f*3+g.uniform(0,6))*1/f for f in(1,2.3,4.1,7.7,15,29))
    z_=Hh*(.55+.28*y_);v=[(q,D,-40) for q in xs]+[(q,D,float(w_)) for q,w_ in zip(xs,z_)];k=len(xs);mesh('rg',v,[(i,i+1,k+i+1,k+i) for i in range(k-1)],M,False)
L=bpy.data.lights.new('s','SUN');L.energy=1.1;L.color=(1,.52,.24);L.angle=.03;o=bpy.data.objects.new('s',L);sc.collection.objects.link(o);o.rotation_euler=(math.radians(-83),0,math.radians(-28))
w=sc.world.node_tree;tc=w.nodes.new('ShaderNodeTexCoord');se=w.nodes.new('ShaderNodeSeparateXYZ');rm=w.nodes.new('ShaderNodeValToRGB');w.links.new(tc.outputs['Generated'],se.inputs[0]);w.links.new(se.outputs[2],rm.inputs[0]);w.links.new(rm.outputs[0],BG.inputs[0]);E=rm.color_ramp.elements
E[0].position=0;E[0].color=(1,.50,.22,1);E[1].position=.8;E[1].color=(.03,.06,.17,1);k=E.new(.10);k.color=(.80,.42,.32,1);k=E.new(.28);k.color=(.22,.22,.37,1);BG.inputs[1].default_value=.75
cam=bpy.data.cameras.new('c');cam.sensor_width=36;cam.lens=18/math.tan(math.radians(33));cam.clip_end=5000;o=bpy.data.objects.new('c',cam);sc.collection.objects.link(o);o.location=(0,0,1.15);o.rotation_euler=(math.radians(90),0,0);sc.camera=o
sc.render.resolution_x=int(2400*Q_) if 0 else int(2400*float(A.get('q',1)));sc.render.resolution_y=int(1350*float(A.get('q',1)))
sc.render.filepath='/root/f/a/meadow.exr';bpy.ops.render.render(write_still=True)
