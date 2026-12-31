import numpy as np,bpy,math
from scipy.ndimage import gaussian_filter
from scipy.spatial import cKDTree
r=np.random.default_rng(3)
# packing, touching spheres radius 1
P=r.normal(size=(230,3))*5
for k in range(3000):
    P*=1-.012*(1 if k<2200 else .3);T=cKDTree(P)
    for _ in range(3):
        ij=T.query_pairs(2.0,output_type='ndarray')
        if len(ij):
            d=P[ij[:,0]]-P[ij[:,1]];l=np.linalg.norm(d,axis=1,keepdims=True)+1e-9;s=np.clip(1.93-l,0,1)*.5*d/l;np.add.at(P,ij[:,0],s*.6);np.add.at(P,ij[:,1],-s*.6)
P-=P.mean(0);P=P[np.argsort(np.linalg.norm(P,axis=1))];np.save('a/pack.npy',P);print('pack',np.linalg.norm(P[196]),np.linalg.norm(P[55]),cKDTree(P).query(P,2)[0][:,1].min())
# noise
n=96;o=np.zeros((n,n,n,2),'f4')
for i in range(5):
    a=gaussian_filter(r.normal(size=(n,n,n)),n/10/2**i,mode='wrap');a/=a.std();o[...,0]+=a*.55**i;o[...,1]+=np.clip(1-abs(a)*1.1,-1,1)*.6**i
for c in range(2):
    q=o[...,c];s=np.argsort(np.argsort(q.ravel())).reshape(q.shape)/q.size;o[...,c]=s
np.save('a/noise.npy',o.astype('f2'))
# body
bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.fbx(filepath='a/avatar.fbx')
ar=bpy.data.objects['Bip01'];me=[x for x in bpy.data.objects if x.type=='MESH'][0]
bpy.context.view_layer.update()
from mathutils import Matrix
def rotw(b,ax,deg):
    pb=ar.pose.bones[b];M=ar.matrix_world@pb.matrix;h=M.translation.copy();R=Matrix.Translation(h)@Matrix.Rotation(math.radians(deg),4,ax)@Matrix.Translation(-h);pb.matrix=ar.matrix_world.inverted()@(R@M);bpy.context.view_layer.update()
print('axes',[ (b,(ar.matrix_world@ar.pose.bones[b].matrix).translation[:]) for b in('Bip01 Head','Bip01 L Hand','Bip01 R Hand','Bip01 L Toe0','Bip01 L Finger3','Bip01 L Finger31','Bip01 L Finger32')])
sg=1 if (ar.matrix_world@ar.pose.bones['Bip01 L Hand'].matrix).translation.x>0 else -1
rotw('Bip01 L UpperArm','Y',sg*22);rotw('Bip01 R UpperArm','Y',-sg*22)
dg=bpy.context.evaluated_depsgraph_get();ev=me.evaluated_get(dg);m=ev.to_mesh();m.calc_loop_triangles();MW=np.array(ev.matrix_world)
V=np.array([v.co for v in m.vertices])@MW[:3,:3].T+MW[:3,3];F=np.array([t.vertices for t in m.loop_triangles])
B={b:np.array((ar.matrix_world@ar.pose.bones['Bip01 '+b].matrix).translation) for b in('L Hand','L Finger3','L Finger31','L Finger32','Head','L Finger2')}
print(V.min(0),V.max(0),B);np.savez('a/body.npz',V=V,F=F,**{k.replace(' ','_'):v for k,v in B.items()})
