from lib import *
sys.path.insert(0,ROOT+'film');import phys
A=dict(a.split('=') for a in sys.argv[1:]);SH=A['shot'];SPP=int(A.get('spp',96));W=int(A.get('w',1920));TH=int(A.get('th',4));OUT=A.get('out',ROOT+'film/o/');K=W/1920
rad=math.radians;SPR=SH in('tubeobj','sprites','fspr')
S=start(W,W*9//16,SPP,TH,transparent=SPR,bounces=10 if SH=='tubes' else 4)
def verts(e):
    bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get();V=[]
    for c in e.children:
        m=c.evaluated_get(dg).to_mesh();v=np.zeros(len(m.vertices)*3,'f4');m.vertices.foreach_get('co',v);M=np.array(c.matrix_local);V.append(v.reshape(-1,3)@M[:3,:3].T+M[:3,3])
    return np.concatenate(V)
def low(o,v,rot): M=np.array(rot.to_matrix() if hasattr(rot,'to_matrix') else rot);return (v@M[2]).min()
def crop(P,m=.0):
    q=np.array([px(p)[:2] for p in P]);a=np.floor(q.min(0)-m*K);b=np.ceil(q.max(0)+m*K);return [int(max(0,a[0])),int(max(0,a[1])),int(min(W,b[0])),int(min(W*9//16,b[1]))]
def frames(fn):
    if 'frames' not in A: return False
    a,b=[int(x) for x in A['frames'].split(':')[:2]];st=int(A['frames'].split(':')[2]) if A['frames'].count(':')>1 else 1
    for i in range(a,b,st):
        p=OUT+f'{A["name"]}_{i:04d}'
        if os.path.exists(p+'.exr') or os.path.exists(p+'.json'): continue
        c=fn(i)
        if isinstance(c,list): multi(p,c)
        else: render(p+'.exr',c)
    return True
BR=mat('brass',(.80,.52,.20),.24,1);n=N(BR);n.l(n.ramp(n.noise(30,4,.6,n.pos()),(.3,(.18,)*3),(.8,(.38,)*3)),n.b.inputs['Roughness'])
# ------------------------------------------------------------ the room with the drop bar
def room():
    world((.45,.55,.75),.10);r=R(2)
    fl=[wood('fl%d'%i,tuple(np.array((.17,.085,.040))*r.uniform(.75,1.15)),tuple(np.array((.36,.20,.10))*r.uniform(.8,1.1)),1.,.36) for i in range(5)]
    for j in range(-14,9):
        x=-5.+r.uniform(-1.2,0)
        while x<5: L=r.uniform(1.2,2.4);o=box((x+L/2,j*.165,-.02+r.normal(0,.0004)),(L-.0025,.1625,.04),fl[r.integers(5)],.0018);x+=L
    pl=mat('pl',(.50,.44,.36),.92);n=N(pl);p=n.pos();a=n.noise(.9,8,.62,p);n.l(n.ramp(a,(.3,(.36,.31,.25)),(.7,(.52,.46,.38))),n.b.inputs['Base Color']);n.l(n.bump(n.noise(26,8,.6,p),.35,.006,n.bump(n.noise(3,3,.5,p),.3,.02)),n.b.inputs['Normal'])
    WY=1.35;box((0,WY+.1,2),(12,.2,5),pl);wd=wood('trim',(.10,.045,.02),(.22,.11,.05),1.,.38);box((0,WY-.02,.10),(12,.04,.20),wd,.008);box((0,WY-.03,.205),(12,.06,.02),wd,.006)
    # stand
    pv=wood('stand',(.12,.055,.025),(.26,.13,.06),1.,.34,2);ph=wood('stand2',(.12,.055,.025),(.26,.13,.06),1.,.34,0)
    for x in(-.80,.80):
        box((x,.0,.83),(.062,.062,1.66),pv,.007);box((x,0,.035),(.09,.52,.06),wood('ft%f'%x,(.12,.055,.025),(.26,.13,.06),1.,.34,1),.012);cyl((x,-.042,1.60),(x,-.030,1.60),.016,BR)
    box((0,0,1.65),(1.86,.072,.08),ph,.009)
    for x in(-.36,.34): cyl((x,-.0,1.615),(x,-.0,1.57),.017,BR,40);cyl((x,0,1.59),(x,0,CL[0 if x<0 else 1]),.0055,BR);cyl((x,0,CL[0 if x<0 else 1]+.018),(x,0,CL[0 if x<0 else 1]),.010,BR,24,.006)
    # window light
    s=sun((-.62,-.66,.60),7.,.012,(1,.80,.56));f=mat('fr',(.1,.1,.1));c=Vector((0,0,.95));L=Vector((-.62,-.66,.60)).normalized()*5.4;q=L.to_track_quat('Z','Y')
    def bar(u,v,a,b): o=box(c+L+q@Vector((u,v,0)),(a,b,.05),f);o.rotation_mode='QUATERNION';o.rotation_quaternion=q
    for u in(-.42,.42): bar(u,0,.055,3)
    for v in(-.5,.25): bar(0,v,3,.055)
    for sx in(-1,1): bar(sx*4.3,0,6.,12)
    for sy in(-1,1): bar(0,sy*4.05,12,5.6)
    area((-2.4,-3.5,2.6),(0,0,.8),2.4,2.0,(.80,.88,1),120);area((2.6,-3,1.6),(0,0,.8),2,2,(1,.86,.7),40)
H0=1.2
if SH in('room','paper'):
    CL=[H0+.39+.0,H0+.03]
    if SH=='paper': CL=[H0+.055,H0+.022]
    room()
if SH=='room':
    h=hammer();vh=verts(h);RH=(0,rad(-90),rad(14))
    h.rotation_euler=RH;lh=low(h,vh,Euler(RH));CLx=None
    f=feather();vf=verts(f);D=phys.plate(**phys.FE,h=H0,th0=.18);TH_=phys.drag_fall(**phys.HAM,h=H0)
    def frot(t,th): return (Matrix.Rotation(rad(24)+.55*np.sin(t*1.3)*min(1,t),3,'Z')@Matrix.Rotation(rad(6)+rad(9)*min(1,t*1.2)*np.sin(2.2*t+.4),3,'Y')@Matrix.Rotation(th+rad(24)*(1-min(1,t*2)),3,'X'))
    def at(t):
        y=np.interp(t,TH_[:,0],TH_[:,1]);s=max(0,t-TH_[-1,0]) # hammer tips over after landing
        k=min(1,(s/.33))**2.2;rt=(rad(82)*k*0,rad(-90)+rad(88)*k,rad(14));rt=Euler((rad(90)*k,rad(-90+89*k),rad(14)));b=.022*abs(math.sin(min(1,s/.12)*math.pi))*(s<.12);h.rotation_euler=rt;h.location=(-.36+.02*k,0,H0-y-low(h,vh,rt)+b)
        tt=min(t,D[-1,0]);z=np.interp(tt,D[:,0],D[:,2]);x=np.interp(tt,D[:,0],D[:,1]);th=np.interp(tt,D[:,0],D[:,3]);s2=max(0,t-D[-1,0]);th*=1-min(1,s2/.12);M=frot(tt,th)
        if s2>0: e=M.to_quaternion().slerp(Matrix.Rotation(rad(50),3,'Z').to_quaternion(),min(1,s2/.12));M=e.to_matrix()
        f.rotation_euler=M.to_euler();f.location=(.34+.05*math.sin(tt*2)*min(1,tt),x*2,H0-z-low(f,vf,M)+.0)
    cam((0,-3.75,1.42),(0,0,.76),42,5.6,(0,-.05,.8));at(0);SL=3.
    print('T hammer',TH_[-1,0],'feather',D[-1,0])
    def fn(i):
        t=i/24/SL;at(t);bpy.context.view_layer.update();PH=[h.matrix_world@Vector(v) for v in vh[::97]];PF=[f.matrix_world@Vector(v) for v in vf[::97]];HH_=W*9//16;return [boxpx(PH,20*K,W,HH_),boxpx(PF,20*K,W,HH_),boxpx(shadow(PH,(-.62,-.66,.60),1.32),16*K,W,HH_),boxpx(shadow(PF,(-.62,-.66,.60),1.32),16*K,W,HH_)]
    if not frames(fn):
        at(float(A.get('t',0)))
        if 't' not in A:
            for o in list(h.children)+list(f.children): o.hide_render=True
        render(OUT+'E_room.exr')
        'nodep' in A or depth(OUT+'E_room_z.exr')
if SH=='floor':
    CL=[1.9,1.9];room();h=hammer();vh=verts(h);rt=Euler((rad(90),rad(-1),rad(24)));h.rotation_euler=rt;h.location=(-.30,.02,-low(h,vh,rt));f=feather();vf=verts(f);M=Euler((rad(4),rad(3),rad(-160)));f.rotation_euler=M;f.location=(.14,-.20,-low(f,vf,M))
    cam((.16,-1.05,.40),(-.03,.02,.03),46,3.5,(.06,-.18,.01));render(OUT+'E_floor.exr');depth(OUT+'E_floor_z.exr')
# ------------------------------------------------------------ paper
NX,NY=150,212
def folds(Rk,seed=5,sheet=(.21,.297)):
    u,v=np.meshgrid(np.linspace(-.5,.5,NX)*sheet[0],np.linspace(-.5,.5,NY)*sheet[1]);P=np.stack([u,v,0*u],-1).reshape(-1,3);q=R(seed);P=P+np.stack([0*P[:,0],0*P[:,0],.004*np.sin(P[:,0]*22+1)*np.sin(P[:,1]*17)],1)
    if Rk>=.19: return P
    a=np.clip((.19-Rk)/.05,0,1);P[:,2]+=a*.012*fbm3(P*16,2,4)
    for k in range(70):
        n=q.normal(size=3);n/=np.linalg.norm(n);r_=Rk*q.uniform(.80,1.12)
        for sg in(1,-1): e=P@n*sg-r_;w=e>0;P[w]-=2*np.outer(np.minimum(e[w],2*e[w]),n*sg)
    return P
if SH=='paper':
    pm=mat('pap',(.80,.78,.73),.75);n=N(pm);n.l(n.bump(n.noise(500,3,.6,n.pos()),.10,.0004),n.b.inputs['Normal']);tr=n.n('ShaderNodeBsdfTranslucent');tr.inputs[0].default_value=(.8,.76,.68,1);mx=n.n('ShaderNodeMixShader');mx.inputs[0].default_value=.22;n.l(n.b.outputs[0],mx.inputs[1]);n.l(tr.outputs[0],mx.inputs[2]);n.l(mx.outputs[0],n.t.nodes['Material Output'].inputs[0])
    a_=mesh('A',folds(.2),grid(NX,NY),pm);b_=mesh('B',folds(.2),grid(NX,NY),pm);a_.data.materials
    best=None
    for th0 in np.arange(.02,.5,.02):
        d=phys.plate(**phys.PA,h=H0,th0=th0);ex=max(abs(d[:,1].min()),d[:,1].max())
        if d[-1,0]>2.2 and (best is None or ex<best[0]): best=(ex,th0,d)
    D=best[2];TB=phys.drag_fall(**phys.BALL,h=H0);print('paper',best[:2],D[-1],'ball',TB[-1]);np.save(ROOT+'film/cache/paper.npy',D[::100])
    TL=rad(17);sgn=-1 if D[np.argmax(abs(D[:,1])),1]<0 and 0 else 1
    def setm(o,P): o.data.vertices.foreach_set('co',P.astype('f4').ravel());o.data.update()
    RF=.036;st={'k':None}
    def at(cr,t): # cr 0..1 crumple, t fall time
        Rk=.19*(RF/.19)**(cr**.8) if cr>0 else .2
        if st['k']!=Rk: st['P']=folds(Rk);setm(a_,st['P']);st['k']=Rk
        P=st['P'];y=np.interp(t,TB[:,0],TB[:,1]);s=max(0,t-TB[-1,0]);b=.10*4*(s/.28)*(1-s/.28) if s<.28 else .025*4*((s-.28)/.14)*(1-(s-.28)/.14) if s<.42 else 0
        e=Matrix.Rotation(TL*(1-cr)+s*0,3,'X')@Matrix.Rotation(-.5*min(s,.55)*6,3,'Y');a_.rotation_euler=e.to_euler();a_.location=(-.36+.14*min(s,.6),0,H0-y+b-(P@np.array(e)[2]).min()*(1 if cr>.99 else 1))
        tt=min(t,D[-1,0]);z=np.interp(tt,D[:,0],D[:,2]);x=np.interp(tt,D[:,0],D[:,1]);th=np.interp(tt,D[:,0],D[:,3]);om=(np.interp(tt+.01,D[:,0],D[:,3])-np.interp(tt-.01,D[:,0],D[:,3]))/.02;s2=max(0,t-D[-1,0]);k=1-min(1,s2/.15);k=k*k
        Q=folds(.2).copy();bend=(.05+.10*min(1,tt*3)*np.cos(tt*9))*k;Q[:,2]+=bend*(-1.2*Q[:,0]**2+.6*Q[:,1]**2)*9*.5+.0
        M=Matrix.Rotation(TL*k,3,'X')@Matrix.Rotation(-th*k-(0),3,'Y');setm(b_,Q);b_.rotation_euler=M.to_euler();lo=(Q@np.array(M)[2]).min();b_.location=(.34+x*.7,0,max(H0-z,0)-lo+.001)
    cam((0,-3.75,1.42),(0,0,.76),42,5.6,(0,-.05,.8));SL=3.;NC=34
    def fn(i): # 0..NC crumple, then fall
        cr=min(1,i/NC);t=max(0,i-NC)/24/SL;at(cr,t);bpy.context.view_layer.update();obs=[a_,b_]
        HH_=W*9//16;Q=[[o.matrix_world@v.co for v in list(o.data.vertices)[::211]] for o in obs];return [boxpx(q,18*K,W,HH_) for q in Q]+[boxpx(shadow(q,(-.62,-.66,.60),1.32),14*K,W,HH_) for q in Q]
    if not frames(fn): i=int(A.get('i',0));fn(i);a_.hide_render=b_.hide_render='name' not in A;render(OUT+A.get('name','E_paper')+'.exr');'nodep' in A or depth(OUT+'E_paper_z.exr')
# ------------------------------------------------------------ carved marble
if SH=='slab':
    world((.5,.6,.8),.12);m=mat('mar',(.72,.68,.60),.55);n=N(m);p=n.pos();w=n.noise(1.1,9,.62,p,1.6);g=n.noise(60,6,.7,p);n.l(n.ramp(w,(.35,(.42,.36,.28)),(.50,(.70,.65,.56)),(.62,(.60,.55,.47)),(.8,(.76,.72,.64))),n.b.inputs['Base Color']);n.l(n.bump(g,.45,.004,n.bump(n.noise(7,7,.6,p),.35,.012)),n.b.inputs['Normal'])
    from PIL import Image,ImageDraw,ImageFont
    from scipy.ndimage import distance_transform_edt as edt,gaussian_filter as gf
    ppm=760;XW,ZH_=3.5,2.05;q_=2;iw,ih=int(XW*ppm)*q_,int(ZH_*ppm)*q_;im=Image.new('L',(iw,ih));dr=ImageDraw.Draw(im)
    for tx,z,sz in [('HEAVY THINGS',.34,.345),('FALL FASTER',-.06,.345)]+([('IN AIR',-.53,.30)] if A.get('air')=='1' else []):
        ft=ImageFont.truetype(ROOT+'film/fonts/cormorant-garamond-latin-600-normal.ttf',int(sz*ppm*q_));tr=.075*sz*ppm*q_;w=sum(ft.getlength(c)+tr for c in tx)-tr;x=iw/2-w/2
        for c in tx: dr.text((x,ih/2-z*ppm*q_),c,font=ft,fill=255,anchor='lm');x+=ft.getlength(c)+tr
    M_=np.array(im)>127;d_=edt(M_)/(ppm*q_);h_=-np.minimum(d_*1.25,.020)[::q_,::q_];h_=gf(h_,.7);ny_,nx_=h_.shape;X_,Z_=np.meshgrid(np.linspace(-XW/2,XW/2,nx_),np.linspace(ZH_/2,-ZH_/2,ny_))
    s=mesh('slab',np.stack([X_,-h_,Z_],-1).reshape(-1,3),grid(nx_,ny_)[:,::-1],m)
    sun((-.72,-.42,.62),6.5,.01,(1,.84,.62));lf=mat('leaf',(.05,.1,.03));q=R(3)
    for i in range(150): # leaf shadows from upper right
        c=Vector((-.72,-.42,.62)).normalized()*3.2;e=mesh('lf',[(0,0,0),(.05,.02,.0),(.13,0,.0),(.05,-.02,.0)],[(0,1,2,3)],lf);a=q.normal(size=2)*[.62,.30];e.location=c+Vector((1.75+a[0],0,.95+a[1]));e.rotation_euler=q.uniform(0,6,3);e.visible_camera=False
    cam((.25,-3.6,-.12),(.0,0,.0),42,8,(0,0,0));render(OUT+f'E_slab{A.get("air","0")}.exr');A.get('air')=='1' or depth(OUT+'E_slab_z.exr')
# ------------------------------------------------------------ Galileo's table
if SH=='desk':
    world((.30,.34,.55),.10);tb=wood('tb',(.11,.050,.022),(.25,.12,.055),1.3,.36)
    for j in range(5): box((0,-.32+j*.19,-.03),(2.6,.1875,.06),tb,.004)
    a=rock(.135,stone_mat(),3);a.location=(-.27,.10,0);bpy.context.view_layer.update();a.location.z=-min((a.matrix_world@v.co).z for v in a.data.vertices)-.014;b=rock(.060,stone_mat(sc=14.),11,5);b.location=(.10,-.02,0);bpy.context.view_layer.update();b.location.z=-min((b.matrix_world@v.co).z for v in b.data.vertices)-.006
    tw=mat('tw',(.42,.29,.15),.9);n=N(tw);n.l(n.bump(n.noise(300,3,.6,n.pos()),.8,.002),n.b.inputs['Normal']);t=np.linspace(0,1,500);q=t*2*np.pi*6.4;rr=.050+.010*np.sin(q*1.31)+.004*t;tube(np.stack([.36+rr*np.cos(q),.07+rr*np.sin(q)*.9,.005+.018*t+.004*np.sin(q*2.3)],1),.0032,tw,8);tube(np.stack([.30-.30*t**.8,.02-.14*np.sin(t*2.6),.0035+0*t],1),.0032,tw,8)
    wx=mat('wax',(.85,.76,.58),.4,Subsurface_Weight=.0,Emission_Color=(1,.5,.2,1),Emission_Strength=.10);lathe([(0,.0),(.021,0),(.021,.150),(.0185,.157),(.008,.153),(0,.152)],wx,40).location=(.56,.30,.03);lathe([(0,0),(.075,0),(.08,.012),(.030,.020),(.028,.034),(0,.034)],BR,64).location=(.56,.30,.0);cyl((.56,.30,.18),(.561,.30,.196),.0014,mat('wick',(.02,.02,.02)),8)
    fm=bpy.data.materials.new('fl');fm.use_nodes=True;nt=fm.node_tree;nt.nodes.clear();e=nt.nodes.new('ShaderNodeEmission');e.inputs[0].default_value=(1,.50,.14,1);e.inputs[1].default_value=26;o=nt.nodes.new('ShaderNodeOutputMaterial');nt.links.new(e.outputs[0],o.inputs[0]);z=np.linspace(0,1,24);l=lathe(np.stack([.0082*np.sin(np.pi*z**.62)**.9*(1-.35*z)+1e-5,z*.044],1),fm,24);l.location=(.561,.30,.192)
    pl=bpy.data.lights.new('c','POINT');pl.energy=5.5;pl.color=(1,.58,.24);pl.shadow_soft_size=.012;po=link(bpy.data.objects.new('c',pl));po.location=(.561,.285,.25)
    pg=mat('pg',(.72,.62,.45),.85);n=N(pg);n.l(n.ramp(n.noise(5,6,.6,n.pos()),(.3,(.52,.42,.28)),(.7,(.74,.64,.47))),n.b.inputs['Base Color']);ink=mat('ink',(.03,.02,.015),.8)
    for sd in(-1,1): # open book behind the stones
        u=np.linspace(0,1,30);X,Y=np.meshgrid(u,[-.16,.16]);zz=.030*np.sin(np.clip(X*1.15,0,1)*np.pi)**.5*(1-.4*X)+.012;bk=mesh('bk',np.stack([sd*X*.22,Y,zz],-1).reshape(-1,3),grid(30,2),pg);e=empty([bk]);e.location=(.02,.40,.0);e.rotation_euler=(0,0,rad(-7))
        for k in range(14):
            y=.13-k*.020;v=[];q=R(k+40*(sd+1));x=.03
            while x<.185:
                w=q.uniform(.008,.022);xs=np.array([x,min(x+w,.19)]);zs=.030*np.sin(np.clip(xs/.22*1.15,0,1)*np.pi)**.5*(1-.4*xs/.22)+.0128;m_=mesh('i',[(sd*xs[0],y,zs[0]),(sd*xs[1],y,zs[1]),(sd*xs[1],y+.0045,zs[1]),(sd*xs[0],y+.0045,zs[0])],[(0,1,2,3)],ink);m_.parent=e;x+=w+.006
    wl=mat('wl',(.30,.24,.17),.95);n=N(wl);n.l(n.bump(n.noise(9,8,.65,n.pos()),.7,.02),n.b.inputs['Normal'])
    WY=1.5;box((-2.35,WY,.8),(2.9,.35,4),wl);box((2.1,WY,.8),(2.4,.35,4),wl);box((0,WY,2.2),(6,.35,1.2),wl);box((0,WY,-.9),(1.81,.36,1.9),wl);fw=wood('fw',(.07,.032,.015),(.16,.08,.035),1.,.5,2);box((-.02,WY-.02,.8),(.035,.05,1.8),fw,.004);box((-.0,WY-.02,.92),(2,.05,.035),fw,.004)
    sk=bpy.data.materials.new('sk');sk.use_nodes=True;nt=sk.node_tree;nt.nodes.clear();tc=nt.nodes.new('ShaderNodeTexCoord');sx=nt.nodes.new('ShaderNodeSeparateXYZ');cr=nt.nodes.new('ShaderNodeValToRGB');em=nt.nodes.new('ShaderNodeEmission');o=nt.nodes.new('ShaderNodeOutputMaterial');nt.links.new(tc.outputs['Generated'],sx.inputs[0]);nt.links.new(sx.outputs[2],cr.inputs[0]);nt.links.new(cr.outputs[0],em.inputs[0]);nt.links.new(em.outputs[0],o.inputs[0])
    el=cr.color_ramp.elements;el[0].position=.30;el[0].color=(1.0,.42,.14,1);el[1].position=.62;el[1].color=(.10,.16,.38,1);x=el.new(.42);x.color=(.80,.38,.26,1);em.inputs[1].default_value=.85;box((0,700,60),(1800,.1,300),sk)
    tm=mat('tw2',(.55,.46,.40),.8,Emission_Color=(.35,.22,.22,1),Emission_Strength=.35);parts=[];hh=0
    def ringc(r0,z0,hgt,nn):
        parts.append(lathe([(r0*.80,z0),(r0*.80,z0+hgt)],tm,40));parts.append(lathe([(r0*.8,z0+hgt-.5),(r0*1.02,z0+hgt-.5),(r0*1.04,z0+hgt),(r0*.8,z0+hgt)],tm,48))
        for k in range(nn): a=2*np.pi*k/nn;parts.append(cyl((r0*.95*np.cos(a),r0*.95*np.sin(a),z0),(r0*.95*np.cos(a),r0*.95*np.sin(a),z0+hgt-.5),.28,tm,8))
    ringc(7.7,0,11,15)
    for k in range(6): ringc(7.6,11+k*6.1,6.1,30)
    ringc(5.8,47.6,7.5,12);T=empty(parts,'pisa');T.location=(-70,430,-31);T.rotation_euler=(0,rad(3.6),0);box((0,260,-23),(700,120,12),mat('gr',(.03,.03,.03),1.));q=R(3)
    for k in range(26): box((q.uniform(-110,110),q.uniform(200,225),-15),(q.uniform(9,24),6,q.uniform(5,17)),mat('hs%d'%k,(.10,.07,.06),1.))
    area((-2.2,-1.2,1.7),(-.1,.1,0),1.4,1.4,(.55,.66,1),14);area((.0,1.2,1.5),(-.1,.1,.1),1.6,.8,(1,.55,.30),12)
    cam((.10,-1.28,.40),(.03,.10,.150),36,5.,(-.1,.0,.08));render(OUT+'E_desk.exr');depth(OUT+'E_desk_z.exr')
# ------------------------------------------------------------ four glass tubes
TX=[-1.02,-.34,.34,1.02];HT=1.15;AIR=[1,.1,.01,0]
def tcam(): cam((0,-6.6,.80),(0,0,.70),64)
def tlight():
    area((-3.2,-3.,2.6),(0,0,.7),1.2,2.6,(1,.86,.66),130);area((3.4,-1.8,2.),(0,0,.7),.8,2.6,(.62,.78,1),110);area((0,2.4,2.8),(0,0,.6),4.,.6,(.75,.86,1),70)
if SH=='tubes':
    world((.02,.026,.04),1.);tcam();tlight();gl=bpy.data.materials.new('gls');gl.use_nodes=True;nt=gl.node_tree;nt.nodes.clear();lw=nt.nodes.new('ShaderNodeLayerWeight');lw.inputs[0].default_value=.22;tp=nt.nodes.new('ShaderNodeBsdfTransparent');tp.inputs[0].default_value=(.965,.985,.98,1);gs=nt.nodes.new('ShaderNodeBsdfGlossy');gs.inputs['Roughness'].default_value=.02;mx=nt.nodes.new('ShaderNodeMixShader');oo=nt.nodes.new('ShaderNodeOutputMaterial');nt.links.new(lw.outputs[0],mx.inputs[0]);nt.links.new(tp.outputs[0],mx.inputs[1]);nt.links.new(gs.outputs[0],mx.inputs[2]);nt.links.new(mx.outputs[0],oo.inputs[0]);fb=wood('tb',(.075,.034,.016),(.17,.085,.04),1.,.28)
    box((0,0,-.13),(3.6,1.1,.10),fb,.012);bg=mat('bg',(.030,.038,.055),.9);box((0,3.2,1),(14,.1,8),bg);area((0,2.6,-.4),(0,3.3,1.3),3.,.3,(.35,.5,.85),26)
    rt=.29;hg=1.52
    for i,x in enumerate(TX):
        if A.get('glass','1')=='1': g=lathe([(rt,-.045),(rt-.007,-.045),(rt-.007,hg),(rt,hg),(rt,-.045)],gl,160);g.location.x=x;g.visible_shadow=False
        lathe([(0,-.08),(rt+.030,-.08),(rt+.034,-.07),(rt+.034,-.045),(rt+.022,-.036),(rt+.012,-.034),(rt+.012,-.012),(rt+.004,-.012),(rt-.012,-.012),(rt-.02,.0),(0,.0)],BR,160).location.x=x
        lathe([(0,hg+.045),(.05,hg+.045),(.055,hg+.028),(rt-.02,hg+.022),(rt+.022,hg+.012),(rt+.024,hg-.012),(rt+.006,hg-.018),(rt-.012,hg-.018),(0,hg-.010)],BR,160).location.x=x
        cyl((x,0,hg+.04),(x,0,hg+.10),.013,BR);cyl((x-.05,0,hg+.10),(x+.05,0,hg+.10),.009,BR)
        for dx,zt in((-.135,HT+.375),(.085,HT+.04)): cyl((x+dx,0,hg),(x+dx,0,zt),.004,BR,16);cyl((x+dx,0,zt+.012),(x+dx,0,zt),.009,BR,20,.005)
    o=OUT+('T_glass' if A.get('glass','1')=='1' else 'T_bare');render(o+'.exr')
if SH=='tubeobj':
    world((.05,.06,.08),1.);tcam();tlight();SL=4.;X=[]
    for i,x in enumerate(TX):
        h=hammer();vh=verts(h);f=feather();vf=verts(f);rho=max(phys.RHO*AIR[i],1e-9);D=phys.plate(**phys.FE,h=HT,th0=.22,rho=rho);HH=phys.drag_fall(**phys.HAM,h=HT,rho=rho);X.append((x,h,vh,f,vf,D,HH));print('tube',AIR[i],'feather',D[-1,0],'hammer',HH[-1,0])
    def fn(i):
        t=i/24/SL;P=[]
        for j,(x,h,vh,f,vf,D,HH) in enumerate(X):
            y=np.interp(t,HH[:,0],HH[:,1]);s=max(0,t-HH[-1,0]);rt=Euler((0,rad(-90),rad(12)));h.rotation_euler=rt;b=.012*abs(math.sin(min(1,s/.10)*math.pi))*(s<.10);h.location=(x-.135,.0,HT-y-low(h,vh,rt)+b)
            tt=min(t,D[-1,0]);z=np.interp(tt,D[:,0],D[:,2]);xx=np.interp(tt,D[:,0],D[:,1]);th=np.interp(tt,D[:,0],D[:,3]);s2=max(0,t-D[-1,0]);wob=min(1,tt*1.2)*(AIR[j]**.5)
            M=Matrix.Rotation(rad(52)+.35*wob*np.sin(tt*1.7),3,'Z')@Matrix.Rotation(rad(5)+rad(8)*wob*np.sin(2.4*tt),3,'Y')@Matrix.Rotation(th+rad(20),3,'X')
            if s2>0: M=M.to_quaternion().slerp(Matrix.Rotation(rad(52),3,'Z').to_quaternion(),min(1,s2/.10)).to_matrix()
            f.rotation_euler=M.to_euler();f.location=(x+.085,xx*2,HT-z-low(f,vf,M))
        bpy.context.view_layer.update();HH_=W*9//16
        return [boxpx([h.matrix_world@Vector(v) for v in vh[::41]]+[f.matrix_world@Vector(v) for v in vf[::41]],12*K,W,HH_) for (x,h,vh,f,vf,D,HH) in X]
    frames(fn)
# ------------------------------------------------------------ alpha sprites for the falling view
def slight():
    world((.10,.12,.16),1.);area((-3,-3,3.2),(0,0,0),2.2,2.2,(1,.88,.70),260);area((3.2,-1.5,.6),(0,0,0),1,3,(.55,.72,1),150);area((0,2.5,2.),(0,0,0),3,1,(.8,.88,1),120)
def ocam(w): c=cam((0,-8,.0),(0,0,0),50);c.data.type='ORTHO';c.data.ortho_scale=w
def rope(P,r,name='rp'):
    P=np.asarray(P,float);d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];s=np.linspace(0,d[-1],int(d[-1]/.0035));Q=np.stack([np.interp(s,d,P[:,k]) for k in range(3)],1);m=mat('rope',(.50,.36,.20),.9);T=np.gradient(Q,axis=0);T/=np.linalg.norm(T,axis=1)[:,None];u=np.cross(T,[.1,.95,.2]);u/=np.linalg.norm(u,axis=1)[:,None];w=np.cross(T,u)
    for k in range(3): a=s/r*1.1+k*2.094;tube(Q+.52*r*(np.cos(a)[:,None]*u+np.sin(a)[:,None]*w),.60*r,m,7)
def wrap(o,r,c,tilt,rr):
    v=np.array([o.matrix_world@x.co for x in o.data.vertices])-c;a=np.linspace(0,2*np.pi,140);q=Euler(tilt).to_matrix();D=np.array([q@Vector((np.cos(t),np.sin(t),0)) for t in a]);vn_=v/np.linalg.norm(v,axis=1)[:,None];L=np.linalg.norm(v,axis=1);out=[L[np.argsort(-(vn_@d))[:6]].mean() for d in D];out=np.convolve(np.r_[out[-6:-1],out,out[1:6]],np.ones(9)/9,'same')[5:-5];rope(D*(out[:,None]+rr*.6)+c,rr)
if SH=='sprites':
    slight();want=A['which']
    def big(p): o=rock(.30,stone_mat(sc=5.),3);o.location=p;bpy.context.view_layer.update();return o
    def small(p): o=rock(.15,stone_mat(sc=9.),11);o.location=p;bpy.context.view_layer.update();return o
    ocam(3.2)
    if want=='big': big((0,0,0))
    if want=='small': small((0,0,0))
    if want=='tied': # small above, taut rope
        a=big((0,0,-.42));b=small((.03,0,.50));
        for t in((rad(90),0,rad(20)),(rad(90),0,rad(-65))): wrap(a,0,np.array([0,0,-.42]),t,.012)
        for t in((rad(90),0,rad(30)),(rad(90),0,rad(-55))): wrap(b,0,np.array([.03,0,.50]),t,.009)
        rope([(0,0,-.17),(.015,0,.1),(.03,0,.39)],.011)
    if want=='slack': # side by side, loose rope
        a=big((-.42,0,-.0));b=small((.52,0,.0))
        for t in((rad(90),0,rad(20)),(rad(90),0,rad(-65))): wrap(a,0,np.array([-.42,0,0]),t,.012)
        for t in((rad(90),0,rad(30)),(rad(90),0,rad(-55))): wrap(b,0,np.array([.52,0,.0]),t,.009)
        u=np.linspace(0,1,60);rope(np.stack([-.40+.90*u,0*u-.02,.25-.11*u+.34*np.sin(np.pi*u)*(1+.3*np.sin(u*9))],1),.011)
    if want.startswith('brick'):
        def bm(k): q=R(k).uniform(.8,1.12);m=mat('bk%d'%k,(.4,.13,.07),.88);n=N(m);p=n.n('ShaderNodeTexCoord').outputs['Object'];n.l(n.ramp(n.noise(9,8,.7,p),(.3,(.24*q,.070*q,.036*q)),(.55,(.42*q,.135*q,.070*q)),(.8,(.52*q,.21*q,.12*q))),n.b.inputs['Base Color']);n.l(n.bump(n.noise(60,7,.7,p),.6,.006,n.bump(n.noise(8,5,.6,p),.4,.012)),n.b.inputs['Normal']);return m
        bw,bh,bd=.43,.13,.205
        if want=='brick1': box((0,0,0),(bw,bd,bh),bm(0),.007,(rad(7),0,rad(16)))
        else:
            gx,gz=(.030,.030) if want=='brickG' else (.17,.17);E=[]
            for r_ in range(5):
                for c in range(2): k=r_*2+c;o=box(((c-.5)*(bw+gx),0,(r_-2)*(bh+gz)),(bw,bd,bh),bm(k),.007);E.append(o)
            if want=='brickG':
                mm=mat('mor',(.55,.52,.46),.95);n=N(mm);n.l(n.bump(n.noise(80,6,.7,n.pos()),.8,.005),n.b.inputs['Normal']);E.append(box((0,0,0),(2*bw+gx-.012,bd-.016,5*bh+4*gz-.012),mm,.004))
            e=empty(E);e.rotation_euler=(rad(7),0,rad(16))
    if want=='hammer': h=hammer();h.scale=(3.2,)*3;h.rotation_euler=(rad(8),rad(-78),rad(15));h.location=(.0,0,-.35)
    if want=='astro':
        s=suit(12.);S.camera.data.ortho_scale=4.2;s.rotation_mode='XYZ';s.rotation_euler=(rad(-12),rad(10),rad(26));s.location=(-.17,0,-.96)
    if want=='feather': f=feather();f.scale=(3.2,)*3;f.rotation_euler=(rad(60),rad(24),rad(-10))
    render(OUT+f'S_{want}.exr')
if SH=='fspr': # feather reaching a steady fall, drawn from the simulation
    slight();ocam(1.2);f=feather();vf=verts(f);D=phys.plate(**phys.FE,h=9.,th0=.25);np.save(ROOT+'film/cache/fsteady.npy',D[::50])
    def fn(i):
        t=i/12/14.;th=np.interp(t,D[:,0],D[:,3]);f.rotation_euler=(Matrix.Rotation(rad(20)+.3*np.sin(t*1.4),3,'Z')@Matrix.Rotation(rad(6)+rad(7)*np.sin(2.1*t),3,'Y')@Matrix.Rotation(th+rad(22),3,'X')).to_euler();bpy.context.view_layer.update();return [boxpx([f.matrix_world@Vector(v) for v in vf[::23]],24*K,W,W*9//16)]
    frames(fn)
if SH=='wall': # tower wall, repeats vertically
    r=R(4);PH=2.4;NR=12;c=cam((0,-6,0),(0,0,0),50);c.data.type='ORTHO';S.render.resolution_x=W;S.render.resolution_y=int(W*PH/3.2);c.data.ortho_scale=3.2;world((.3,.36,.5),.35);sun((-.75,-.42,.30),4.2,.03,(1,.80,.58));rows=[]
    ms=[]
    for k in range(7):
        q=r.uniform(.72,1.15);m=mat('w%d'%k,(.3,.25,.2),.95);n=N(m);p=n.n('ShaderNodeTexCoord').outputs['Object'];n.l(n.ramp(n.noise(4,9,.68,p),(.3,(.17*q,.135*q,.10*q)),(.7,(.36*q,.30*q,.225*q))),n.b.inputs['Base Color']);n.l(n.bump(n.noise(40,8,.72,p),.7,.008,n.bump(n.noise(6,6,.6,p),.7,.03)),n.b.inputs['Normal']);ms.append(m)
    z=0;hs=r.dirichlet(np.ones(NR)*30)*PH
    for h_ in hs:
        x=-2.2+r.uniform(-.3,0)
        while x<2.2: L=r.uniform(.30,.62);rows.append((x+L/2,z+h_/2,L,h_,r.integers(7),r.uniform(-.018,.018)));x+=L
        z+=h_
    for rep in(-2,-1,0,1):
        for (x,zc,L,h_,k,dy) in rows: box((x,dy,zc+rep*PH),(L-.014,.2,h_-.014),ms[k],.012)
    box((0,.13,0),(8,.1,12),mat('mo',(.10,.085,.07),1.));render(OUT+'W_wall.exr')
if SH=='globe':
    world((0,0,0));m=mat('mo',(.2,.2,.2),1.,Specular_IOR_Level=.05);n=N(m);im=n.n('ShaderNodeTexImage');im.image=bpy.data.images.load(ROOT+'bl/moon.jpg');n.l(im.outputs[0],n.b.inputs['Base Color']);n.l(n.bump(im.outputs[0],.22,.02),n.b.inputs['Normal']);bpy.ops.mesh.primitive_uv_sphere_add(segments=256,ring_count=128,radius=1);o=bpy.context.object;o.data.materials.append(m);o.rotation_euler=(rad(-6),0,rad(-90-8))
    for f in o.data.polygons:f.use_smooth=True
    sun((-.75,-.55,.35),7.);cam((0,-6.4,.0),(0,0,.0),62);render(OUT+'M_globe.exr')
