from lib import *
import lib
from scipy.spatial import cKDTree
from scipy.ndimage import gaussian_filter,map_coordinates
A=dict(a.split('=') for a in sys.argv[1:]);SH=A['shot'];SPP=int(A.get('spp',96));W=int(A.get('w',1920));TH=int(A.get('th',4))
S=start(W,W*9//16,SPP,TH,bounces=4);world((.0,)*3)
r=R(5);gM=1.625
def craters(n,rmin,rmax,box,seed,avoid=None):
    q=R(seed);rad=rmin*(1-q.random(n)*(1-(rmin/rmax)**2))**-.5;xy=np.stack([q.uniform(box[0],box[1],n),q.uniform(box[2],box[3],n)],1);dep=q.uniform(.45,1.,n)*q.choice([1,.5,.3],n);return xy,rad,dep
CR=[craters(900,.035,.55,(-9,9,-6,12),1),craters(700,.5,9,(-60,70,-6,150),2),craters(900,6,120,(-1500,1800,30,4000),3)]
FP=[]
def H(x,y,fine=True):
    P=np.stack([x,y],1);z=np.zeros(len(x));d0=np.hypot(x,y)
    z+=.05*fbm3(np.stack([x*.22,y*.22,0*x],1),3,1)*np.clip(d0/3,.25,1)+.5*fbm3(np.stack([x*.02,y*.02,0*x+3],1),3,2)*np.clip((d0-8)/40,0,1)
    if fine: z+=.006*fbm3(np.stack([x*3,y*3,0*x+7],1),5,3)+.0028*np.abs(fbm3(np.stack([x*22,y*22,0*x],1),3,4))
    T=cKDTree(P)
    for (xy,rad,dep) in CR:
        for c,a,d in zip(xy,rad,dep):
            if a>.12 and np.hypot(c[0],c[1]+.5)<a*1.6+.55: continue
            i=T.query_ball_point(c,a*2.4)
            if not i: continue
            u=np.hypot(*(P[i]-c).T)/a;z[i]+=a*d*np.where(u<1,(u*u-1)*.36+.075,.075*np.exp(-(u-1)*3.2))*np.clip((2.4-u)/.5,0,1)
    for (fx,fy,an,dp) in FP:
        c,s=math.cos(an),math.sin(an);i=T.query_ball_point((fx,fy),.26)
        if not i: continue
        q=P[i]-[fx,fy];l=q[:,0]*c+q[:,1]*s;w=-q[:,0]*s+q[:,1]*c;hw=.062+.010*np.cos((l-.05)*14)-.012*np.clip(-l/.16,0,1);e=np.maximum(np.abs(w)/hw,np.abs(l)/.165);e=(np.abs(w/hw)**3+np.abs(l/.165)**6)**(1/4.)
        ins=1/(1+np.exp((e-1)*28));rib=.0045*np.tanh(3*np.sin(2*np.pi*l/.0285));z[i]=z[i]*(1-ins)+ins*(z[i].mean()-dp+rib)+.010*np.exp(-((e-1.13)/.12)**2)
    return z
def regolith(sc=1.):
    m=mat('reg',(.12,.115,.107),1.,Diffuse_Roughness=1.,Specular_IOR_Level=.12);n=N(m);p=n.pos();a=n.noise(1.3*sc,8,.6,p);b=n.noise(230*sc,6,.72,p);c=n.noise(45*sc,6,.7,p)
    n.l(n.ramp(a,(.3,(.098,.094,.088)),(.7,(.148,.142,.132))),n.b.inputs['Base Color']);n.l(n.bump(b,.55,.0035,n.bump(c,.5,.010)),n.b.inputs['Normal']);return m
RG=regolith()
def ground(x0,x1,y0,y1,st):
    nx,ny=int((x1-x0)/st)+1,int((y1-y0)/st)+1;X,Y=np.meshgrid(np.linspace(x0,x1,nx),np.linspace(y0,y1,ny));z=H(X.ravel(),Y.ravel());return mesh('near',np.stack([X.ravel(),Y.ravel(),z],1),grid(nx,ny),RG)
def far(r0,yaw=0,half=1.0,cx=0,cy=0):
    h=np.load(ROOT+'nasa/Apollo_15_-_Landing_Site.npy');h=gaussian_filter(h,2.6)*223.;px_=57.
    na,nr=1000,620;an=np.linspace(-half,half,na)+yaw;rr=r0*(38000/r0)**(np.linspace(0,1,nr));A_,R_=np.meshgrid(an,rr);X=np.sin(A_)*R_;Y=np.cos(A_)*R_
    # scene +y = roughly south-east at the landing site
    hd=math.radians(152);ux=np.array([math.cos(math.radians(90)-hd),math.sin(math.radians(90)-hd)]) # forward (east,north)
    E=X*(-ux[1]*-1)+Y*ux[0];No=X*(-ux[0])+Y*ux[1];sx,sy=332+E/px_,(1000-622)+No/px_
    zz=map_coordinates(h,[sy,sx],order=3,mode='nearest')-map_coordinates(h,[[378.],[332.]],order=1)[0]
    g=np.clip((R_-900)/2500,0,1);q=np.stack([X/900,Y/900,zz/900],-1);zz=zz*g+g*np.clip(zz/800,0,1)*(150*fbm3(q,6,9))
    z=H(X.ravel(),Y.ravel(),False).reshape(X.shape)*np.clip(1.5-R_/6000,0,1)+zz-.012-R_**2/(2*1.737e6);return mesh('far',np.stack([X+cx,Y+cy,z],-1).reshape(-1,3),grid(na,nr),RG)
def pebbles(n,box,smin,smax,seed,hz):
    q=R(seed);V,F=ico(2);vs=[];fs=[];rad=smin*(1-q.random(n)*(1-(smin/smax)**1.9))**(-1/1.9);x=q.uniform(box[0],box[1],n);y=q.uniform(box[2],box[3],n);z=hz(x,y)
    for i in range(n):
        d=1+.35*fbm3(V+i*3.1,2,seed,1.4);v=V*d[:,None]*q.uniform(.6,1.1,3)*rad[i];vs.append(v+[x[i],y[i],z[i]+rad[i]*.15]);fs.append(F+i*len(V))
    m=mat('peb',(.17,.162,.15),1.,Diffuse_Roughness=1.);n_=N(m);n_.l(n_.bump(n_.noise(120,5,.7,n_.pos()),.6,.003),n_.b.inputs['Normal']);return mesh('peb',np.concatenate(vs),np.concatenate(fs),m,smooth=False)
def lm(x,y,rot):
    a=set(bpy.data.objects);bpy.ops.import_scene.gltf(filepath=ROOT+'glb/Apollo_Lunar_Module.glb');o=[k for k in bpy.data.objects if k not in a];top=[k for k in o if k.parent is None][0];bpy.context.view_layer.update()
    B=np.array([k.matrix_world@Vector(c) for k in o if k.type=='MESH' for c in k.bound_box]);lo,hi=B.min(0),B.max(0);k=9.4/(hi-lo)[:2].max()
    e=link(bpy.data.objects.new('LM',None));top.parent=e;e.scale=(k,)*3;c=(lo+hi)/2;e.rotation_euler=(0,0,rot);cr=Matrix.Rotation(rot,3,'Z')@Vector((c[0]*k,c[1]*k,0));z=H(np.array([x+0.]),np.array([y+0.]))[0];e.location=(x-cr.x,y-cr.y,z-lo[2]*k-.08)
    for m in {s.material for q in o if q.type=='MESH' for s in q.material_slots if s.material}:
        n=N(m) if 'Principled BSDF' in m.node_tree.nodes else None
        if not n: continue
        c=n.b.inputs['Base Color'].default_value
        if c[0]>.35 and c[2]<c[0]*.55:
            n.b.inputs['Base Color'].default_value=(.85,.50,.16,1);n.b.inputs['Metallic'].default_value=1;n.b.inputs['Roughness'].default_value=.34;n.l(n.bump(n.noise(3.2/k*k,5,.75,n.pos(sc=(k*2.2,)*3)),1.,.10/k),n.b.inputs['Normal'])
        else: n.l(n.bump(n.noise(2.,3,.6,n.pos(sc=(k*2,)*3)),.5,.03/k),n.b.inputs['Normal'])
    return e
hz1=lambda x,y:H(np.atleast_1d(np.asarray(x,float)),np.atleast_1d(np.asarray(y,float)))
SUN=(-.80,-.62,.72);sun(SUN,6.4)
# ------------------------------------------------- objects and their fall
HX,HY,FX,FY=-.335,-.715,.335,-.725;ZB=1.175
def verts(e):
    bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get();V=[]
    for c in e.children:
        m=c.evaluated_get(dg).to_mesh();v=np.zeros(len(m.vertices)*3,'f4');m.vertices.foreach_get('co',v);M=np.array(c.matrix_local);V.append(v.reshape(-1,3)@M[:3,:3].T+M[:3,3])
    return np.concatenate(V)
_V={}
def pose(o,xy,rot,zb):
    if o.name not in _V: o.location=(0,0,0);o.rotation_euler=(0,0,0);_V[o.name]=verts(o)
    M=np.array(Euler(rot).to_matrix());o.rotation_euler=rot;o.location=(*xy,zb-(_V[o.name]@M[2]).min())
rad=math.radians
HA,HB=(rad(4),rad(-4),rad(192)),(rad(88),rad(-1.5),rad(199));FA,FB=(rad(62),rad(29),rad(-14)),(rad(18),rad(-2),rad(-20))
def place(h,f,t,zg):
    """t: seconds after release (true lunar time). Lowest points of both start level at ZB. returns contact time"""
    D=ZB-zg;T=math.sqrt(2*D/gM);d=.5*gM*max(0,min(t,T))**2;s=max(0,t-T)
    k=min(1,s/.42)**2;q=min(1,s/.34)**2;mix=lambda a,b,k:tuple(x+(y-x)*k for x,y in zip(a,b))
    pose(h,(HX-.02*k,HY),mix(HA,HB,k),ZB-d-.004*min(1,s/.05));pose(f,(FX+.10,FY),mix(FA,FB,q),ZB-d-.0066*q);return T
def dust(t,T,zg,seed=4):
    s=t-T;q=R(seed);V,F=ico(1)
    if s<=0: return None
    vs=[];fs=[];k=0
    for (cx,cy,L,an,n,v0) in((HX,HY,.02,.2,1100,.75),(FX+.1,FY,.12,-.2,60,.14)):
        u=q.uniform(-1,1,n)*L;sd=q.choice([-1,1],n);sp=v0*q.random(n)**1.6;el=q.uniform(.35,1.1,n);a=an+sd*(math.pi/2)+q.normal(0,.5,n);sz=.0009+.0022*q.random(n)**4;x=cx+u*math.cos(an)+np.cos(a)*np.cos(el)*sp*s;y=cy+u*math.sin(an)+np.sin(a)*np.cos(el)*sp*s;z=zg+.004+np.sin(el)*sp*s-.5*gM*s*s
        for i in np.where(z>zg-.004)[0]: vs.append(V*sz[i]*[1,.8,.7]+[x[i],y[i],z[i]]);fs.append(F+k*len(V));k+=1
    if not vs: return None
    return mesh('dust',np.concatenate(vs),np.concatenate(fs),RG)
OUT=A.get('out',ROOT+'film/o/')
if SH in('wide','med','title','low'):
    for i,(x,y,a) in enumerate([(-1.1,.9,-1.2),(-.80,.45,-1.25),(-.98,.05,-1.4),(-.62,-.62,-.9),(-1.25,-1.0,-.4),(.75,.35,-1.9),(1.0,-.05,-1.75),(.62,-.95,-2.4),(1.5,.6,-1.8),(1.35,1.2,-1.7),(1.9,1.5,-1.75),(1.75,2.3,-1.6),(2.4,2.7,-1.7),(2.2,3.5,-1.65),(2.9,3.9,-1.7),(-1.7,-1.7,-.2),(-2.2,-1.35,-.3),(-2.8,-1.8,-.15)]): FP.append((x,y,a,.02))
    ground(-6,7,-5.2,7.8,.0135 if SH=='wide' else .012) if SH!='low' else ground(-3,3.5,-2.6,4.2,.0065)
    far(4.0,.12,1.5);pebbles(1500,(-6,7,-4.5,8),.006,.09,8,hz1);pebbles(260,(-12,30,8,60),.05,.5,9,hz1)
    zg=float(hz1(0,HY)[0]);zh,zf=float(hz1(HX,HY)[0]),float(hz1(FX,FY)[0]);print('ground',zg,zh,zf)
    zg=max(zh,zf)
    s=None
    if SH!='title': s=suit();s.location.z=float(min(hz1(-.2,0)[0],hz1(.2,0)[0]))-.012
    if SH in('wide','med'): lm(*((11.5,22,2.45) if SH=='wide' else (9.6,21,2.45)))
    h=hammer();f=feather()
    T=place(h,f,0,zg);print('T',T)
    if SH=='wide': cam((-1.7,-5.6,1.45),(.95,1.5,1.40),36)
    if SH=='med': cam((-.10,-4.6,1.20),(.05,-.4,.955),43,5.6,(0,-.7,.9))
    if SH=='title': cam((.0,-2.75,.55),(.0,-.72,1.13),50,8,(0,-.7,1.2))
    if SH=='low': cam((-.03,-2.4,.34),(-.03,-.62,.29),36,5.6,(0,-.72,.1))
    bpy.context.view_layer.update()
    if SH=='title': h.location=(-.52,-.72,1.06);h.rotation_euler=(rad(-12),rad(-68),rad(14));f.location=(.47,-.72,1.20);f.rotation_euler=(rad(75),rad(62),rad(8))
    print('px',px((HX,HY,ZB)),px((FX,FY,ZB)),px((HX,HY,zg)),px((FX,FY,zg)))
    fr=A.get('frames');crop=[int(x) for x in A['crop'].split(',')] if 'crop' in A else None
    if not fr:
        if 't' in A: place(h,f,float(A['t']),zg);dust(float(A['t']),T,zg)
        if 'clean' in A:
            for o in list(h.children)+list(f.children): o.hide_render=True
        render(OUT+A.get('name','M_'+SH)+'.exr',crop)
        if 'nodep' not in A: depth(OUT+A.get('name','M_'+SH)+'_z.exr')
    else:
        a,b,st,dt=[float(x) for x in fr.split(':')];ii=np.arange(int(a),int(b),int(st))
        for i in ii:
            t=i*dt;p=OUT+f'{A["name"]}_{i:04d}'
            if os.path.exists(p+'.json'): continue
            place(h,f,t,zg);d=dust(t,T,zg);bpy.context.view_layer.update();HH=W*9//16;K=W/1920
            PH=[h.matrix_world@Vector(v) for v in _V[h.name][::97]];PF=[f.matrix_world@Vector(v) for v in _V[f.name][::97]];C=[boxpx(PH,20*K,W,HH),boxpx(PF,20*K,W,HH),boxpx(shadow(PH,SUN,None,zg),18*K,W,HH),boxpx(shadow(PF,SUN,None,zg),18*K,W,HH)]
            if d: C.append(boxpx([v.co for v in list(d.data.vertices)[::7]],14*K,W,HH))
            multi(p,C)
            if d: bpy.data.objects.remove(d,do_unlink=True)
if SH=='final':
    for (x,y,a) in [(-.62,.30,.5),(-.30,.62,.35),(.55,.42,1.9),(.75,-.35,2.2),(-.75,-.42,.2)]: FP.append((x,y,a,.022))
    ground(-1.5,1.5,-1.2,2.4,.0032);pebbles(500,(-1.4,1.4,-1.1,2.3),.003,.035,8,hz1)
    h=hammer();pose(h,(-.20,.12),(rad(88),rad(-1.5),-.30),float(hz1(-.2,.12)[0])-.002);f=feather();pose(f,(.10,-.14),(.03,.0,2.75),float(hz1(.12,-.13)[0]))
    cam((.10,-.98,.52),(.02,.05,.0),50,4,(.05,-.10,0));render(OUT+'M_final.exr');depth(OUT+'M_final_z.exr')
