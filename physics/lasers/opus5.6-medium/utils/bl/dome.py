from lib import *
import numpy as np
rg=np.random.default_rng(8)
wh=mat('wh',(.72,.74,.76),.45,.1);con=mat('con',(.4,.4,.39),.85,bump=(3,.2,5));gr=mat('gr',r=1,noise=(.09,(.05,.055,.035),(.12,.10,.06),(1,1,1)),bump=(3,.6,8));tr=mat('tr',(.018,.035,.018),1);dk=mat('dk',(.01,.01,.012),.6);wn=mat('wn',(1,.7,.35),.5,em=(1,.62,.25),es=2.2);tel=mat('tel',(.5,.52,.55),.4,.6)
R=10.
n=260;xs=np.linspace(-170,170,n);ys=np.linspace(-60,420,n);X,Y=np.meshgrid(xs,ys)
def H(X,Y):
    r=np.hypot(X,Y);z=-np.maximum(r-26,0)**1.25*.16
    for f,a in((.016,9),(.034,4),(.08,1.6),(.2,.5)):
        for j in range(4):
            t=j*1.7+f*30;z=z+a*np.sin(f*(X*np.cos(t)+Y*np.sin(t))+j*2.1+f*90)*np.clip((r-22)/50,0,1)*.6
    return z
Z=H(X,Y);mesh('g',np.stack([X,Y,Z],-1).reshape(-1,3).tolist(),[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(n-1) for i in range(n-1)],gr)
for k,(d,h,c) in enumerate(((900,60,(.012,.018,.03)),(1700,130,(.02,.03,.048)))):
    M=mat('r%d'%k,c,1);m=300;v=[];x=np.linspace(-d*1.3,d*1.3,m);z=-150+h*.0+h*(1+.5*np.sin(x*.004+k)+.28*np.sin(x*.011+2*k)+.13*np.sin(x*.031)+.06*np.sin(x*.083))
    for a,b in zip(x,z):v+=[(a,d,-600),(a,d,b)]
    mesh('m',v,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(m-1)],M)
cyl((0,0,4),R,8,wh,v=128,bv=.1);cyl((0,0,8.1),R*1.03,.5,con,v=128,bv=.08)
for a in np.linspace(0,2*math.pi,25)[:-1]:cube((R*math.cos(a),R*math.sin(a),4),(.35,.5,7.6),wh,(0,0,a),.03)
# dome shell with slit facing camera-right
az=math.radians(-62);sw=1.75
def dome(r):
    v=[];f=[];na,ne=160,48;g={}
    for i in range(na):
        for j in range(ne+1):
            a=2*math.pi*i/na;e=math.pi/2*j/ne;v.append((r*math.cos(e)*math.cos(a),r*math.cos(e)*math.sin(a),r*math.sin(e)))
    for i in range(na):
        for j in range(ne):
            a=2*math.pi*(i+.5)/na;e=math.pi/2*(j+.5)/ne;x,y=r*math.cos(e)*math.cos(a-az),r*math.cos(e)*math.sin(a-az)
            if abs(y)<sw and x>-1.6 and r*math.sin(e)>1.2 and True:continue
            f.append((i*(ne+1)+j,((i+1)%na)*(ne+1)+j,((i+1)%na)*(ne+1)+j+1,i*(ne+1)+j+1))
    o=mesh('d',v,f,wh);o.location=(0,0,8.3);s=o.modifiers.new('s','SOLIDIFY');s.thickness=.25;return o
dome(R)
def rib(off,r):
    p=[]
    for k in range(50):
        e=.12+(math.pi-.25-.12)*k/49*.62;rr=math.sqrt(r*r-off*off);x=rr*math.cos(e);z=rr*math.sin(e);p.append((x*math.cos(az)-off*math.sin(az),x*math.sin(az)+off*math.cos(az),z+8.3))
    return p
for s in(-1,1):tube(rib(s*sw,R+.1),.22,wh)
el=math.radians(52);D=V((math.cos(el)*math.cos(az),math.cos(el)*math.sin(az),math.sin(el)));c=V((0,0,9.6))
o=cyl(c+D*3.2,1.35,7,tel);o.rotation_euler=D.to_track_quat('Z','Y').to_euler();o=cyl(c+D*6.72,1.25,.05,dk);o.rotation_euler=D.to_track_quat('Z','Y').to_euler()
cube((-13,-3,2),(9,7,4),wh,bv=.1);cube((-13,-3,4.2),(9.6,7.6,.3),con,bv=.05)
for i in range(3):cube((-15.6+i*2.6,-6.52,2.3),(1.1,.06,1.3),wn)
for k in range(230):
    a=rg.random()*6.28;r=rg.uniform(25,130);x,y=r*math.cos(a),r*math.sin(a)*1.1
    if y<-24 and abs(x)<34:continue
    z=float(H(np.array(x),np.array(y)));h=rg.uniform(3.5,8)
    for q in range(5):
        o=cyl((x,y,z+h*(.25+.17*q)),h*.24*(1-.17*q),h*.34,tr,v=11,r2=.02);o.rotation_euler[2]=rg.random()*6
        t=o.modifiers.new('d','DISPLACE');tx=bpy.data.textures.get('n') or bpy.data.textures.new('n','CLOUDS');tx.noise_scale=.5;t.texture=tx;t.strength=.5
camera((15,-58,2.2),(5.5,0,17.5),34)
moon=light('SUN',(30,-20,42),.55,(.72,.82,1),.009,(0,0,0));bg((.0035,.006,.013),1)
p0=c+D*6.8;print('P',proj(p0),proj(p0+D*1e6),proj(p0+D*30),D[:],flush=True)
render('dome_amb');moon.hide_render=True;bg((0,0,0),0);wn.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=0
for k in range(7):light('POINT',c+D*(8.5+k*5),260/(1+k*.4),(1,.03,.02),.6)
render('dome_red')
