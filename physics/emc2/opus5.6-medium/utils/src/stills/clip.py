import os,sys
s=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'tea.py')).read()
i=s.index('# balance'); j=s.index('def light(')
k=s.index('cam(*SH[SHOT])')
head=s[:i]; mid=s[j:k].replace("for s in(-1,1):\n    o=light((s*2.7","for s in():\n    o=light((s*2.7")
mid=mid.replace("random.uniform(1.2,9)","random.uniform(.2,5)").replace("random.uniform(-13,13)","random.uniform(-9,9)")
tail='''
steel,_=mat('steel',(.78,.80,.84),.16,1)
pts=[(-1.05,.30),(1.0,.30),(1.22,.24),(1.30,0),(1.22,-.24),(1.0,-.30),(-.95,-.30),(-1.10,-.24),(-1.16,-.04),(-1.10,.13),(-.95,.18),(.78,.18),(.92,.13),(.98,-.02),(.92,-.15),(.78,-.19),(-.55,-.19)]
pts=[(-1.05,.32),(.95,.32),(1.25,.20),(1.33,-.02),(1.22,-.25),(.95,-.34),(-1.1,-.34),(-1.37,-.24),(-1.45,-.05),(-1.36,.14),(-1.12,.20),(.72,.20),(.93,.12),(.99,-.02),(.92,-.15),(.72,-.21),(-.75,-.21)]
c=bpy.data.curves.new('c','CURVE'); c.dimensions='3D'; c.bevel_depth=.042; c.bevel_resolution=8; c.resolution_u=24; c.use_fill_caps=True
sp=c.splines.new('NURBS'); 
P=[]
for a,b in zip(pts,pts[1:]):
    n=max(1,int(math.hypot(b[0]-a[0],b[1]-a[1])/.3)); P+=[(a[0]+(b[0]-a[0])*q/n,a[1]+(b[1]-a[1])*q/n) for q in range(n)]
P.append(pts[-1]); sp.points.add(len(P)-1); sp.order_u=4; sp.use_endpoint_u=True
for q,(x,y) in zip(sp.points,P): q.co=(x,y,.045,1)
o=bpy.data.objects.new('clip',c); sc.collection.objects.link(o); c.materials.append(steel); o.rotation_euler=(0,0,math.radians(24)); o.scale=(1.25,1.25,1.25)
cam((.2,-7.4,4.0),(0,.0,.2),62,.11,8.2)
r.filepath=os.path.abspath(OUT+'.jpg'); bpy.ops.render.render(write_still=True); print('R clip')
'''
exec(compile(head+mid+tail,'clip','exec'))
