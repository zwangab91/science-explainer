# metres. A home kitchen at night with a smoke alarm on the ceiling; separate light passes.
from lib import *
import math as M
cab=mat('cab',(.16,.24,.26),.5,coat=.2);top=mat('top',r=.3,noise=(5,(.30,.18,.09),(.45,.29,.16),(1,8,8)),coat=.3);tile=mat('tile',(.72,.73,.70),.18,coat=.5);gr=mat('gr',(.35,.35,.34),.9);wal=mat('wal',(.62,.58,.52),.9,bump=(30,.08,4));cei=mat('cei',(.74,.73,.70),.95,bump=(60,.1,3))
st=mat('st',(.55,.55,.57),.3,1);blk=mat('blk',(.02,.02,.022),.35,coat=.3);pan=mat('pan',(.035,.035,.04),.42,.4);brs=mat('brs',(.8,.58,.28),.3,1);alp=mat('alp',(.82,.82,.80),.45);fl=mat('fl',(.2,.13,.08),.5);egg=mat('egg',(.9,.88,.82),.35,coat=.5);yk=mat('yk',(.95,.5,.05),.25,coat=.6);wh=mat('wh',(.8,.79,.75),.3,coat=.4);gn=mat('gn',(.08,.2,.07),.5)
LED=mat('led',(.5,.02,.02),.3,em=(1,.05,.03),es=0)
cube((0,0,-.05),(7,6,.1),fl);cube((0,2.05,1.3),(7,.1,2.8),wal);cube((0,0,2.65),(7,6,.1),cei);cube((3.0,0,1.3),(.1,6,2.8),wal);cube((-3.2,0,1.3),(.1,6,2.8),wal)
cube((0,1.70,.44),(5.9,.6,.88),cab)
for i in range(9):
    x=-2.6+i*.62;cube((x,1.39,.45),(.58,.02,.78),cab,bv=.006);cube((x+.22,1.365,.72),(.014,.02,.14),brs,bv=.004)
cube((0,1.68,.90),(5.95,.68,.045),top,bv=.006)
# tiles
cube((0,1.995,1.27),(5.9,.01,.70),gr)
for j in range(7):
    for i in range(30):
        x=-2.95+i*.202+(.101 if j%2 else 0)
        if x<2.9:cube((x,1.985,.975+j*.10),(.194,.02,.092),tile,bv=.004)
# shelf with jars
cube((.95,1.88,1.78),(1.7,.24,.035),top,bv=.004)
random.seed(4)
for i in range(8):
    x=.25+i*.2;h=.12+.1*random.random();cyl((x,1.88,1.80+h/2),.045+.02*random.random(),h,[wh,brs,cab,egg][i%4],bv=.008)
# hob and pan
cube((-.75,1.66,.927),(.78,.52,.012),blk,bv=.004)
for x,y in((-.95,1.54),(-.55,1.54),(-.95,1.80),(-.55,1.80)):lathe([(.07,.0),(.085,.004),(.09,.0)],(x,y,.934),st)
pc=(-.62,1.56);lathe([(.0,.0),(.115,.0),(.150,.050),(.153,.050),(.119,-.004),(.0,-.004)],(*pc,.942),pan);tube([(pc[0]-.10,pc[1]-.10,.985),(pc[0]-.18,pc[1]-.20,1.01),(pc[0]-.27,pc[1]-.30,1.02)],.011,blk)
if A.get('w')!='fire':
    v=[(0,0,.948)];n=40
    for k in range(n):
        a=k/n*2*M.pi;r=.082+.014*M.sin(3*a+1)+.008*M.sin(5*a);v.append((r*M.cos(a),r*M.sin(a),.9465))
    o=mesh('e',v,[(0,1+k,1+(k+1)%n) for k in range(n)],egg);o.location=(*pc,0);sph((pc[0]+.01,pc[1],.950),.026,yk,(1,1,.55))
# kettle, board, plant
lathe([(.0,.0),(.10,.0),(.115,.03),(.10,.16),(.05,.20),(.0,.205)],(-.05,1.74,.925),st);sph((-.05,1.74,1.145),.018,blk);tube([(-.05+.09*M.cos(a),1.74,1.08+.11*M.sin(a)) for a in np.linspace(.2,2.94,20)],.009,blk)
cube((.62,1.90,1.10),(.32,.025,.36),top,(-.16,0,0),.01);lathe([(.0,.0),(.07,.0),(.09,.12),(.08,.12),(.0,.1)],(1.25,1.72,.925),wh)
for i in range(40):
    a=random.random()*6.28;t=random.random();sph((1.25+.10*t*M.cos(a),1.72+.10*t*M.sin(a),1.07+.12*random.random()),.028,gn,(1,1,.35),12)
# the alarm
A0=(.55,.95,2.6)
def alarm(p):
    lathe([(.0,.0),(.068,.0),(.068,-.010),(.066,-.014),(.062,-.015),(.060,-.018),(.060,-.028),(.054,-.036),(.030,-.040),(.0,-.040)],p,alp)
    for k in range(36):
        a=k/36*2*M.pi;cube((p[0]+.0605*M.cos(a),p[1]+.0605*M.sin(a),p[2]-.0225),(.004,.0045,.008),blk,(0,0,a))
    lathe([(.0,-.0445),(.013,-.0445),(.015,-.043),(.015,-.039)],p,alp);sph((p[0]-.030,p[1]-.020,p[2]-.0385),.0034,LED,seg=24)
alarm(A0)
cw=((-.25,-1.75,1.32),(.02,1.3,1.66),24)
passes=A.get('w','wide')
def lamps():
    return [light('AREA',(-.3,1.45,2.35),16,(1,.72,.42),.5,(-.4,1.6,.9)),light('AREA',(.95,1.70,1.74),5,(1,.70,.40),1.4,(.95,1.7,.9),sy=.05),light('AREA',(0,-2.6,2.2),14,(.45,.60,1),3,(0,1.5,1.2))]
if passes in('wide','fire'):
    camera(cw[0],cw[1],cw[2],5.6,(-.3,1.6,1.1));print('wide pan',proj((*pc,.95)),'pan edge',proj((pc[0]+.15,pc[1],.99)),'alarm',proj((A0[0]-.03,A0[1]-.02,A0[2]-.04)),flush=True)
    if passes=='wide':lamps();bg((.02,.025,.035),1);render('kit_amb')
    else:
        light('POINT',(pc[0],pc[1]-.03,1.25),55,(1,.36,.08),.14);light('POINT',(pc[0],pc[1]-.05,1.6),30,(1,.36,.08),.2);render('kit_fire')
else:
    camera((A0[0]-.16,A0[1]-.34,A0[2]-.26),(A0[0]+.005,A0[1],A0[2]-.018),50,4,(A0[0]-.02,A0[1]-.04,A0[2]-.03));print('macro led',proj((A0[0]-.030,A0[1]-.020,A0[2]-.0415)),flush=True)
    if passes=='macro':lamps();light('AREA',(1.2,0,2.2),1.2,(.5,.65,1),.4,A0);bg((.02,.025,.035),1);render('al_amb')
    else:LED.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=300;render('al_led')
