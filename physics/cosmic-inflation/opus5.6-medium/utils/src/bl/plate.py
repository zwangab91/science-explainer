import sys;sys.path.insert(0,__file__.rsplit('/',1)[0])
W_=[a for a in sys.argv if a.startswith('do=')][0][3:]
if W_=='pot':
    from hall import *
else:
    from lib import *
import numpy as np,json
sc.render.image_settings.media_type='MULTI_LAYER_IMAGE';sc.render.image_settings.file_format='OPEN_EXR_MULTILAYER';sc.view_layers[0].use_pass_z=True
import OpenEXR
def go(name):
    fn=__import__('os').getcwd()+f'/bl/t/{name}.exr';sc.render.filepath=fn;bpy.ops.render.render(write_still=True)
    P={p.name():p for p in OpenEXR.File(fn).parts};g=lambda n:next(iter(P[n].channels.values())).pixels
    a=np.maximum(np.nan_to_num(g('ViewLayer.Combined')[...,:4]),0);z=np.squeeze(g('ViewLayer.Depth'));z=z if z.ndim==2 else z[...,0]
    bpy.context.view_layer.update();C=sc.camera;np.savez(f'a/{name}.npz',c=a.astype('f2'),z=(1/np.minimum(z,4000)).astype('f4'),M=np.array(C.matrix_world),f=sc.render.resolution_x*C.data.lens/36)
    from PIL import Image;b=a[...,:3];Image.fromarray((np.clip(b/max(np.percentile(b,99.5),1e-6),0,1)**(1/2.2)*255).astype('u1')).save(f'bl/log/{name}.jpg');print('DONE',name,np.percentile(b,99.5))
sc.render.resolution_x=int(2112*Q);sc.render.resolution_y=int(1188*Q);c.max_bounces=6;c.transmission_bounces=4
def cupset(s=1,n=128,tea_=None):
    por=mat('p2',(.86,.85,.82),.15,coat=.6);tea=tea_ or mat('t2',(.23,.055,.008),.06);gold=mat('g2',(.9,.55,.2),.22,1)
    cup=[(0,.10),(.20,.10),(.22,.0),(.25,.0),(.26,.09),(.36,.2),(.44,.42),(.475,.68),(.485,.70),(.47,.705),(.455,.69),(.42,.43),(.34,.23),(.22,.14),(0,.13)]
    sau=[(0,.02),(.3,.02),(.42,.03),(.72,.11),(.735,.125),(.72,.135),(.42,.06),(.30,.05),(0,.05)]
    lathe([(r,z+.045) for r,z in cup],(0,0,0),por,n=n);lathe(sau,(0,0,0),por,n=n);lathe([(.448,.6),(.44,.598),(0,.598)],(0,0,0),tea,n=n)
    tube([(.45+.21*math.sin(a),0,.42+.17*math.cos(a)) for a in np.linspace(.12,math.pi-.12,32)],.032,por);tube([(.478*math.cos(a),.478*math.sin(a),.748) for a in np.linspace(0,2*math.pi,97)[:-1]],.008,gold,True)
WOOD=dict(noise=(1.2,(.035,.015,.008),(.085,.038,.018),(.25,3,1)))
if W_=='pot':
    from mathutils import Matrix
    P0=(1.15,-1.5,0);prof=[(0,.06),(.62,.06),(.66,0),(.72,.0),(.76,.08),(1.02,.35),(1.16,.72),(1.12,1.1),(.86,1.42),(.56,1.56),(.54,1.62),(.58,1.64),(.56,1.69),(.36,1.82),(.12,1.88),(.09,1.93),(.15,2.0),(.16,2.08),(.09,2.15),(0,2.17)]
    # smooth the outline
    pr=np.array(prof);u=np.r_[0,np.cumsum(np.hypot(*np.diff(pr,axis=0).T))];uu=np.linspace(0,u[-1],160);pr=np.stack([np.interp(uu,u,pr[:,0]),np.interp(uu,u,pr[:,1])],1)
    for _ in range(6):pr[1:-1]=(pr[:-2]+2*pr[1:-1]+pr[2:])/4
    pr[0,0]=pr[-1,0]=0;lathe([tuple(q) for q in pr],P0,por,n=160)
    # spout (left) and handle (right)
    n=60;v=[];f=[];s=np.linspace(0,1,n);sx=-(.95+.98*s**.9);sz=.55+.12*s+1.02*s**2.2;rr=.30-.215*s**.6
    for i in range(n):
        dx,dz=np.gradient(sx)[i],np.gradient(sz)[i];L=math.hypot(dx,dz);nx,nz=-dz/L,dx/L
        for j in range(32):
            a=2*math.pi*j/32;v.append((P0[0]+sx[i]+nx*rr[i]*math.cos(a),P0[1]+rr[i]*.85*math.sin(a),sz[i]+nz*rr[i]*math.cos(a)))
    for i in range(n-1):
        for j in range(32):f.append((i*32+j,i*32+(j+1)%32,(i+1)*32+(j+1)%32,(i+1)*32+j))
    mesh('sp',v,f,por)
    tube([(P0[0]+1.02+.72*math.sin(a)**.8,P0[1],.88+.52*math.cos(a)) for a in np.linspace(.02,math.pi-.02,48)],.085,por)
    for r,z in((1.155,.80),(.575,1.645)):tube([(P0[0]+r*1.005*math.cos(a),P0[1]+r*1.005*math.sin(a),z) for a in np.linspace(0,2*math.pi,129)[:-1]],.012,gold,True)
    light('AREA',(-3.5,-4.5,4.5),170,(1,.78,.55),1.6,to=P0);light('AREA',(5,1.5,3),220,(.6,.75,1),1.2,to=P0)
    camera((-.9,-9.6,2.5),(-.35,0,.95),42);go('pot')
if W_=='milk':
    bg((.05,.06,.08),1);tm=mat('tm',(.02,.02,.02),.05);cupset(1,160,tm);cube((0,0,-.05),(40,40,.1),mat('tab',(.05,.022,.011),.3,**WOOD))
    light('AREA',(-3,2.5,4),190,(1,.8,.58),1.6,to=(0,0,0));light('AREA',(3.5,-1,3),50,(.55,.7,1),2,to=(0,0,0));camera((0,-1.35,3.3),(0,0,.45),50);go('milk')
if W_=='orange':
    bg((.02,.028,.045),1);cube((0,0,-.05),(60,60,.1),mat('tab',(.05,.022,.011),.24,**WOOD))
    ora=mat('or',(.85,.23,.012),.33,bump=(34,.35,3));ora.node_tree.nodes['Principled BSDF'].inputs['Subsurface Weight'].default_value=.12;ora.node_tree.nodes['Principled BSDF'].inputs['Subsurface Scale'].default_value=.03
    sph((.62,0,.345),.35,ora,(1,1,.96),160);cyl((.60,-.02,.682),.028,.02,mat('st',(.12,.16,.04),.7),rot=(.1,.05,0),bv=.004)
    # the ball stands for the whole visible universe: light only, its look is added later
    G=mat('gl',(0,0,0),.6,em=(1,.55,.22),es=5.5);sph((-.62,-.05,.345),.345,G,seg=128)
    light('AREA',(2.9,-2.4,2.6),210,(1,.86,.7),1.1,to=(.5,0,.3));light('AREA',(2.2,2.6,1.9),70,(.5,.68,1),.8,to=(.6,0,.3));camera((.0,-4.3,1.15),(0,0,.36),62);go('orange');print('PROJ',proj((-.62,-.05,.345)))
if W_=='tel':
    sc.render.film_transparent=True;bg((.010,.016,.034),1)
    snow=mat('snow',(.78,.82,.9),.75,bump=(1.2,.9,8));N=220;xs=np.linspace(-90,90,N);ys=np.concatenate([np.linspace(-14,40,150),np.linspace(42,900,70)]);r=np.random.default_rng(2)
    H=lambda x,y:.10*np.sin(x*.7+1.3*np.sin(y*.21))*np.sin(y*.33+.5*x*.2)+.05*np.sin(x*1.9+y*.6)
    mesh('sn',[(x*(1+max(y,0)/40),y,float(H(x,y))*math.exp(-max(y,0)/80)) for y in ys for x in xs],[(i*N+j,i*N+j+1,(i+1)*N+j+1,(i+1)*N+j) for i in range(len(ys)-1) for j in range(N-1)],snow)
    wall=mat('wall',(.10,.12,.15),.6);met=mat('met',(.55,.58,.62),.38,.85);win=mat('win',(0,0,0),.5,em=(1,.62,.28),es=9)
    cube((3.0,14,2.3),(13,7,2.8),wall,bv=.08);cube((3.0,14,3.78),(13.4,7.4,.18),met,bv=.05)
    for x in(-2.6,.2,3,5.8,8.6):cyl((x,11.6,.4),.16,1.6,met);cyl((x,16.2,.4),.16,1.6,met)
    for x in(-1.8,-.4,6.2,7.6):cube((x,10.47,2.4),(.7,.06,.6),win)
    cube((2.8,10.47,2.0),(1.0,.08,1.9),met);
    for k in range(5):cube((2.8,10.0-.38*k,.9-.2*k),(1.4,.38,.08),met)
    # flared ground shield with the telescope inside
    v=[];f=[];M=48
    for ri,zi in((2.2,3.87),(4.3,6.9)):
        for j in range(M):a=2*math.pi*j/M;v.append((1.6+ri*math.cos(a),14+ri*math.sin(a),zi))
    for j in range(M):f.append((j,(j+1)%M,M+(j+1)%M,M+j))
    sh=mesh('sh',v,f,met,False);sm=sh.modifiers.new('s','SOLIDIFY');sm.thickness=.06
    for j in range(0,M,4):a=2*math.pi*j/M;tube([(1.6+2.25*math.cos(a),14+2.25*math.sin(a),3.87),(1.6+4.36*math.cos(a),14+4.36*math.sin(a),6.9)],.05,wall)
    cyl((1.3,13.8,6.5),.75,2.2,mat('tb',(.75,.76,.78),.4,.3),rot=(-.35,-.45,0),bv=.05)
    tube([(1.6+4.33*math.cos(a),14+4.33*math.sin(a),6.92) for a in np.linspace(0,2*math.pi,97)[:-1]],.06,met,True)
    light('SUN',(0,0,50),.35,(.62,.76,1),.02,to=(40,60,20));light('POINT',(2.8,9.3,2.6),60,(1,.6,.3),.1);light('AREA',(1.6,14,4.2),45,(1,.35,.2),2.5,to=(1.6,14,9))
    camera((-4.6,-10,1.55),(.4,14,5.2),30);go('tel')
