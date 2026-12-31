import bpy,math,sys,os,time,numpy as np
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
from mathutils import Vector,Matrix,Euler
R=np.random.default_rng
S=None
def start(w=1920,h=1080,spp=96,th=4,transparent=False,bounces=6,exr=True):
    global S
    bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene
    S.render.engine='CYCLES';c=S.cycles;c.device='CPU';c.samples=spp;c.use_denoising=True;c.use_adaptive_sampling=True;c.adaptive_threshold=.02;c.adaptive_min_samples=16
    c.max_bounces=bounces;c.caustics_reflective=False;c.caustics_refractive=False;c.sample_clamp_indirect=4;S.render.use_persistent_data=True
    S.render.resolution_x=w;S.render.resolution_y=h;S.render.threads_mode='FIXED';S.render.threads=th;S.render.film_transparent=transparent
    S.render.image_settings.file_format='OPEN_EXR';S.render.image_settings.color_depth='16';S.render.image_settings.color_mode='RGBA' if transparent else 'RGB'
    return S
def world(col=(0,0,0),k=1.):
    w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;b=w.node_tree.nodes['Background'];b.inputs[0].default_value=(*col,1);b.inputs[1].default_value=k
def link(o): S.collection.objects.link(o);return o
def mat(n,col=(.5,.5,.5),rough=.5,metal=0,tr=0,**k):
    m=bpy.data.materials.new(n);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*col,1);b.inputs['Roughness'].default_value=rough;b.inputs['Metallic'].default_value=metal;b.inputs['Transmission Weight'].default_value=tr
    for a,v in k.items(): b.inputs[a.replace('_',' ')].default_value=v
    return m
class N:  # tiny node helper
    def __init__(s,m): s.t=m.node_tree;s.b=s.t.nodes['Principled BSDF']
    def n(s,ty,**k):
        x=s.t.nodes.new(ty)
        for a,v in k.items():
            if a.startswith('i_'): x.inputs[a[2:].replace('_',' ')].default_value=v
            else: setattr(x,a,v)
        return x
    def l(s,a,b): s.t.links.new(a,b)
    def ramp(s,fac,*st):
        r=s.n('ShaderNodeValToRGB');e=r.color_ramp.elements
        while len(e)<len(st): e.new(.5)
        for q,(p,c) in zip(e,st): q.position=p;q.color=(*c,1) if len(c)==3 else c
        s.l(fac,r.inputs[0]);return r.outputs[0]
    def bump(s,h,k=.3,d=.01,nrm=None):
        b=s.n('ShaderNodeBump');b.inputs['Strength'].default_value=k;b.inputs['Distance'].default_value=d;s.l(h,b.inputs['Height'])
        if nrm: s.l(nrm,b.inputs['Normal'])
        return b.outputs[0]
    def noise(s,sc,det=6,ro=.55,vec=None,dist=0.):
        x=s.n('ShaderNodeTexNoise');x.inputs['Scale'].default_value=sc;x.inputs['Detail'].default_value=det;x.inputs['Roughness'].default_value=ro;x.inputs['Distortion'].default_value=dist
        if vec: s.l(vec,x.inputs['Vector'])
        return x.outputs[0]
    def pos(s,obj=True,sc=(1,1,1)):
        c=s.n('ShaderNodeTexCoord');m=s.n('ShaderNodeMapping');m.inputs['Scale'].default_value=sc;s.l(c.outputs['Object'],m.inputs[0]);return m.outputs[0]
    def attr(s,name): return s.n('ShaderNodeAttribute',attribute_name=name)
def mesh(name,v,f,m=None,smooth=True,col=None):
    me=bpy.data.meshes.new(name);v=np.asarray(v,'f4');me.vertices.add(len(v));me.vertices.foreach_set('co',v.ravel())
    if isinstance(f,np.ndarray):
        n,k=f.shape;me.loops.add(n*k);me.loops.foreach_set('vertex_index',f.ravel().astype('i4'));me.polygons.add(n);me.polygons.foreach_set('loop_start',np.arange(n,dtype='i4')*k)
        try: me.polygons.foreach_set('loop_total',np.full(n,k,'i4'))
        except Exception: pass
        me.update(calc_edges=True)
    else: me.from_pydata([],[],[]) if 0 else None;(me.clear_geometry(),me.from_pydata([tuple(x) for x in v],[],[tuple(x) for x in f]),me.update())
    if col is not None:
        a=me.color_attributes.new('col','FLOAT_COLOR','POINT');c=np.ones((len(v),4),'f4');c[:,:3]=np.asarray(col).reshape(len(v),-1);a.data.foreach_set('color',c.ravel())
    me.polygons.foreach_set('use_smooth',np.full(len(me.polygons),smooth));o=link(bpy.data.objects.new(name,me))
    if m: me.materials.append(m)
    return o
def grid(nx,ny):
    i=np.arange((nx-1)*(ny-1));y,x=np.divmod(i,nx-1);a=y*nx+x;return np.stack([a,a+1,a+nx+1,a+nx],1)
def bev(o,w,s=3): b=o.modifiers.new('b','BEVEL');b.width=w;b.segments=s;b.limit_method='ANGLE';b.angle_limit=.6;return o
def box(c,d,m,b=.0,rot=(0,0,0)):
    x,y,z=np.array(d)/2;v=[(-x,-y,-z),(x,-y,-z),(x,y,-z),(-x,y,-z),(-x,-y,z),(x,-y,z),(x,y,z),(-x,y,z)];f=[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]
    o=mesh('box',v,f,m,smooth=b>0);o.location=c;o.rotation_euler=rot
    if b: bev(o,b)
    return o
def lathe(pr,m,n=64,name='l'):
    pr=np.array(pr,float);t=np.linspace(0,2*np.pi,n,endpoint=False);v=np.stack([pr[:,None,0]*np.cos(t),pr[:,None,0]*np.sin(t),np.broadcast_to(pr[:,None,1],(len(pr),n))],-1).reshape(-1,3)
    f=[(i*n+k,i*n+(k+1)%n,(i+1)*n+(k+1)%n,(i+1)*n+k) for i in range(len(pr)-1) for k in range(n)];o=mesh(name,v,np.array(f),m);o.data.set_sharp_from_angle(angle=.65);return o
def cyl(p,q,r,m,v=32,r2=None,b=None):
    p,q=Vector(p),Vector(q);bpy.ops.mesh.primitive_cone_add(vertices=v,radius1=r,radius2=r if r2 is None else r2,depth=(q-p).length,location=(p+q)/2);o=bpy.context.object;o.rotation_mode='QUATERNION';o.rotation_quaternion=(q-p).to_track_quat('Z','Y');o.data.materials.append(m)
    for f in o.data.polygons:f.use_smooth=len(f.vertices)==4
    bev(o,min(.003,r*.25) if b is None else b,2);return o
def tube(P,r,m,n=10):
    P=np.asarray(P,float);T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1)[:,None];u=np.cross(T,[.13,.31,.94]);u/=np.linalg.norm(u,axis=1)[:,None];w=np.cross(T,u);r=np.broadcast_to(r,(len(P),))
    t=np.linspace(0,2*np.pi,n,endpoint=False);v=(P[:,None]+r[:,None,None]*(np.cos(t)[None,:,None]*u[:,None]+np.sin(t)[None,:,None]*w[:,None])).reshape(-1,3)
    f=np.array([(i*n+k,i*n+(k+1)%n,(i+1)*n+(k+1)%n,(i+1)*n+k) for i in range(len(P)-1) for k in range(n)]);return mesh('tube',v,f,m)
def empty(ch,name='e'):
    e=link(bpy.data.objects.new(name,None))
    for c in ch: c.parent=e
    return e
def area(loc,tgt,sx,sy,col,p,vis=False):
    l=bpy.data.lights.new('a','AREA');l.shape='RECTANGLE';l.size=sx;l.size_y=sy;l.color=col;l.energy=p;o=link(bpy.data.objects.new('a',l));o.location=loc;o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler();o.visible_camera=vis;return o
def sun(d,k,ang=.0093,col=(1,1,1)):
    l=bpy.data.lights.new('s','SUN');l.energy=k;l.angle=ang;l.color=col;o=link(bpy.data.objects.new('s',l));o.rotation_euler=Vector(d).to_track_quat('Z','Y').to_euler();return o
def cam(P,G,lens=50,fstop=None,focus=None,roll=0):
    c=bpy.data.cameras.new('c');o=link(bpy.data.objects.new('c',c));S.camera=o;c.sensor_width=36;c.lens=lens;c.clip_end=1e5;c.clip_start=.01;o.location=P;d=Vector(G)-Vector(P);o.rotation_euler=(d.to_track_quat('-Z','Y')@Euler((0,0,roll)).to_quaternion()).to_euler()
    if fstop: c.dof.use_dof=True;c.dof.focus_distance=(Vector(focus)-Vector(P)).length if focus is not None else d.length;c.dof.aperture_fstop=fstop
    return o
def render(path,crop=None,spp=None):
    """crop: (x0,y0,x1,y1) in full-resolution pixels, y down"""
    W,H=S.render.resolution_x,S.render.resolution_y;S.render.use_border=S.render.use_crop_to_border=crop is not None
    if crop: S.render.border_min_x=crop[0]/W;S.render.border_max_x=crop[2]/W;S.render.border_min_y=1-crop[3]/H;S.render.border_max_y=1-crop[1]/H
    if spp: S.cycles.samples=spp
    S.render.filepath=path;t=time.time();bpy.ops.render.render(write_still=True);print('RT',path,round(time.time()-t,1),flush=True)
def depth(path):
    m=bpy.data.materials.new('dep');m.use_nodes=True;t=m.node_tree;t.nodes.clear();c=t.nodes.new('ShaderNodeCameraData');e=t.nodes.new('ShaderNodeEmission');o=t.nodes.new('ShaderNodeOutputMaterial');t.links.new(c.outputs['View Z Depth'],e.inputs[0]);t.links.new(e.outputs[0],o.inputs[0])
    vl=bpy.context.view_layer;vl.material_override=m;cy=S.cycles;o_=(cy.samples,cy.use_denoising,S.camera.data.dof.use_dof,S.render.film_transparent,cy.pixel_filter_type);cy.samples=1;cy.use_denoising=False;S.camera.data.dof.use_dof=False
    render(path);vl.material_override=None;cy.samples,cy.use_denoising,S.camera.data.dof.use_dof=o_[:3]
def px(P):
    from bpy_extras.object_utils import world_to_camera_view as w
    bpy.context.view_layer.update();q=w(S,S.camera,Vector(P));return q.x*S.render.resolution_x,(1-q.y)*S.render.resolution_y,q.z
# ------------------------------------------------------------------ props
def hammer(gold=False):
    """Apollo-style geological hammer, 39 cm. Local: handle along +x, head at origin side; centre of mass near x=.09"""
    al=mat('alu',(.62,.62,.60),.32,1);n=N(al);h=n.noise(60,3,.6,n.pos(sc=(1,1,6)));n.l(n.ramp(h,(.3,(.24,)*3),(.75,(.46,)*3)),n.b.inputs['Roughness']);n.l(n.bump(h,.12,.0006),n.b.inputs['Normal'])
    st=mat('steel',(.42,.42,.43),.36,1);n=N(st);h=n.noise(90,5,.65);n.l(n.ramp(h,(.35,(.30,.30,.31)),(.7,(.52,.52,.53))),n.b.inputs['Base Color']);n.l(n.bump(h,.25,.0008),n.b.inputs['Normal'])
    gr=mat('grip',(.028,.028,.030),.62)
    P=[]
    P.append(bev(mesh('h',*_loft([(-.075,.017,.017),(-.069,.0185,.0185),(-.045,.0185,.0185),(-.040,.013,.0135),(-.020,.013,.0135),(-.016,.0165,.017),(.016,.0165,.017),(.022,.013,.014),(.050,.0125,.0105),(.088,.0135,.0025)]),st,smooth=False),.0016,3)) # head along local z
    pr=[(0,-.0),(.0125,.0),(.0125,.03),(.0105,.045),(.0105,.17),(.0145,.176),(.0145,.355),(.0125,.362),(0,.362)]
    a=lathe(pr[:5],al,48);a.rotation_euler=(0,math.pi/2,0);P.append(a)
    q=[(.0105,.168),(.0150,.171)]
    for i in range(22): z=.176+i*.0080;q+=[(.0155,z),(.0155,z+.0048),(.0142,z+.0056),(.0142,z+.0074)]
    q+=[(.0155,.354),(.0140,.360),(.0,.361)];b=lathe(q,gr,48);b.rotation_euler=(0,math.pi/2,0);P.append(b)
    r=lathe([(.0,.360),(.0105,.360),(.0105,.366),(.008,.370),(0,.370)],al,32);r.rotation_euler=(0,math.pi/2,0);P.append(r)
    return empty(P,'hammer')
def _loft(secs,n=8):
    v=[];f=[]
    for z,a,b in secs:
        c=.30
        for sx,sy in((1,1-c),(1-c,1),(-(1-c),1),(-1,1-c),(-1,-(1-c)),(-(1-c),-1),(1-c,-1),(1,-(1-c))): v.append((sx*a,sy*b,z))
    for i in range(len(secs)-1):
        for k in range(8): f.append((i*8+k,i*8+(k+1)%8,(i+1)*8+(k+1)%8,(i+1)*8+k))
    f.append(tuple(range(7,-1,-1)));f.append(tuple((len(secs)-1)*8+k for k in range(8)));return v,f
def feather(seed=3,L=.315,curl=1.,barsc=1.):
    """falcon primary: quill along +x from 0 to L (centred), vane in the xy plane, convex up"""
    r=R(seed);nb=430;v=[];f=[];col=[]
    zc=lambda x:-.018*curl*((x/L-.45)*2)**2+.006*curl
    yc=lambda x:.010*np.sin(np.pi*x/L*.9)
    def add(P,wid,nrm,c):
        i0=len(v)
        for p,w,cc in zip(P,wid,c): v.extend([p-w,p+w]);col.extend([cc,cc])
        for k in range(len(P)-1): a=i0+2*k;f.append((a,a+1,a+3,a+2))
    for side in(-1,1):
        W0=.017 if side<0 else .037
        off=0;clump=0
        for i in range(nb):
            s=(i+.5)/nb;x0=L*(.17+.83*s);w=W0*(np.clip(s/.10,0,1)**.7)*(1-np.clip((s-.80)/.215,0,1)**2.1)**.6
            if r.random()<.035: clump=r.uniform(-.35,.35)*(1 if r.random()<.75 else 2.2)
            clump*=.94;K=9;t=np.linspace(0,1,K);sw=.62+.35*(1-s)+.12*clump
            lx=w*(sw*t+.35*t**2)+(.012*(1-t)*0);ly=side*w*(t*(1-.10*t));x=x0+lx+.0015*clump*t;y=yc(x0)+ly
            z=zc(x0)+w*(-.18*t**2)*curl+.0016*clump*t+r.normal(0,.00022)*t
            P=np.stack([x,y,z],1);dr=np.gradient(P,axis=0);dr/=np.linalg.norm(dr,axis=1)[:,None];wd=np.cross(dr,[0,0,1.]);wd*=((L*.83/nb*.80)*(1-.55*t**6))[:,None]
            base=np.array([.150,.105,.075]);pale=np.array([.60,.47,.34]);bar=.5+.5*np.sin((x/L+.018*side*0+.10*t)*2*np.pi*11*barsc+.6);b=np.clip((bar-.62)/.18,0,1)*(np.clip((t-.10)/.15,0,1))*(np.clip((.93-t)/.12,0,1))*(.95 if side>0 else .55)*np.clip((.93-s)/.1,0,1)
            edge=np.clip((t-.90)/.1,0,1)*.35;c=(base*(1-b)[:,None]+pale*b[:,None])*(1-edge)[:,None]+pale*edge[:,None];c=c*(.88+.24*r.random());add(P,wd,None,c)
        for i in range(70): # downy base
            s=r.random();x0=L*(.13+.06*s);l=.012+.014*r.random();t=np.linspace(0,1,7);an=side*(1.0+.5*r.random());P=np.stack([x0+l*t*np.cos(an)+.002*np.sin(t*7+i),yc(x0)+l*t*np.sin(an),zc(x0)+.004*np.sin(t*5+i)*t+r.normal(0,.003)*t],1);add(P,np.outer(1-.8*t,[.00028,0,.0001]),None,np.tile([.62,.56,.50],(7,1)))
    m=mat('vane',(.3,.2,.1),.55,Sheen_Weight=.25);n=N(m);a=n.attr('col');n.l(a.outputs['Color'],n.b.inputs['Base Color']);n.b.inputs['Subsurface Weight'].default_value=0
    tr=n.n('ShaderNodeBsdfTranslucent');mx=n.n('ShaderNodeMixShader');mx.inputs[0].default_value=.28;n.l(a.outputs['Color'],tr.inputs[0]);n.l(n.b.outputs[0],mx.inputs[1]);n.l(tr.outputs[0],mx.inputs[2]);n.l(mx.outputs[0],n.t.nodes['Material Output'].inputs[0])
    va=mesh('vane',np.array(v),np.array(f),m,col=np.array(col));va.location=(-L/2,0,0)
    q=mat('quill',(.62,.50,.34),.30,Subsurface_Weight=0);x=np.linspace(0,L*.985,70);sh=tube(np.stack([x,yc(x),zc(x)+.0006],1),.0019*(1-.86*(x/L)**1.1)*np.clip(.35+x/.006,0,1),q,12);sh.location=(-L/2,0,0)
    return empty([va,sh],'feather')
def fbm3(P,oct=5,seed=0,f0=1.,lac=2.03,gain=.5):
    out=np.zeros(P.shape[:-1]);a=1.;f=f0
    for o in range(oct): out+=a*vn(P*f+17.3*o+seed*5.1);a*=gain;f*=lac
    return out
def vn(p):
    i=np.floor(p).astype(np.int64);f=p-i;f=f*f*(3-2*f)
    def h(i): 
        n=(i[...,0]*374761393+i[...,1]*668265263+i[...,2]*2147483647)&0xffffffff;n=((n^(n>>13))*1274126177)&0xffffffff;return ((n^(n>>16))&0xffff)/32767.5-1
    r=0
    for a in(0,1):
        for b in(0,1):
            for c in(0,1): r=r+h(i+np.array([a,b,c]))*(f[...,0] if a else 1-f[...,0])*(f[...,1] if b else 1-f[...,1])*(f[...,2] if c else 1-f[...,2])
    return r
def ico(n):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=n,radius=1);o=bpy.context.object;v=np.array([x.co[:] for x in o.data.vertices]);f=np.array([p.vertices[:] for p in o.data.polygons]);bpy.data.objects.remove(o,do_unlink=True);return v,f
def rock(r,m,seed=0,sub=6,sq=(1,.86,.8),rough=.10):
    v,f=ico(sub);d=1+.24*fbm3(v,2,seed,1.1);g=R(seed)
    for k in range(16): # facets
        n=g.normal(size=3);n/=np.linalg.norm(n);h=g.uniform(.80,1.0);q=(v*d[:,None])@n;d=np.where(q>h,d*(h+(q-h)*.18)/np.maximum(q,1e-6),d)
    d=d+rough*.30*fbm3(v,6,seed+3,4.);return mesh('rock',v*d[:,None]*np.array(sq)*r,f,m)
def stone_mat(a=(.30,.25,.20),b=(.50,.44,.36),sc=9.):
    m=mat('stone',a,.9);n=N(m);p=n.pos();h=n.noise(sc,9,.68,p);h2=n.noise(sc*14,5,.7,p);n.l(n.ramp(h,(.35,a),(.62,b),(.8,tuple(x*1.25 for x in b))),n.b.inputs['Base Color']);n.l(n.bump(h2,.5,.004,n.bump(h,.5,.012)),n.b.inputs['Normal']);return m
def wood(m0='wood',a=(.16,.075,.032),b=(.34,.17,.075),sc=1.,rough=.42,ax=0):
    m=mat(m0,a,rough);n=N(m);s=[14,14,14];s[ax]=.9;p=n.pos(sc=tuple(x*sc for x in s));h=n.noise(1.6,8,.62,p,.7);s2=[160,160,160];s2[ax]=4;g=n.noise(1.,4,.6,n.pos(sc=tuple(x*sc for x in s2)))
    n.l(n.ramp(h,(.30,tuple(x*.6 for x in a)),(.5,a),(.72,b)),n.b.inputs['Base Color']);n.l(n.bump(g,.18,.0012,n.bump(h,.12,.002)),n.b.inputs['Normal']);n.l(n.ramp(g,(.3,(rough*.8,)*3),(.8,(min(1,rough*1.35),)*3)),n.b.inputs['Roughness']);return m
def suit(lift=24.5):
    """NASA Z-2 suit model with the arms raised, dark boots and blue rings greyed, visor gilded"""
    a=set(bpy.data.objects);bpy.ops.import_scene.gltf(filepath=ROOT+'glb/Z2_Spacesuit.glb');o=[x for x in bpy.data.objects if x not in a and x.type=='MESH'][0]
    M=np.array(o.matrix_world);v=np.zeros(len(o.data.vertices)*3,'f4');o.data.vertices.foreach_get('co',v);v=v.reshape(-1,3)@M[:3,:3].T+M[:3,3]
    piv=np.array([-.02,1.50]);d=np.array([-.58,-.43]);d/=np.linalg.norm(d);q=v[:,1:]-piv;s=q@d;pp=np.abs(q@np.array([-d[1],d[0]]));sm=lambda a,b,x:(lambda u:u*u*(3-2*u))(np.clip((x-a)/(b-a),0,1))
    w=sm(-.02,.26,s)*sm(.12,.19,np.abs(v[:,0]))*(1-sm(.15,.21,pp));w=np.where((s>.42)&(pp<.2),1.,w);w[(np.abs(v[:,0])<.12)|((v[:,2]<1.0))]=0
    an=-math.radians(lift)*w;y=q[:,0]*np.cos(an)-q[:,1]*np.sin(an);z=q[:,0]*np.sin(an)+q[:,1]*np.cos(an);v[:,1]=piv[0]+y;v[:,2]=piv[1]+z;v[:,2]-=v[:,2].min()
    o.parent=None;o.matrix_world=Matrix.Identity(4);o.data.vertices.foreach_set('co',v.ravel());o.data.update()
    m=o.data.materials[0];n=N(m);tex=n.t.nodes['Image Texture'].outputs[0];n.b.inputs['Roughness'].default_value=.72;n.b.inputs['Metallic'].default_value=0
    hs=n.n('ShaderNodeSeparateColor',mode='HSV');n.l(tex,hs.inputs[0])
    nv=len(v);c=np.zeros((nv,3));c[:,0]=1-sm(.33,.39,v[:,2]);hd=np.array([0,-.165,1.70]);rr=np.linalg.norm((v-hd)/np.array([.17,.2,.155]),axis=1);c[:,1]=(v[:,1]<-.14)*(v[:,2]>1.50)*(v[:,2]<1.835)*(np.abs(v[:,0])<.18)
    at=o.data.color_attributes.new('msk','FLOAT_COLOR','POINT');q=np.ones((nv,4),'f4');q[:,:3]=c;at.data.foreach_set('color',q.ravel());A=n.attr('msk');sp=n.n('ShaderNodeSeparateColor');n.l(A.outputs['Color'],sp.inputs[0])
    def math_(op,a,b):
        x=n.n('ShaderNodeMath',operation=op);x.use_clamp=True
        for i,k in enumerate((a,b)): 
            if hasattr(k,'links'): n.l(k,x.inputs[i])
            else: x.inputs[i].default_value=k
        return x.outputs[0]
    def mix(f,a,b):
        x=n.n('ShaderNodeMix',data_type='RGBA');n.l(f,x.inputs[0])
        for i,k in((6,a),(7,b)): n.l(k,x.inputs[i]) if hasattr(k,'links') else setattr(x.inputs[i],'default_value',(*k,1))
        return x.outputs[2]
    nz=n.noise(7,6,.6);boot=n.ramp(nz,(.3,(.13,.125,.115)),(.7,(.27,.26,.245)));c1=mix(sp.outputs[0],tex,boot)
    dark=math_('MULTIPLY',sp.outputs[1],math_('LESS_THAN',hs.outputs[2],.33));c2=mix(dark,c1,(1.,.60,.16));n.l(c2,n.b.inputs['Base Color']);n.l(dark,n.b.inputs['Metallic'])
    x=n.n('ShaderNodeMix');n.l(dark,x.inputs[0]);x.inputs[2].default_value=.75;x.inputs[3].default_value=.055;n.l(x.outputs[0],n.b.inputs['Roughness'])
    for l in list(n.t.links):
        if l.to_socket.name=='Specular IOR Level': n.t.links.remove(l)
    return o

import json
def boxpx(P,m,W,H):
    q=np.array([px(p) for p in P]);q=q[q[:,2]>.05]
    if not len(q): return None
    a=np.floor(q[:,:2].min(0)-m);b=np.ceil(q[:,:2].max(0)+m);c=[int(max(0,a[0])),int(max(0,a[1])),int(min(W,b[0])),int(min(H,b[1]))];return c if c[2]-c[0]>4 and c[3]-c[1]>4 else None
def shadow(P,sd,wall=None,zg=0.):
    """where the points' sun shadows fall: floor z=zg, or wall plane y=wall"""
    out=[];sd=np.array(sd,float)
    for p in P:
        t=(p[2]-zg)/sd[2]
        if wall is not None: t=min(t,(p[1]-wall)/sd[1]) if sd[1]<0 else t
        out.append(np.array(p)-sd*t)
    return out
def multi(path,crops):
    """render several small windows of one frame; merge overlapping ones"""
    c=[list(x) for x in crops if x];go=True
    while go:
        go=False
        for i in range(len(c)):
            for j in range(i+1,len(c)):
                a,b=c[i],c[j]
                if a[0]<b[2] and b[0]<a[2] and a[1]<b[3] and b[1]<a[3]: c[i]=[min(a[0],b[0]),min(a[1],b[1]),max(a[2],b[2]),max(a[3],b[3])];c.pop(j);go=True;break
            if go: break
    for k,x in enumerate(c): render(f'{path}_{k}.exr',x)
    json.dump(c,open(path+'.json','w'))
