# skin the CC/MIT WebXR hand, orient: x right, y up the fingers, z toward camera; units cm
import json,struct,numpy as np,trimesh
b=open('hand.glb','rb').read();n=struct.unpack('<I',b[12:16])[0];J=json.loads(b[20:20+n]);B=b[20+n+8:]
CT={5126:'<f4',5123:'<u2',5125:'<u4',5121:'u1'};NC=dict(SCALAR=1,VEC2=2,VEC3=3,VEC4=4,MAT4=16)
def acc(i):
    a=J['accessors'][i];v=J['bufferViews'][a['bufferView']];o=v.get('byteOffset',0)+a.get('byteOffset',0);c=NC[a['type']];d=np.dtype(CT[a['componentType']]);st=v.get('byteStride',0)
    if st and st!=c*d.itemsize: return np.stack([np.frombuffer(B,d,c,o+k*st) for k in range(a['count'])])
    return np.frombuffer(B,d,a['count']*c,o).reshape(-1,c)
N=J['nodes'];par={c:i for i,q in enumerate(N) for c in q.get('children',[])}
def loc(q):
    if 'matrix' in q: return np.array(q['matrix'],float).reshape(4,4).T
    M=np.eye(4);x,y,z,w=q.get('rotation',[0,0,0,1]);R=np.array([[1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],[2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],[2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)]])
    M[:3,:3]=R*np.array(q.get('scale',[1,1,1]));M[:3,3]=q.get('translation',[0,0,0]);return M
def glob(i): return (glob(par[i]) if i in par else np.eye(4))@loc(N[i])
sk=J['skins'][0];ibm=acc(sk['inverseBindMatrices']).reshape(-1,4,4).transpose(0,2,1).astype(float);G=np.array([glob(j) for j in sk['joints']])
mi=[q for q in N if 'skin' in q][0]['mesh'];p=J['meshes'][mi]['primitives'][0];A=p['attributes'];V=acc(A['POSITION']).astype(float);W=acc(A['WEIGHTS_0']).astype(float);I=acc(A['JOINTS_0']);F=acc(p['indices']).reshape(-1,3)
M=np.einsum('jab,jbc->jac',G,ibm);W/=W.sum(1,keepdims=True)
P=np.einsum('vk,vkab,vb->va',W,M[I],np.c_[V,np.ones(len(V))])[:,:3]
f=lambda v:np.stack([(-v[...,2]+.012),v[...,0]-.022,v[...,1]],-1)*100
P=f(P);jp=f(G[:,:3,3]);names=[N[j]['name'] for j in sk['joints']]
m=trimesh.Trimesh(P,F,process=False);m.merge_vertices(merge_tex=True,merge_norm=True,digits_vertex=3)
v,fc=m.vertices,m.faces
for _ in range(3): v,fc=trimesh.remesh.subdivide_loop(v,fc,1)
m=trimesh.Trimesh(v,fc,process=False);m.fix_normals()
print(len(v),v.min(0),v.max(0))
for a,b in zip(names,jp):print(a,b.round(2))
np.savez('cache/hand.npz',v=np.array(m.vertices),f=np.array(m.faces),n=np.array(m.vertex_normals),j=jp,names=names)
