from bl import *
# 1 unit = 10 cm. paper sheet A4-ish 2.1 x 2.97, centred at origin, z=.01
shot=arg('shot','wide')
wd=wood('d',(.035,.014,.007),(.15,.066,.030),(.4,5,1),(.18,.40),1.5,.06); box((0,2,-.25),(30,14,.5),wd,.02)
pm,pb=mat('p',(.80,.74,.62),.85); ramp(pm,pb,(1,1,1),1.7,10,(.70,.62,.48),(.86,.80,.68),.3,.7,0,None,.12)
def sheet(loc,rot,dim=(2.5,3.2),curl=.03,seed=0):
    n=40;vs=[];fs=[]
    for i in range(n+1):
        for j in range(n+1):
            x=(i/n-.5);y=(j/n-.5); z=curl*(abs(2*x)**4*.6+abs(2*y)**4*.8)*(.5+.5*noise.noise(Vector((x*2+seed,y*2,seed))))+.004*noise.noise(Vector((x*5,y*5,seed)))
            vs.append((x*dim[0],y*dim[1],z))
    for i in range(n):
        for j in range(n): a=i*(n+1)+j; fs.append((a,a+n+1,a+n+2,a+1))
    me=bpy.data.meshes.new('s'); me.from_pydata(vs,[],fs); o=link(me,pm); o.location=loc; o.rotation_euler=(0,0,rot); return o
sheet((-1.9,1.1,.006),.35,seed=3); sheet((2.3,1.0,.008),-.42,seed=5); sheet((-.55,1.0,.02),.10,seed=8)
sheet((0,0,.045),0,(3.9,2.7),.02)
blk=mat('bk',(.012,.012,.014),.12,coat=1)[0]; gold=mat('g',(.9,.62,.25),.2,1)[0]; nib=mat('n',(.8,.72,.5),.18,1)[0]
def pen(a,ang,tilt=.0):
    a=Vector(a); d=Vector((math.cos(ang),math.sin(ang),0)); 
    rod(a+d*.28,a+d*1.15,.062,blk); rod(a+d*1.15,a+d*1.19,.066,gold); rod(a+d*.24,a+d*.29,.056,gold); rod(a+d*.10,a+d*.25,.045,blk)
    bpy.ops.mesh.primitive_cone_add(radius1=.038,radius2=.004,depth=.18,location=a+d*.03); o=bpy.context.object; o.rotation_mode='QUATERNION'; o.rotation_quaternion=(-d).to_track_quat('Z','Y'); o.data.materials.append(nib)
if shot=='wide': pen((1.05,-.95,.12),.55)
else: pen((1.42,-1.02,.12),.5)
gl=mat('gl',(1,1,1),0,0,1,1.45)[0]; ink=mat('ik',(.004,.006,.02),.05,coat=1)[0]
# ink bottle
bx,by=2.45,1.55; box((bx,by,.32),(.62,.62,.62),gl,.08); box((bx,by,.24),(.5,.5,.38),ink,.05); lathe([(0,.62),(.2,.62),(.2,.80),(0,.80)],gl,(bx,by,0),48)
# books
for i,(c,w,h) in enumerate((((.16,.03,.025),2.3,.34),((.03,.08,.06),2.1,.28),((.10,.07,.03),1.9,.30))):
    m=mat('b%d'%i,c,.6)[0]; z=.0+sum((.34,.28,.30)[:i])+h/2; box((-3.4,3.1,z),(w,1.5,h),m,.03,(0,0,.12*i)); box((-3.36,3.06,z),(w-.03,1.47,h-.08),pm,.0,(0,0,.12*i))
# lamp: brass stem, green shade
bs=mat('br',(.80,.52,.20),.22,1)[0]; gs,_=mat('gs',(.02,.22,.10),.08,0,.55,1.5,(.02,.35,.12),.35)
lx,ly=.9,3.4; lathe([(0,0),(.62,0),(.62,.08),(.25,.18),(.07,.3),(.07,2.5),(0,2.5)],bs,(lx,ly,0)); 
sh=lathe([(.10,.42),(.35,.40),(.62,.22),(.74,0),(.71,0),(.60,.19),(.34,.36),(.10,.38)],gs,(lx,ly,2.05)); sh.scale=(1.7,.95,1)
bulb=mat('bu',(1,1,1),1,em=(1,.72,.38),es=60)[0]; ball((lx,ly,2.16),.15,bulb)
wall=mat('w',(.05,.035,.028),.8)[0]; box((0,8.5,4),(40,.3,20),wall,0)
light((lx,ly-.1,2.05),(0,0,0),.9,150,(1,.70,.38)); light((-6,-3,6),(0,0,0),3,260,(.45,.60,1),4); light((1.6,1.6,3.2),(0,0,0),.8,70,(1,.76,.48))
random.seed(1)
for i in range(16):
    c=random.choice([(.14,.03,.02),(.03,.06,.05),(.12,.08,.03),(.04,.03,.06)]); h=random.uniform(1.5,2.2); box((-5+i*.55,7.7,h/2+1.2),(.42,1.2,h),mat('q%d'%i,c,.6)[0],.03)
box((0,7.6,1.1),(20,1.6,.18),wd,.02)
world((.3,.4,.7),.05)
if shot=='wide': c=cam((-1.5,-3.7,2.6),(.35,.95,.45),34,4.6,.5)
else: c=cam((0,-1.55,3.6),(0,.02,0),36,3.9,1.2)
S=[(-1.75,1.15,.055),(1.75,1.15,.055),(1.75,-1.15,.055),(-1.75,-1.15,.055)]
json.dump([proj(c,p)[:2] for p in S],open(f'plates/desk_{shot}.json','w')); render(f'hi/desk_{shot}.exr')
