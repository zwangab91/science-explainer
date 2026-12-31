import bpy,sys,numpy as np,time
from scipy.ndimage import map_coordinates,gaussian_filter
from scipy.spatial import cKDTree
R=np.load('cache/ridge.npz');H=np.load('cache/hand.npz');X0,Y0,S=-6.2,-3.2,17.2;N=3072;px=S/N
v=np.stack([H['v'][:,0],-H['v'][:,2],-H['v'][:,1]],1);n=np.stack([H['n'][:,0],-H['n'][:,2],-H['n'][:,1]],1);f=H['f']
T=np.array([2.27,11.35])
fr=n[:,2]>.2;near=cKDTree(v[fr][:,:2]).query(T,k=6)[1];Tz=v[fr][near,2].mean();Tn=n[fr][near].mean(0);Tn/=np.linalg.norm(Tn);print('target z',Tz,'normal',Tn)
def smp(a,x,y,o=1): return map_coordinates(a,[(y-Y0)/px-.5,(x-X0)/px-.5],order=o,mode='nearest')
rg=np.random.default_rng(5)
# pores: along ridge crests, about .55 mm apart, near the target only
gx,gy=np.meshgrid(np.arange(-1.3,1.3,.004),np.arange(-1.3,1.3,.004));rr=smp(R['raw'],gx+T[0],gy+T[1],3);c=np.stack([gx[rr>1.25],gy[rr>1.25]],1);c=c[rg.permutation(len(c))];keep=[]
grid={}
for p in c:
    k=(int(p[0]//.05),int(p[1]//.05))
    if all(np.hypot(*(p-q))>.052 for a in(-1,0,1) for b in(-1,0,1) for q in grid.get((k[0]+a,k[1]+b),[])): grid.setdefault(k,[]).append(p);keep.append(p)
P=np.array(keep);print(len(P),'pores');PT=cKDTree(P);pr=rg.uniform(.0035,.006,len(P))
# corneocytes: jittered hexagons 30 um across
d=.0030;m=int(.56/d);hx=np.array([((i+.5*(k%2))*d,k*d*.866) for i in range(-m,m) for k in range(-m,m)])+rg.normal(0,d*.17,(4*m*m,2));FT=cKDTree(hx);ft=rg.normal(0,1,(len(hx),2));fh=rg.random(len(hx));fc=rg.random(len(hx))
def height(x,y,pp):
    X,Y=x+T[0],y+T[1];rw=smp(R['raw'],X,Y,3);cr=smp(R['crease'],X,Y);rid=np.tanh(1.4*rw)
    h=.0034*rid*(1-.8*smp(R['cs'],X,Y))-.035*cr;col=rid*.5+.5;pore=np.zeros_like(x);peel=np.zeros_like(x);tone=np.zeros_like(x)
    if pp<.004:
        dd,i=PT.query(np.stack([x,y],-1).reshape(-1,2),distance_upper_bound=.02);i=np.minimum(i,len(P)-1);q=(np.minimum(dd,.02)/pr[i]).reshape(x.shape);pore=1/(1+np.exp((q-1)*7));h=h-.0055*pore+.0006*np.exp(-((q-1.5)/.35)**2)
    if pp<.00026:
        wx=x+.00025*np.sin(y*1500+2*np.sin(x*700));wy=y+.00025*np.sin(x*1300+2*np.sin(y*800))
        dd,i=FT.query(np.stack([wx,wy],-1).reshape(-1,2),k=2);e=((dd[:,1]-dd[:,0])/d).reshape(x.shape);i=i[:,0].reshape(x.shape);lx=(wx-hx[i,0])/d;ly=(wy-hx[i,1])/d
        edge=1-np.clip(e/.13,0,1);lift=np.clip(ft[i,0]*lx+ft[i,1]*ly,-.6,.9)
        fine=np.clip((.00026-pp)/.00014,0,1);h=h+fine*(.00022*lift+.00020*fh[i]-.00010*edge)
        # tiny wrinkles on each flake
        h=h+.000014*np.sin((lx*np.cos(fc[i]*6.3)+ly*np.sin(fc[i]*6.3))*38+3*np.sin(ly*7+fc[i]*9))*(1-edge)
        peel=np.clip(lift*1.2,0,1)*np.clip(1-e/.2,0,1);tone=fc[i]-.5
    return h,col,pore,peel,tone,cr
def look(ob,p): import mathutils;ob.rotation_euler=(mathutils.Vector(p)-ob.location).to_track_quat('-Z','Y').to_euler()
sc=bpy.context.scene
for o in list(bpy.data.objects): bpy.data.objects.remove(o)
me=bpy.data.meshes.new('h');me.from_pydata((v-[T[0],T[1],Tz]).tolist(),[],f.tolist());me.shade_smooth();ob=bpy.data.objects.new('h',me);sc.collection.objects.link(ob)
cam=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',cam);sc.collection.objects.link(co);DIST=70.;co.location=(0,0,DIST);cam.clip_end=2000;sc.camera=co;cam.sensor_width=36
def area(name,loc,size,e,c):
    l=bpy.data.lights.new(name,'AREA');l.size=size;l.energy=e;l.color=c;o=bpy.data.objects.new(name,l);o.location=loc;look(o,(0,-3,-1));sc.collection.objects.link(o);return o
mat=bpy.data.materials.new('s');mat.use_nodes=True;nt=mat.node_tree;bs=[q for q in nt.nodes if q.type=='BSDF_PRINCIPLED'][0]
g=nt.nodes.new('ShaderNodeNewGeometry');mp=nt.nodes.new('ShaderNodeMapping');mp.vector_type='POINT';ih=nt.nodes.new('ShaderNodeTexImage');ic=nt.nodes.new('ShaderNodeTexImage');bp=nt.nodes.new('ShaderNodeBump')
for q in(ih,ic): q.interpolation='Cubic' if q is ih else 'Linear';q.extension='EXTEND';nt.links.new(mp.outputs[0],q.inputs[0])
nt.links.new(g.outputs['Position'],mp.inputs['Vector']);nt.links.new(ih.outputs[0],bp.inputs['Height']);nt.links.new(bp.outputs[0],bs.inputs['Normal']);nt.links.new(ic.outputs[0],bs.inputs['Base Color'])
bp.inputs['Strength'].default_value=1
bs.inputs['Subsurface Weight'].default_value=.55;bs.inputs['Subsurface Radius'].default_value=(1,.32,.16);bs.inputs['Subsurface Scale'].default_value=.12;bs.inputs['Roughness'].default_value=.44;bs.inputs['Specular IOR Level'].default_value=.42
me.materials.append(mat)
def img(name,a,node):
    h,w=a.shape[:2];b=bpy.data.images.new(name,w,h,float_buffer=True,is_data=True);b.pixels.foreach_set(np.concatenate([a,np.ones((h,w,1))],-1).astype('f4').ravel());b.update();node.image=b
sc.render.engine='CYCLES';cy=sc.cycles;cy.device='CPU';cy.use_denoising=True;cy.denoiser='OPENIMAGEDENOISE';sc.view_settings.view_transform='Raw';sc.render.image_settings.file_format='OPEN_EXR';sc.render.image_settings.color_depth='16';sc.render.film_transparent=True
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;bg=w.node_tree.nodes['Background'] if 'Background' in w.node_tree.nodes else [q for q in w.node_tree.nodes if q.type=='BACKGROUND'][0];bg.inputs[0].default_value=(.10,.16,.34,1)
def plate(W,out,RX,spp,passes='AB'):
    RY=RX*9//16;MW=W*1.15;sc.render.resolution_x=RX;sc.render.resolution_y=RY;cy.samples=spp;cam.lens=36*DIST/MW;cam.lens_unit='MILLIMETERS'
    tx=min(4096,int(RX*1.5));A=MW*1.04;pp=A/tx;a=(np.arange(tx)+.5)/tx*A-A/2;x,y=np.meshgrid(a,a[(tx-int(tx*.6))//2:(tx+int(tx*.6))//2] if W<3 else a)
    Ay=A*y.shape[0]/tx;h,rid,po,pe,tone,cr=height(x,y,pp)
    if W>5: h=h+.0035*smp(R['nz'],x+T[0],y+T[1])
    col=np.array([.62,.31,.205])*(1+.10*(rid-.5))[...,None]*np.stack([1+0*po,1-.10*(1-rid),1-.12*(1-rid)],-1)
    col*=(1+.10*tone)[...,None];col=col*(1-.62*po[...,None])*(1-np.array([.25,.45,.5])*np.minimum(cr*1.1,1)[...,None])+pe[...,None]*np.array([.20,.19,.16])
    img('h',np.repeat(h[...,None],3,-1),ih);img('c',col.clip(0,1),ic);bp.inputs['Distance'].default_value=1.
    mp.inputs['Location'].default_value=(.5,.5,0);mp.inputs['Scale'].default_value=(1/A,1/Ay,1)
    for ps in passes:
        for o in [o for o in bpy.data.objects if o.type=='LIGHT']: bpy.data.objects.remove(o)
        if ps=='A': area('k',(-36,15,11),13,60000,(1,.80,.60));bg.inputs[1].default_value=0
        else: area('r',(30,18,4),18,26000,(.42,.62,1.));area('f',(8,-30,30),24,9000,(1,.6,.42));bg.inputs[1].default_value=.35
        sc.render.filepath=out+ps+'.exr';t=time.time();bpy.ops.render.render(write_still=True);print(out,ps,'W',W,round(time.time()-t,1),'s',flush=True)
if __name__=='__main__':
    WS=[40/1.7**i for i in range(14)]
    if sys.argv[1]=='r':
        for i in map(int,sys.argv[3:]):
            bs.subsurface_method='BURLEY';bs.inputs['Subsurface Weight'].default_value=.5;bs.inputs['Subsurface Scale'].default_value=min(.12,.09*WS[i]);cy.max_bounces=4;plate(WS[i],f'plates/p{i:02d}',1920,int(sys.argv[2]))
    elif sys.argv[1]=='s':
        for i in map(int,sys.argv[3:]): plate(WS[i],f'plates/p{i:02d}',1920,int(sys.argv[2]))
    elif sys.argv[1]=='t':
        for i in map(int,sys.argv[2:]): plate(WS[i],f'plates/t{i:02d}',960,16)
    else:
        for i in range(14): plate(WS[i],f'plates/p{i:02d}',1920,int(sys.argv[2]))
