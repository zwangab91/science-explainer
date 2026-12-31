import sys;sys.path.insert(0,'bl');from lib import *;import time
W=int(sys.argv[1]);s=reset(W,W*9//16,int(sys.argv[2]));G=grains();M=sandmats();R=random.Random(5);from mathutils import noise
# units: 1 = 1 mm. grains ~0.4 mm across; layered beds
pts=[];d=.36
for lay in range(3):
    for i in range(-46,47):
        for j in range(-20,75):
            x=(i+.5*(j%2)+R.uniform(-.28,.28))*d;y=(j+R.uniform(-.28,.28))*d;h=1.0*noise.noise(Vector((x*.12,y*.12,0)))+.35*noise.noise(Vector((x*.4,y*.4,3)))
            if abs(x)<4+y*.55+3:pts.append((x,y,h-lay*.24+R.uniform(-.1,.12),R.uniform(.15,.27)))
print(len(pts));c=bpy.data.collections.new('g');s.collection.children.link(c);instance(c,G,M,pts)
sky(8,.12,-50);sun(13,-60,5.5,(1,.66,.38));C=cam(0,0,60,4);aim(C,(0,-7,3.2),(0,2,.2),7.6);C.data.dof.aperture_fstop=.12
s.render.filepath='/root/w/st/t1.jpg'
t=time.time();bpy.ops.render.render(write_still=True);print('T',time.time()-t);t=time.time();aim(C,(0.02,-7,3.2),(0,2,.2),7.6);bpy.ops.render.render(write_still=True);print('T2',time.time()-t)
