# wine glass (cm). modes: hero / top / shat ; n=2 rim mode shape applied to real vertices
from lib import *
from scipy.spatial import Delaunay,Voronoi
O=ROOT+'src/o/';mode=A['m'];os.makedirs(O+mode,exist_ok=True)
gm=mat('g',(.985,.995,.99),0,tr=1,ior=1.52)
_N=gm.node_tree;_o=[n for n in _N.nodes if n.type=='OUTPUT_MATERIAL'][0];_b=_N.nodes['Principled BSDF'];_m2=_N.nodes.new('ShaderNodeMixShader');_l=_N.nodes.new('ShaderNodeLightPath');_t=_N.nodes.new('ShaderNodeBsdfTransparent');_t.inputs[0].default_value=(.86,.88,.88,1)
_N.links.new(_l.outputs['Is Shadow Ray'],_m2.inputs[0]);_N.links.new(_b.outputs[0],_m2.inputs[1]);_N.links.new(_t.outputs[0],_m2.inputs[2]);_N.links.new(_m2.outputs[0],_o.inputs[0])
# profile of the bowl (outer), z from 9 to 20 cm; rim radius 3.0, max 3.9
zs=np.array([9.,9.15,9.6,10.4,11.5,13,14.5,16,18,20.]);rs=np.array([.42,.9,1.75,2.65,3.35,3.8,3.86,3.72,3.38,3.02])
from scipy.interpolate import PchipInterpolator
Rz=PchipInterpolator(zs,rs);th=lambda z:.10+.10*np.clip((11.5-z)/2.5,0,1)   # ~1 mm wall
# arc-length parameter so cells are even
_z=np.linspace(9.0,20,600);_s=np.r_[0,np.cumsum(np.hypot(np.diff(_z),np.diff(Rz(_z))))];S1=_s[-1]
zof=lambda s:np.interp(s,_s,_z)
def nrm(z):
    d=Rz.derivative()(z);k=1/np.sqrt(1+d*d);return k,-d*k
def g(z):return np.clip((z-9.3)/10.7,0,1)**1.7
def P(thg,s,side):  # side 0 outer,1 inner
    z=zof(s);r=Rz(z);nr,nz=nrm(z);t=th(z)*side;return np.stack([(r-nr*t)*np.cos(thg),(r-nr*t)*np.sin(thg),z-nz*t*.6],-1)
def defo(p,a):
    x,y,z=p[...,0],p[...,1],p[...,2];r=np.hypot(x,y);t=np.arctan2(y,x);k=g(z)*np.clip(r/1.,0,1);w=a*np.cos(2*t)*k;v=-a/2*np.sin(2*t)*k
    return np.stack([x+w*np.cos(t)-v*np.sin(t),y+w*np.sin(t)+v*np.cos(t),z],-1)
nt,ns=192,60
def bowl():
    T=np.linspace(0,2*np.pi,nt,endpoint=False);s=np.linspace(0,S1,ns);v=[];f=[]
    ro=[P(T,np.full(nt,q),0) for q in s]
    zr=20;rm=3.02-.05;rim=[np.stack([(rm+.05*np.cos(a))*np.cos(T),(rm+.05*np.cos(a))*np.sin(T),np.full(nt,zr+.05*np.sin(a))],-1) for a in np.linspace(0,np.pi,7)[1:-1]]
    ri=[P(T,np.full(nt,q),1) for q in s[::-1][:-3]]
    rings=ro+rim+ri;v=np.concatenate(rings);n=len(rings)
    for i in range(n-1):
        for k in range(nt):f.append((i*nt+k,i*nt+(k+1)%nt,(i+1)*nt+(k+1)%nt,(i+1)*nt+k))
    f.append(tuple((n-1)*nt+k for k in range(nt)));return v,f
def lathe(prof,name):
    T=np.linspace(0,2*np.pi,96,endpoint=False);v=np.concatenate([np.stack([r*np.cos(T),r*np.sin(T),np.full(96,z)],-1) for r,z in prof]);f=[(i*96+k,i*96+(k+1)%96,(i+1)*96+(k+1)%96,(i+1)*96+k) for i in range(len(prof)-1) for k in range(96)];f.append(tuple(range(96))[::-1]);f.append(tuple((len(prof)-1)*96+k for k in range(96)));return mesh(name,v,f,gm)
stem=[(.02,0),(3.3,0),(3.42,.06),(3.4,.14),(2.6,.24),(1.4,.42),(.7,.75),(.42,1.4),(.34,2.5),(.31,4.5),(.32,6.5),(.36,8),(.42,9.002)]
bv,bf=bowl()
# one closed body: stem profile then bowl
if mode!='shat':
    T=np.linspace(0,2*np.pi,nt,endpoint=False);sv=np.concatenate([np.stack([r*np.cos(T),r*np.sin(T),np.full(nt,z)],-1) for r,z in stem[:-1]]);k0=len(stem)-1
    f=[(i*nt+k,i*nt+(k+1)%nt,(i+1)*nt+(k+1)%nt,(i+1)*nt+k) for i in range(k0) for k in range(nt)]+[tuple(range(nt))[::-1]]+[tuple(q+k0*nt for q in p) for p in bf]
    GV=np.concatenate([sv,bv]);G=mesh('glass',GV,f,gm)
    def setA(a):
        p=defo(GV,a);G.data.vertices.foreach_set('co',p.astype(np.float32).ravel());G.data.update()
# room ----------------------------------------------------------
wood=mat('w',r=.3,noise=(3,(.020,.009,.005),(.13,.062,.028),(.02,.35,.3)),bump=(3,.12,.05,(.02,.35,.3)),coat=.15)
bpy.ops.mesh.primitive_plane_add(size=300);bpy.context.object.data.materials.append(wood)
import random;random.seed(3)
if mode!='top':
    emit((0,140,40),420,150,(.012,.016,.03),1)
    for k in range(46):
        x=random.uniform(-85,85);emit((x,132-random.random(),random.uniform(6,46)),1.5,1.5,random.choice([(1,.55,.2),(1,.75,.42),(1,.4,.16),(.55,.72,1)]),random.uniform(3,14))
    # loudspeaker behind on the left
    bk=mat('bk',(.018,.018,.02),.5);cube((-15.5,17,11),(13,13,22),bk,(0,0,math.radians(-26)),bv=.5)
    e=bpy.data.objects.new('sp',None);sc.collection.objects.link(e);e.location=(-15.5,17,0);e.rotation_euler=(0,0,math.radians(-26))
    cone=mat('cone',(.05,.05,.055),.6);ring=mat('ring',(.5,.5,.52),.25,1)
    for z,r in((7.2,4.6),(16.6,2.2)):
        bpy.ops.mesh.primitive_torus_add(major_radius=r,minor_radius=.3,location=(0,-6.6,z),rotation=(math.pi/2,0,0));o=put(bpy.context.object,ring);o.parent=e
        bpy.ops.mesh.primitive_cone_add(radius1=r,radius2=r*.3,depth=r*.35,location=(0,-6.6+r*.1,z),rotation=(-math.pi/2,0,0),vertices=64);o=put(bpy.context.object,cone);o.parent=e
        o=sph((0,-6.5+r*.15,z),r*.32,cone);o.parent=e
    area((14,26,30),(0,0,14),10,14,(1,.74,.46),9000);area((-26,-8,26),(0,0,12),5,30,(.55,.72,1),7000);area((24,-14,18),(0,0,13),2.5,26,(1,.9,.8),3500)
    bg((.006,.008,.014))
    look((0,-46,17.5),(0,0,12.6),62,None,.10)
    look((2.6,-60,19),(-4.2,0,11.4),66,60,.085)
else:
    for k in range(10):
        a=2*math.pi*k/10;area((22*math.cos(a),22*math.sin(a),33+3*(k%2)),(0,0,19),5,9,(1,.72,.42) if 2<k<8 else (.5,.7,1),5600)
    area((-60,30,60),(0,0,0),30,30,(.5,.65,1),20000);bg((.004,.005,.008))
    look((0,-46,74),(-.6,0,18.3),150,None,.06)
if 'one' in A:
    if mode!='shat':setA(float(A.get('a',0)));render(O+f"test_{mode}.jpg")
elif mode in('hero','top'):
    for i,a in enumerate(np.linspace(-1,1,int(A.get('n',17)))):
        setA(a*float(A['a']));render(O+f"{mode}/{i:03d}.jpg")
if mode=='shat':
    lathe(stem,'stem')
    rg=np.random.default_rng(4);tf,sf=-1.15,S1   # flaw position: rim, facing camera right
    pts=[]
    while len(pts)<170:
        t,s=rg.uniform(-np.pi,np.pi),rg.uniform(.9,S1);d=np.hypot((t-tf+np.pi)%(2*np.pi)-np.pi,(s-sf)/3.6)
        if rg.random()<.15+np.exp(-d*1.0):
            if all(np.hypot(((t-a+np.pi)%(2*np.pi)-np.pi)*3.2,s-b)>.28 for a,b in pts):pts.append((t,s))
    pts=np.array(pts);K=3.2;q=np.c_[pts[:,0]*K,pts[:,1]];per=2*np.pi*K
    allq=np.concatenate([q,q+[per,0],q-[per,0],np.c_[q[:,0],2*S1-q[:,1]],np.c_[q[:,0],-q[:,1]],np.c_[q[:,0]+per,2*S1-q[:,1]],np.c_[q[:,0]-per,2*S1-q[:,1]],np.c_[q[:,0]+per,-q[:,1]],np.c_[q[:,0]-per,-q[:,1]]]);vo=Voronoi(allq)
    sh=[]
    for i in range(len(q)):
        pg=vo.vertices[vo.regions[vo.point_region[i]]];c0=pg.mean(0);pg=c0+(pg-c0)*.992;a=np.argsort(np.arctan2(*(pg-c0).T[::-1]));pg=pg[a]
        bd=[]
        for j in range(len(pg)):
            u,w=pg[j],pg[(j+1)%len(pg)];n=max(1,int(np.ceil(np.hypot(*(w-u))/.18)));bd+=[u+(w-u)*k/n for k in range(n)]
        bd=np.array(bd);gx,gy=np.meshgrid(np.arange(bd[:,0].min(),bd[:,0].max(),.2),np.arange(bd[:,1].min(),bd[:,1].max(),.2));ip=np.c_[gx.ravel(),gy.ravel()]
        def ins(p,m=.06):
            r=np.ones(len(p),bool)
            for j in range(len(pg)):
                u,w=pg[j],pg[(j+1)%len(pg)];e=(w-u)/np.hypot(*(w-u));r&=(e[0]*(p[:,1]-u[1])-e[1]*(p[:,0]-u[0]))>m
            return r
        al=np.r_[bd,ip[ins(ip)]];tri=Delaunay(al).simplices;ar=np.abs(np.cross(np.c_[al[tri[:,1]]-al[tri[:,0]],np.zeros(len(tri))],np.c_[al[tri[:,2]]-al[tri[:,0]],np.zeros(len(tri))])[:,2]);tri=tri[ar>1e-5]
        s=np.clip(al[:,1],0,S1);o_,i_=P(al[:,0]/K,s,0),P(al[:,0]/K,s,1);n=len(al);B=len(bd);vv=np.r_[o_,i_]
        # orient
        a_=np.cross(o_[tri[:,1]]-o_[tri[:,0]],o_[tri[:,2]]-o_[tri[:,0]]);ctr=o_[tri].mean(1);fl=(a_[:,0]*ctr[:,0]+a_[:,1]*ctr[:,1])<0;tri[fl]=tri[fl][:,::-1]
        f=[tuple(t) for t in tri]+[tuple(t[::-1]+n) for t in tri]+[((j+1)%B,j,j+n,(j+1)%B+n) for j in range(B)]
        cm=vv.mean(0);ob=mesh(f's{i}',vv-cm,f,gm,True);md=ob.modifiers.new('e','EDGE_SPLIT');md.split_angle=.6;ob.location=cm;ob.rotation_mode='QUATERNION'
        d=np.hypot((pts[i,0]-tf+np.pi)%(2*np.pi)-np.pi,(pts[i,1]-sf)/3.6);sh.append(dict(o=ob,c=cm,R=np.abs(vv-cm).max(),d=d,area=ar.sum()))
    # rigid shards: released when the crack front passes, flung by the rim's stored energy (~1-2 m/s), gravity, bounces
    from mathutils import Quaternion
    dt=1/8000;tt=0;X=np.array([s['c'] for s in sh]);D=np.array([s['d'] for s in sh]);t0=D/D.max()*.0035
    er=X*[1,1,0];er/=np.linalg.norm(er,axis=1)[:,None]+1e-9;zf=(X[:,2]-9)/11
    U=er*(60+130*rg.random((len(X),1)))*(.25+zf[:,None])*np.sign(np.cos(2*(np.arctan2(X[:,1],X[:,0])))+1.6)[:,None]+rg.normal(0,18,X.shape);U[:,2]+=rg.uniform(-30,70,len(X))*zf
    om=rg.normal(0,28,X.shape);qs=[Quaternion() for _ in sh];keep=X[:,2]<10.2
    RR=np.array([s['R'] for s in sh]);fr=0;N=int(A.get('n',96));slow=float(A.get('slow',18));step=1/24/slow;nxt=0;want=[int(z) for z in A['f'].split(',')] if 'f' in A else range(N)
    while fr<N:
        if tt>=nxt-1e-9:
            if fr in want:
                for i,s in enumerate(sh):s['o'].location=X[i];s['o'].rotation_quaternion=qs[i]
                render(O+f"shat/{fr:03d}.jpg")
            fr+=1;nxt+=step
        act=(tt>t0)&~keep;U[act,2]-=981*dt;X[act]+=U[act]*dt
        lo=act&(X[:,2]<RR*.3)&(U[:,2]<0);U[lo,2]*=-.3;U[lo,:2]*=.8;om[lo]*=.7
        for i in np.where(act)[0]:
            w=om[i];a=np.linalg.norm(w)*dt;qs[i]=Quaternion(V(w).normalized(),a)@qs[i]
        tt+=dt
