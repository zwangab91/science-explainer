from lib import *
R=np.random.default_rng(2)
wall=mat('wall',(.36,.33,.30),.95,bump=(26,.25,8));wood=mat('wood',(.3,.2,.12),.45,bump=(18,.25,6),noise=(5,(.16,.09,.045),(.30,.18,.09),(1,9,9)),coat=.2);woodv=mat('woodv',(.3,.2,.12),.45,bump=(18,.25,6),noise=(5,(.16,.09,.045),(.30,.18,.09),(9,9,1)),coat=.2)
# window opening 1.6 x 1.6 centred at (0,0,1.7) ; wall plane y=0, camera at -y
S=.8;zc=1.7
for x0,x1,z0,z1 in((-5,-S,-.2,4),(S,6,-.2,4),(-S,S,-.2,zc-S),(-S,S,zc+S,4)):cube(((x0+x1)/2,.12,(z0+z1)/2),(x1-x0,.24,z1-z0),wall)
fw=.075
for s in(-1,1):
    cube((s*(S-fw/2+.02),.10,zc),(fw,.13,2*S),woodv,bv=.008);cube((0,.10,zc+s*(S-fw/2+.02)),(2*S,.136,fw+.002),wood,bv=.008)
    cube((s*(S+.05),-.012,zc),(.11,.03,2*S+.2),woodv,bv=.006)
cube((0,-.018,zc+S+.065),(2*S+.32,.042,.13),wood,bv=.006)
cube((0,-.09,zc-S-.02),(2*S+.36,.30,.045),wood,bv=.012)
# sill things: potted plant, mug, two books
pot=mat('pot',(.42,.16,.07),.8);soil=mat('soil',(.03,.02,.012),1);zs=zc-S+.003
lathe([(0,0),(.055,0),(.075,.11),(.083,.11),(.083,.135),(.072,.135),(.068,.115),(0,.115)],(-.58,-.10,zs),pot);cyl((-.58,-.10,zs+.112),.066,.01,soil)
lf=mat('lf',(.05,.14,.03),.4)
for i in range(26):
    q=R.uniform(0,6.28);L=R.uniform(.12,.27);up=R.uniform(.5,1.3);pts=[];w=[]
    v=[];f=[]
    for k in range(9):
        u=k/8;r=L*u*.75;z=L*up*u-.28*L*u*u*2.0;ww=.017*math.sin(math.pi*min(1,u*.9+.08))
        c=np.array([r*math.cos(q),r*math.sin(q),z]);t=np.array([-math.sin(q),math.cos(q),0]);v+=[tuple(c-t*ww),tuple(c+(0,0,-.003)),tuple(c+t*ww)]
        if k:f+=[(3*k-3,3*k-2,3*k+1,3*k),(3*k-2,3*k-1,3*k+2,3*k+1)]
    o=mesh('l',v,f,lf);o.location=(-.58,-.10,zs+.11)
cer=mat('cer',(.62,.64,.62),.25,coat=.5)
lathe([(0,.0),(.034,0),(.040,.006),(.041,.09),(.038,.092),(.036,.09),(.035,.012),(0,.01)],(.60,-.12,zs),cer);tube([(.638+.028*math.sin(a),-.12,zs+.047-.028*math.cos(a)) for a in np.linspace(.2,2.94,14)],.0055,cer)
for i,(w_,cl) in enumerate(((.20,(.05,.10,.17)),(.185,(.30,.06,.04)))):
    z=zs+.018+i*.034;cube((.40,-.12,z),(w_,.14,.032),mat(f'bk{i}',cl,.6),(0,0,.12-.2*i),.003);cube((.402,-.122,z),(w_-.004,.143,.024),mat(f'pg{i}',(.6,.55,.45),.9),(0,0,.12-.2*i))
# curtain left and right folds
cu=mat('cur',(.26,.27,.33),.95);n=160
for s in(-1,1):
    v=[];f=[];
    for j in range(30):
        for i in range(n):
            u=i/(n-1);z=zc-S-.75+j/29*(2*S+1.0);x=s*(S+.10+u*.42*(1-.10*math.sin(j/29*3)));v.append((x,-.10-.035*math.sin(u*34+s)*(1-.25*j/29)-.012*math.sin(u*71+j*.1),z))
    for j in range(29):
        for i in range(n-1):q=j*n+i;f.append((q,q+1,q+n+1,q+n))
    mesh('c',v,f,cu)
rod=mat('rod',(.05,.045,.04),.4,1);cyl((0,-.10,zc+S+.26),.012,2.9,rod,rot=(0,math.pi/2,0))
cube((0,-4,-.22),(12,9,.04),wood)
cm=camera((.75,-3.55,1.72),(.75,0,1.72),31)
P=A.get('pass','win')
if P=='win':
    bg((0,0,0),0);pl=mat('pl',(0,0,0),1,em=(1,1,1),es=1);cube((0,.30,zc),(1.7,.01,1.7),pl);bg((.0,.0,.0),0)
else:
    pl=mat('pl',(0,0,0),1);pl.node_tree.nodes['Principled BSDF'].inputs['Specular IOR Level'].default_value=0;cube((0,.30,zc),(1.7,.01,1.7),pl);light('AREA',(2.9,-2.4,2.6),22,(1,.62,.32),.5,to=(.2,0,1.2));bg((.12,.16,.28),.12)
print('CORN',[proj((x,.10,z)) for x,z in((-S+fw,zc+S-fw),(S-fw,zc-S+fw))]);render('win_'+P)
