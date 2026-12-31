# keyframed crane shot over the hall: every key saved with colour + depth, in-betweens are reprojected
import sys;sys.path.insert(0,__file__.rsplit('/',1)[0])
from hall import *
import json,os
def sm(a,b,x):u=min(max((x-a)/(b-a),0),1);return u*u*u*(u*(6*u-15)+10)
def path(t):
    k=sm(3.6,11.5,t);d=t*.03
    return (1.3-1.5*k+.05*t*(1-k),-4.4-8*k+.10*min(t,5)+d*k,2.05+20*k**1.35),(.1+0*k,.2+50*k,.5-.5*k)
c.samples=SMP;c.max_bounces=4;c.transmission_bounces=2;c.adaptive_threshold=.05;sc.render.use_persistent_data=True
sc.render.resolution_x=1920;sc.render.resolution_y=1080;sc.view_layers[0].use_pass_z=True
# haze toward the far end
cam=camera(*path(0),40)
def cost(a,b):
    pa,pb=np.array(path(a)[0]),np.array(path(b)[0]);qa,qb=np.array(path(a)[1]),np.array(path(b)[1])
    return np.linalg.norm(pb-pa)/max(4.5,.45*np.linalg.norm(pa-qa))
KT=[0.]
while KT[-1]<14.6:
    t=KT[-1];u=t+.02
    while u<14.6 and cost(t,u)<.10 and u-t<2.5:u+=.02
    KT.append(round(min(u,14.6),3))
json.dump(KT,open('a/hall_t.json','w'));print('NK',len(KT),KT)
KT+=[1.2,3.75,4.45] # extra keys near the start
if 'dry' in A:sys.exit()
sc.render.image_settings.media_type='MULTI_LAYER_IMAGE';sc.render.image_settings.file_format='OPEN_EXR_MULTILAYER';sc.render.image_settings.color_depth='32'
import OpenEXR
def rd(fn):
    P={p.name():p for p in OpenEXR.File(fn).parts};g=lambda n,c:next(iter(P[n].channels.values())).pixels
    c=g('ViewLayer.Combined',0);z=g('ViewLayer.Depth',0);return np.maximum(np.nan_to_num(c[...,:3]),0),(z if z.ndim==2 else z[...,0])
if 'q' in A:sc.render.resolution_percentage=int(100*Q)
import numpy as np
ONLY=eval('range('+A['keys']+')') if 'keys' in A else range(len(KT))
for i in ONLY:
    if os.path.exists(f'a/hall_{i:02d}.npz'):continue
    p,q=path(KT[i]);cam.location=p;cam.rotation_euler=(V(q)-V(p)).to_track_quat('-Z','Y').to_euler();t0=time.time()
    sc.render.filepath=f'{os.getcwd()}/bl/t/hall_{i:02d}.exr';bpy.ops.render.render(write_still=True)
    a,z=rd(sc.render.filepath);z=np.minimum(z,4000)
    bpy.context.view_layer.update();np.savez(f'a/hall_{i:02d}.npz',c=a.astype('f2'),z=(1/z).astype('f4'),M=np.array(cam.matrix_world),f=1920*40/36);print('KEY',i,a.shape,z.min(),z.max(),round(time.time()-t0,1),flush=True)
