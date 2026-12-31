from lib import *
import numpy as np
reg=mat('reg',r=1,noise=(1.7,(.105,.1,.093),(.17,.163,.152),(1,1,1)),bump=(60,.7,10));al=mat('al',(.72,.73,.75),.35,1);wh=mat('wh',(.75,.74,.7),.6);gold=mat('au',(.9,.6,.2),.3,1,bump=(30,.6,4))
sil=mat('qz',(.93,.96,1),.03,0,1,1.46);back=mat('bk',(.75,.8,.88),.3,1);dark=mat('dk',(.03,.03,.035),.5)
rg=np.random.default_rng(5);n=560;S=11
xs=np.linspace(-S,S,n);ys=np.linspace(-5,60,n+200);X,Y=np.meshgrid(xs,ys);Xw=X*(1+np.maximum(Y,0)*.06)
Z=np.zeros_like(X)
for k in range(1500):
    r=min(.05*(rg.random()**-.55),3.2);x=rg.uniform(-26,26);y=rg.uniform(-5,58)
    if math.hypot(x,y)<r+1.0:continue
    d=np.hypot(Xw-x,Y-y)/r;Z+=r*0.26*np.where(d<1,(d*d-1)*1.0+.25,.25*np.exp(-(d-1)*3.2))*(d<4)
for f,a in((.35,.10),(.9,.035),(2.6,.012),(7,.005)):
    for j in range(5):
        t=rg.random()*6.3;Z+=a*.5*np.sin(f*(Xw*math.cos(t)+Y*math.sin(t))+rg.random()*6)
Z-=np.interp(np.hypot(Xw,Y),[0,1],[1,1])*0
v=np.stack([Xw,Y,Z],-1).reshape(-1,3).tolist();w=n;h=n+200
f=[(j*w+i,j*w+i+1,(j+1)*w+i+1,(j+1)*w+i) for j in range(h-1) for i in range(w-1)];mesh('g',v,f,reg)
rock=mat('rk',(.16,.155,.145),.95,bump=(20,.8,8))
for k in range(420):
    x,y=rg.uniform(-7,7),rg.uniform(-3,16);r=.018*rg.random()**-.7;r=min(r,.35)
    if math.hypot(x,y)<.7:continue
    z=Z[np.abs(ys-y).argmin(),np.abs(xs-x/(1+max(y,0)*.06)).argmin()];o=sph((x,y,z+r*.2),r,rock,(1,.7+rg.random()*.5,.6),16);o.rotation_euler=(rg.random()*3,rg.random()*3,rg.random()*3)
    t=bpy.data.textures.new('t','CLOUDS');t.noise_scale=r*1.1+.02;m=o.modifiers.new('d','DISPLACE');m.texture=t;m.strength=r*.9
# tray, 46 cm, 10x10 corner cubes of 3.8 cm, tilted to face Earth
z0=Z[np.abs(ys).argmin(),np.abs(xs).argmin()]
E=bpy.data.objects.new('E',None);sc.collection.objects.link(E);T=[]
T.append(cube((0,0,0),(.46,.46,.035),al,bv=.004))
for i in range(10):
    for j in range(10):
        x,y=(i-4.5)*.0445,(j-4.5)*.0445
        T.append(lathe([(.019,.0176),(.0212,.0176),(.0212,.021),(.019,.021)],(x,y,0),al,n=32));T.append(cyl((x,y,.0178),.0188,.0012,back,v=32))
        # three facets of the corner cube seen through the glass
        for q in range(3):
            a=q*2*math.pi/3+.5*((i+j)%2);b=a+2*math.pi/3;T.append(mesh('f',[(x,y,.0125+.007),(x+.0178*math.cos(a),y+.0178*math.sin(a),.0215),(x+.0178*math.cos((a+b)/2),y+.0178*math.sin((a+b)/2),.0212),(x+.0178*math.cos(b),y+.0178*math.sin(b),.0215)],[(0,1,2),(0,2,3)],back,False))
        T.append(cyl((x,y,.0218),.0186,.0012,sil,v=32))
for o in T:o.parent=E
E.location=(0,0,z0+.27);E.rotation_euler=(math.radians(34),0,math.radians(-14))
cube((0,.05,z0+.02),(.62,.66,.03),al,(0,0,math.radians(-14)),.005)
bpy.context.view_layer.update();Mx=E.matrix_world
for sx,sy in((-1,1),(1,1),(-1,-1),(1,-1)):
    p=Mx@V((sx*.2,sy*.2,-.017));tube([p,(p.x*1.05,p.y+.05*sy,z0+.03)],.008,al)

sun=light('SUN',(6,-2.2,2.1),4.6,(1,.97,.92),.009,(0,0,0))
camera((-.62,-1.55,z0+.72),(.05,.25,z0+.33),30,8,(0,-.05,z0+.25))
nrm=(Mx.to_3x3()@V((0,0,1)));print('P',proj((0,0,z0+.27)),'n',nrm[:],[proj(Mx@V((a,b,.02))) for a,b in((-.23,-.23),(.23,-.23),(.23,.23),(-.23,.23))],flush=True)
bg((0,0,0),0);render('moon_sun')
sun.hide_render=True;c=Mx.translation+nrm*30;light('SUN',c,2.2,(1,.02,.015),.02,(0,0,z0+.27));render('moon_red')
