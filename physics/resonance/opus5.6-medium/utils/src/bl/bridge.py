# London Millennium Bridge, looking north to St Paul's. metres; deck runs along +y, x = sideways
from lib import *
import json,random
P=ROOT+'inputs/people/';F=32;O=ROOT+'src/o/br/';shot=A['m'];os.makedirs(O+shot,exist_ok=True)
MT=json.load(open(P+'people.json'))
def pm(v):
    m=mat(f'p{v}',r=.75,tex=P+f'p{v}.png',alpha=True);return m
class Folk:
    def __init__(s,vs,poses=range(33)):
        s.n={};s.m={}
        for v in vs:
            b=open(P+f'p{v}.bin','rb').read();n=MT[v]['n'];k=n*3*(F+1);a=np.frombuffer(b,np.float32,k).reshape(F+1,n,3);uv=np.frombuffer(b,np.float32,n*2,k*8).reshape(n,2);M=pm(v);s.n[v]=(a,uv)
            # merge duplicated vertices so shading is smooth
            key=np.round(np.c_[a[0],a[8]],3);_,ix,inv=np.unique(key,axis=0,return_index=True,return_inverse=True);inv=inv.ravel()
            for f in poses:
                q=a[f][ix]*.01;me=bpy.data.meshes.new(f'm{v}_{f}');vv=np.c_[q[:,0],-q[:,2],q[:,1]]
                me.vertices.add(len(vv));me.vertices.foreach_set('co',vv.astype(np.float32).ravel());me.loops.add(n);me.loops.foreach_set('vertex_index',inv.astype(np.int32));me.polygons.add(n//3);me.polygons.foreach_set('loop_start',np.arange(0,n,3,dtype=np.int32));me.polygons.foreach_set('use_smooth',np.ones(n//3,bool))
                u=me.uv_layers.new();u.data.foreach_set('uv',uv.ravel());me.materials.append(M);me.update();me.validate();s.m[v,f]=me
FPS=24
# soft June daylight
S=WN.nodes.new('ShaderNodeTexSky');S.sun_elevation=math.radians(34);S.sun_rotation=math.radians(225);S.sun_disc=False;S.sun_intensity=.4
WN.links.new(S.outputs[0],BG.inputs[0]);BG.inputs[1].default_value=.13
sun((.55,.62,-.52),(1,.84,.62),4.2,.05)
def haze(m,k,col=(.70,.76,.84),e_=.62):
    N=m.node_tree;o=[q for q in N.nodes if q.type=='OUTPUT_MATERIAL'][0];src=o.inputs[0].links[0].from_socket;cd=N.nodes.new('ShaderNodeCameraData');M1=N.nodes.new('ShaderNodeMath');M1.operation='DIVIDE';M1.inputs[1].default_value=-k;M2=N.nodes.new('ShaderNodeMath');M2.operation='EXPONENT';e=N.nodes.new('ShaderNodeEmission');e.inputs[0].default_value=(*col,1);e.inputs[1].default_value=e_;x=N.nodes.new('ShaderNodeMixShader')
    N.links.new(cd.outputs['View Distance'],M1.inputs[0]);N.links.new(M1.outputs[0],M2.inputs[0]);N.links.new(M2.outputs[0],x.inputs[0]);N.links.new(e.outputs[0],x.inputs[1]);N.links.new(src,x.inputs[2]);N.links.new(x.outputs[0],o.inputs[0]);return m
alu=mat('alu',(.50,.52,.54),.38,.7);dk=mat('dk',(.33,.34,.35),.55,.3);stl=mat('stl',(.62,.64,.66),.25,1);gap=mat('gap',(.03,.03,.035),.9)
def deck(L0,L1,rail=True,pitch=.15,post=2.):
    os_=[cube((0,(L0+L1)/2,-.12),(4.3,L1-L0,.14),gap)]
    # planks run across the walking direction with visible gaps
    n=int((L1-L0)/pitch);v=[];f=[]
    for i in range(n):
        y=L0+i*pitch;k=len(v);y1=y+pitch*.93
        for z in(-.05,0):v+=[(-2,y,z),(2,y,z),(2,y1,z),(-2,y1,z)]
        f+=[(k+4,k+5,k+6,k+7),(k,k+1,k+5,k+4),(k+2,k+3,k+7,k+6),(k+1,k+2,k+6,k+5),(k+3,k,k+4,k+7)]
    os_.append(mesh('pl',v,f,dk,False))
    if rail:
        for s in(-1,1):
            os_.append(rod((s*2.12,L0,1.12),(s*2.12,L1,1.12),.03,stl,12))
            for z in(.2,.38,.56,.74,.92):os_.append(rod((s*2.1,L0,z),(s*2.1,L1,z),.006,stl,6))
            y=math.ceil(L0/post)*post
            while y<L1:os_.append(rod((s*2.02,y,-.1),(s*2.14,y,1.12),.02,stl,8));y+=post
            os_.append(rod((s*3.6,L0,.25),(s*3.6,L1,.25),.06,stl,12));os_.append(rod((s*3.75,L0,.15),(s*3.75,L1,.15),.06,stl,12))
            y=math.ceil(L0/8)*8
            while y<L1:os_.append(rod((s*1.9,y,-.18),(s*3.7,y,.2),.05,alu,10));y+=8
    return os_
def city():
    ston=haze(mat('st',(.42,.40,.36),.9),850);lead=haze(mat('ld',(.20,.23,.26),.6),850)
    y0=330
    def lat(pr,x,y,m,n=48):
        T=np.linspace(0,2*np.pi,n,endpoint=False);v=np.concatenate([np.stack([x+r*np.cos(T),y+r*np.sin(T),np.full(n,z)],-1) for r,z in pr]);f=[(i*n+k,i*n+(k+1)%n,(i+1)*n+(k+1)%n,(i+1)*n+k) for i in range(len(pr)-1) for k in range(n)];mesh('d',v,f,m)
    b=2.   # ground level relative to deck
    cube((0,y0,b+14),(74,36,30),ston);cube((0,y0-14,b+16),(30,24,34),ston)       # transept faces the bridge
    mesh('ped',[(-15,y0-26.5,b+33),(15,y0-26.5,b+33),(0,y0-26.5,b+40),(-15,y0,b+33),(15,y0,b+33),(0,y0,b+40)],[(0,1,2),(0,2,5,3),(1,4,5,2)],ston,False)
    for i in range(6):lat([(1.1,b+17),(1.,b+31)],-11+i*4.4,y0-27,ston,12)
    lat([(20,b+28),(20,b+40)],0,y0,ston);lat([(17.5,b+40),(17.5,b+55),(19,b+55.3),(19,b+56.5),(16.8,b+56.6),(16.8,b+62),(17.5,b+62.2)],0,y0,ston)
    for i in range(32):
        a=2*math.pi*i/32;rod((18.8*math.cos(a),y0+18.8*math.sin(a),b+40),(18.8*math.cos(a),y0+18.8*math.sin(a),b+55),.8,ston,8)
    lat([(17.2*math.cos(t),b+62+21*math.sin(t)) for t in np.linspace(0,1.38,16)]+[(3.4,b+83)],0,y0,lead,64)
    lat([(4.2,b+82.5),(4.2,b+84),(3.,b+84.2),(3.,b+92),(3.4,b+92.3),(2.2,b+94),(1.6,b+97),(.9,b+99),(1.,b+100),(.2,b+101.2),(.15,b+105)],0,y0,ston,20);rod((-1.1,y0,b+103.4),(1.1,y0,b+103.4),.18,ston)
    for x in(-44,):
        for dx in(0,14):cube((x+dx,y0,b+22),(10,10,46),ston);lat([(4.5,b+45),(4,b+54),(3.4,b+55),(2,b+61),(.3,b+66)],x+dx,y0,ston,20)
    r=random.Random(7);cols=[(.36,.25,.18),(.45,.41,.35),(.30,.32,.35),(.42,.30,.22)]
    ms=[haze(mat(f'c{i}',c_,.9),850) for i,c_ in enumerate(cols)];wn=haze(mat('wn',(.05,.07,.10),.15),850)
    for s in(-1,1):
        x=13
        while x<330:
            w=r.uniform(16,34);h=r.uniform(15,27);y=218+r.uniform(0,22)+(x-13)*.0;m=r.choice(ms);cube((s*(x+w/2),y,h/2-9),(w-.6,30,h+10),m)
            nz=int(h/3.6);nx=int(w/3)
            for a in range(nz):cube((s*(x+w/2),y-15.05,-1.5+a*3.6),(w-3,.12,1.7),wn)
            for q in range(nx+1):cube((s*(x+1.2+q*(w-2.6)/max(1,nx)),y-15.2,h/2-7),(.9,.4,h+4),m)
            x+=w
        x=30
        while x<300:
            w=r.uniform(18,40);h=r.uniform(24,42);cube((s*(x+w/2),285+r.uniform(-10,30),h/2-6),(w,30,h+8),r.choice(ms));x+=w+r.uniform(0,6)
    cube((0,300,-6),(900,180,12),ston)
    wt=haze(mat('wa',(.055,.060,.048),.08,bump=(.55,.55,.6,(1,.55,1))),520);bpy.ops.mesh.primitive_plane_add(size=1400,location=(0,300,-11));bpy.context.object.data.materials.append(wt)
AMP=.07 if shot in('crowd','calm') else .045;fb=.5
if shot in('crowd','calm'):
    root=bpy.data.objects.new('deck',None);sc.collection.objects.link(root)
    for o in deck(-6,206):o.parent=root
    city()
    FK=Folk(range(8));rg=random.Random(11);ppl=[]
    LEN=95
    for lane in range(9):
        x=-1.72+lane*.43;y=-14+rg.uniform(0,1.5);dr=1 if lane not in(1,4,6) else -1
        while y<LEN:
            v=rg.randrange(8);ppl.append([v,x+rg.uniform(-.09,.09),y,dr,rg.random(),rg.uniform(.95,1.05)*(.97)]);y+=rg.uniform(1.0,2.3)
    ob=[]
    for v,x,y,dr,ph,s in ppl:
        o=bpy.data.objects.new('p',FK.m[v,0]);sc.collection.objects.link(o);o.scale=(s,)*3;o.rotation_euler=(0,0,math.pi if dr>0 else 0);o.parent=root;ob.append(o)
    print('people',len(ppl))
    look((-.55,-5.6,2.85),(.0,60,6.6),38) if shot=='crowd' else look((-1.9,-6.,4.6),(-.2,60,-3.),44)
    N=int(A.get('n',246));fr=[int(q) for q in A['f'].split(',')] if 'f' in A else range(N)
    sp=1.05   # m/s, slow in a crowd
    for i in fr:
        t=i/FPS;ln=0
        if shot=='crowd':
            am=AMP*min(1,.45+t/9);root.location.x=am*math.sin(2*math.pi*fb*t);ln=-.045*am/AMP*math.sin(2*math.pi*fb*t-.5)
        for o,(v,x,y,dr,ph,s) in zip(ob,ppl):
            cyc=MT[v]['dir'][2]*.01*s;yy=y+dr*sp*t;o.location=(x,yy,0);k=int(((ph+sp*t/cyc)%1)*32);o.data=FK.m[v,k];o.rotation_euler=(0,ln*(1),math.pi if dr>0 else 0)
            o.hide_render=yy<-3.2 or yy>LEN+6
        render(O+shot+f'/{i:04d}.jpg')

if shot in('still','slide'):
    from walk import cycle
    dk2=deck(-9,30,True,.15,1.5);root=bpy.data.objects.new('deck',None);sc.collection.objects.link(root)
    for o in dk2:o.parent=root
    city();v=int(A.get('v',3));a,uv=None,None;FK=Folk([v],[32]);me=FK.m[v,32]
    o=bpy.data.objects.new('p',me);sc.collection.objects.link(o)
    b,uv=FK.n[v];key=np.round(np.c_[b[0],b[8]],3);_,ix=np.unique(key,axis=0,return_index=True);B=b[:32][:,ix]*.01;B=np.stack([-B[...,0],B[...,2],B[...,1]],-1)   # facing +y
    look((0,-5.2,1.35),(0,0,.83),36)
    N=48 if shot=='still' else 96;fr=[int(q) for q in A['f'].split(',')] if 'f' in A else range(N)
    for i in fr:                       # 2x slow motion: 48 film frames = one stride of 1 s
        t=i/48;D=AMP*math.sin(2*math.pi*fb*t) if shot=='slide' else 0
        root.location=(D,-(1.5*t%1.5),0)
        ph=(t*32+26)%32;k=int(ph);u=ph-k;p=B[k]*(1-u)+B[(k+1)%32]*u;p=p.copy();h=np.clip(p[:,2]/1.0,0,1);p[:,0]+=D*(1-.65*h*h*(3-2*h))
        me.vertices.foreach_set('co',p.astype(np.float32).ravel());me.update();render(O+shot+f'/{i:04d}.jpg')
if shot=='under':
    st2=mat('st2',(.55,.57,.60),.32,.9);blk=mat('blk',(.05,.05,.06),.4);gold=mat('gd',(.75,.42,.10),.3,.6);chrome=mat('ch',(.85,.86,.88),.08,1);wt=haze(mat('wa',(.055,.060,.048),.08,bump=(.55,.55,.6,(1,.55,1))),520);bpy.ops.mesh.primitive_plane_add(size=1400,location=(0,300,-11));bpy.context.object.data.materials.append(wt);city()
    cube((0,60,-.1),(4.3,160,.12),mat('un',(.40,.42,.44),.5,.6))
    for s_ in(-1,1):
        rod((s_*1.9,-20,-.3),(s_*1.9,140,-.3),.16,st2);rod((s_*3.6,-20,.1),(s_*3.6,140,.1),.06,st2,12);rod((s_*3.75,-20,-.0),(s_*3.75,140,-.0),.06,st2,12)
    for k in range(16):
        y=2+k*8;rod((-3.7,y,.05),(-1.9,y,-.35),.07,st2);rod((3.7,y,.05),(1.9,y,-.35),.07,st2);rod((-1.9,y,-.35),(1.9,y,-.35),.08,st2)
        if k%2==0:
            for s_ in(-1,1):
                P0=V((s_*1.75,y,-.42));P1=V((s_*.12,y+3.6,-.55));d=(P1-P0).normalized();L_=(P1-P0).length
                rod(P0,P0+d*L_*.34,.055,chrome);rod(P0+d*L_*.30,P0+d*L_*.74,.13,gold);rod(P0+d*L_*.72,P1,.06,st2);sph(P0,.09,st2,24);sph(P1,.09,st2,24)
            rod((-.6,y+3.6,-.55),(.6,y+3.6,-.55),.08,st2)
    area((-5,-1,-6),(0,8,0),8,8,(1,.9,.75),1100)
    look((-2.9,-3.6,-1.95),(.5,9,-.25),30);render(O+'under/0000.jpg')
if shot=='tac':
    S.sun_elevation=math.radians(12);BG.inputs[1].default_value=.035
    for q in list(WN.links):
        if q.to_node==BG:WN.links.remove(q)
    BG.inputs[0].default_value=(.42,.47,.54,1);BG.inputs[1].default_value=.75
    for o in sc.objects:
        if o.type=='LIGHT':o.data.energy=.9;o.data.color=(.85,.9,1);o.data.angle=.6
    hz=dict(col=(.42,.47,.54),e_=.75);con=haze(mat('con',(.20,.20,.20),.85),900,**hz);ste=haze(mat('ste',(.055,.075,.07),.6),900,**hz);wt=haze(mat('wa',(.03,.04,.042),.12,bump=(.18,.9,1.6,(1,.5,1))),800,**hz);hill=haze(mat('hi',(.035,.05,.035),1),900,**hz);line=haze(mat('li',(.5,.5,.46),.8),900,**hz)
    bpy.ops.mesh.primitive_plane_add(size=9000,location=(0,2000,-59));bpy.context.object.data.materials.append(wt)
    r=np.random.default_rng(3);xs=np.linspace(-1800,1800,240);h=40+sum(r.uniform(8,26)*np.sin(xs/r.uniform(60,500)+r.uniform(0,6)) for _ in range(7));h=np.clip(h,6,None)
    vv=[(x,1500,-60) for x in xs]+[(x,1560,z) for x,z in zip(xs,h)];mesh('h',vv,[(i,i+1,i+241,i+240) for i in range(239)],hill)
    W=11.9;Ls=853.;ny=426;y=np.linspace(0,Ls,ny);DP=2.44
    env=np.sin(2*np.pi*y/Ls)
    # deck cross-section: solid side girders, road slab
    cs=np.array([(-W/2,1.),(-W/2,-DP+1),(-W/2+.4,-DP+1),(-W/2+.4,0),(W/2-.4,0),(W/2-.4,-DP+1),(W/2,-DP+1),(W/2,1.),(W/2-.4,1.),(W/2-.4,.02),(-W/2+.4,.02),(-W/2+.4,1.)]);nc=len(cs)
    f=[(i*nc+k,i*nc+(k+1)%nc,(i+1)*nc+(k+1)%nc,(i+1)*nc+k) for i in range(ny-1) for k in range(nc)]
    dm=mesh('deck',np.zeros((ny*nc,3)),f,con,False)
    ls=[];lf=[]
    def twist(a):
        th=a*env;c_,s_=np.cos(th),np.sin(th);p=np.stack([cs[None,:,0]*c_[:,None]-cs[None,:,1]*s_[:,None],np.repeat(y[:,None],nc,1),cs[None,:,0]*s_[:,None]+cs[None,:,1]*c_[:,None]],-1);return p,c_,s_
    # road line, lamp posts, hangers, cables rebuilt per plate
    def tube_(pts,rad,m,name):
        cu=bpy.data.curves.new(name,'CURVE');cu.dimensions='3D';cu.bevel_depth=rad;cu.bevel_resolution=2
        for q in pts:
            s=cu.splines.new('POLY');s.points.add(len(q)-1)
            for a_,b_ in zip(s.points,q):a_.co=(*b_,1)
        o=bpy.data.objects.new(name,cu);cu.materials.append(m);sc.collection.objects.link(o);return o
    TH=69
    for yy in(0,Ls):
        for s in(-1,1):cube((s*W/2*1.05,yy,TH/2-30),(3.2,4,TH+60),ste)
        for z in(12,30,48,66):cube((0,yy,z),(W,2.4,2.4),ste)
    for s in(-1,1):rod((s*W/2,0,TH),(s*W/2,-340,0),.22,ste,10)
    fr=[int(q) for q in A['f'].split(',')] if 'f' in A else range(60);dyn=[]
    look((3.4,28,5.2),(-3.,300,5.5),30)
    for i in fr:
        for o in dyn:bpy.data.objects.remove(o)
        a=math.radians(38)*math.cos(math.pi*i/59);p,c_,s_=twist(a);dm.data.vertices.foreach_set('co',p.astype(np.float32).ravel());dm.data.update()
        cab=[];hg=[];lp=[]
        for s in(-1,1):
            ez=s*W/2*s_+c_*1.;ex=s*W/2*c_-s_*1.;zc=4+ (TH-4)*(2*y/Ls-1)**2+ez*.9
            cab.append(np.stack([np.full(ny,s*W/2)*1.,y,zc],-1))
            for j in range(8,ny-4,8):hg.append([(s*W/2,y[j],zc[j]),(ex[j],y[j],ez[j])])
            for j in range(12,ny-6,24):
                X0=s*(W/2-.2);lp.append([(X0*c_[j]-1*s_[j],y[j],X0*s_[j]+c_[j]),(X0*c_[j]-8*s_[j],y[j],X0*s_[j]+8*c_[j]),((X0-s*1.8)*c_[j]-8.3*s_[j],y[j],(X0-s*1.8)*s_[j]+8.3*c_[j])])
        rl=[[( -.1*s_[j],y[j],.1*c_[j]),(-.1*s_[j+1],y[j+1],.1*c_[j+1])] for j in range(0,ny-2,3)]
        dyn=[tube_(cab,.22,ste,'c'),tube_(hg,.045,ste,'h'),tube_(lp,.09,ste,'l'),tube_(rl,.05,line,'r')]
        render(O+f'tac/{i:04d}.jpg')
