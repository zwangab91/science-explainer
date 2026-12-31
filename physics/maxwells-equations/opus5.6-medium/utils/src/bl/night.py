from lib import *
import json
n=json.load(open(BL+'/people/people.json'));p=A.get('p','4');N=n[int(p)]['n'];raw=np.fromfile(BL+f'/people/p{p}.bin','f4');k=N*3*33;P=raw[:k].reshape(33,N,3)[32].copy()/100;uv=raw[2*k:2*k+2*N].reshape(N,2)
P[:,1]-=P[:,1].min();H=P[:,1].max();print('H',H,'ext',P.min(0),P.max(0))
# tilt the head back about the neck
nk=H*.865;w=np.clip((P[:,1]-nk)/(H*.03),0,1);w=w*w*(3-2*w);a=-.42*w;y=P[:,1]-nk;z=P[:,2]-np.median(P[P[:,1]>nk][:,2]);P[:,1]=nk+y*np.cos(a)-z*np.sin(a);P[:,2]+=(y*np.sin(a)+z*np.cos(a)-z)
M=mat('per',r=.8,tex=BL+f'/people/p{p}.png')
v=[(float(q[0]),float(-q[2]),float(q[1])) for q in P];o=mesh('p',v,[(i,i+1,i+2) for i in range(0,N,3)],M,False);U=o.data.uv_layers.new()
for l in o.data.loops:U.data[l.index].uv=(float(uv[l.vertex_index][0]),float(uv[l.vertex_index][1]))
bpy.context.view_layer.objects.active=o;o.select_set(True);bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.mesh.remove_doubles(threshold=.0004);bpy.ops.object.mode_set(mode='OBJECT')
for q in o.data.polygons:q.use_smooth=True
o.rotation_euler=(0,0,math.pi+float(A.get('ry',.35)))
from mathutils import noise as MN
hz=lambda x,y:-.012*(x*x+y*y*.6)+.05*MN.noise(V((x*.6,y*.6,1.)))
nx=120;v=[];f=[]
for j in range(nx):
    for i in range(nx):x=-14+28*i/(nx-1);y=-9+24*j/(nx-1);v.append((x,y,hz(x,y)-hz(0,0)))
for j in range(nx-1):
    for i in range(nx-1):a=j*nx+i;f.append((a,a+1,a+nx+1,a+nx))
mesh('g',v,f,mat('soil',(.02,.03,.015),.9))
rng=np.random.default_rng(1);v=[];f=[];G=mat('grass',r=.7,noise=(.8,(.035,.07,.02),(.10,.14,.045),(1,1,1)))
nb=int(90000)
X=rng.normal(0,3.6,nb);Y=rng.uniform(-5.2,6,nb)
for x,y in zip(X,Y):
    z=hz(x,y)-hz(0,0);h=rng.uniform(.05,.19);t=rng.uniform(0,6.28);d=rng.normal(0,.05,2);wd=.004;b=len(v);c,s=math.cos(t)*wd,math.sin(t)*wd
    v+=[(x-c,y-s,z-.01),(x+c,y+s,z-.01),(x+c*.7+d[0]*.4,y+s*.7+d[1]*.4,z+h*.6),(x-c*.7+d[0]*.4,y-s*.7+d[1]*.4,z+h*.6),(x+d[0],y+d[1],z+h)];f+=[(b,b+1,b+2,b+3),(b+3,b+2,b+4)]
mesh('gr',v,f,G,False)
camera((0,-6.2,.62),(0,0,1.75),30,None);o.location=(-.55,0,hz(-.55,0)-hz(0,0)-.03)
light('AREA',(-6,8,7),700,(.45,.62,1),6,(0,0,1));light('AREA',(5,-6,5),50,(.5,.6,1),5,(0,0,1));bg((.05,.08,.16),.10)
sc.render.film_transparent=True
json.dump(dict(head=proj((-.55,0,1.62)),eye=proj((-.5,.1,1.68))),open(BL+'/../a/night.json','w'))
sc.render.filepath=BL+'/t/night.exr';sc.render.image_settings.color_mode='RGBA';bpy.ops.render.render(write_still=True)
im=bpy.data.images.load(sc.render.filepath);w,h=im.size;a=np.empty(w*h*4,np.float32);im.pixels.foreach_get(a);a=a.reshape(h,w,4)[::-1];np.save(BL+'/../a/night.npy',np.maximum(a,0).astype('f2'))
from PIL import Image
b=a[...,:3]*2+(1-a[...,3:])*np.array([.03,.05,.12]);Image.fromarray((np.clip(b,0,1)**(1/2.2)*255).astype('u1')).save(BL+'/log/night.jpg')
