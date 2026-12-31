# 1 unit = 10 cm. Leyden jar, discharger, coil with hanging magnet, foil ball, candle
from lib import *
cam=A.get('cam','w')
wood=mat('wood',r=.38,coat=.25,noise=(2.2,(.10,.045,.02),(.30,.15,.07),(.35,7,7)),bump=(26,.06,4))
dark=mat('dark',r=.35,coat=.4,noise=(3,(.045,.018,.009),(.13,.055,.025),(6,6,.6)))
brass=mat('brass',(.83,.55,.20),.20,1,bump=(40,.05,3));foil=mat('foil',(.80,.81,.83),.26,1,bump=(5,.55,6));steel=mat('steel',(.42,.45,.50),.24,1)
glass=mat('glass',(.95,.99,.97),.02,0,1,1.47);silk=mat('silk',(.80,.34,.15),.34,.85,bump=(60,.1,3));copper=mat('cu',(.90,.42,.22),.3,1);wax=mat('wax',(.86,.78,.62),.45);wick=mat('wk',(.02,.02,.02),.9)
paper=mat('paper',(.72,.64,.48),.8);thread=mat('th',(.75,.7,.6),.7);red=mat('red',(.38,.03,.02),.35,0,coat=.5)
wall=mat('wall',r=.9,noise=(1.2,(.10,.12,.11),(.15,.17,.155),(1,1,1)))
cube((0,1,-.25),(40,14,.5),wood,bv=.08);cube((0,9,8),(60,.4,24),wall)
cube((0,8.7,.9),(60,.3,.25),dark,bv=.05)
# Leyden jar at x=-2.6
J=(-2.7,0,0)
lathe([(0,.06),(.88,.06),(.93,.12),(.93,2.3),(.86,2.5),(.62,2.66),(.60,2.85),(.56,2.85),(.58,2.64),(.81,2.47),(.88,2.28),(.88,.16),(0,.12)],J,glass)
lathe([(0,.03),(.94,.03),(.955,.06),(.955,1.52),(.935,1.53)],J,foil);lathe([(0,.17),(.865,.17),(.865,1.5)],J,foil)
cyl((J[0],J[1],2.86),.70,.22,dark,bv=.05);cyl((J[0],0,2.6),.045,2.6,brass);sph((J[0],0,4.0),.27,brass)
for i in range(7):sph((J[0]+.02*math.sin(i*2),.02*math.cos(i*2),1.3-.13*i),.05,brass,(1,.6,1.3),16)
lathe([(0,0),(1.15,0),(1.2,.02),(1.2,.05),(0,.05)],J,dark)
# discharger: brass ball at the end of an arm on a glass pillar, just beside the jar's ball
DX=-1.45
cyl((DX,.0,.12),.5,.24,dark,bv=.05);cyl((DX,0,1.75),.10,3.1,glass);cyl((DX,0,3.35),.13,.3,brass,bv=.03)
tube([(DX,0,3.42),(DX,0,3.75),(DX-.05,0,3.93),(DX-.2,0,4.0),(DX-.42,0,4.0)],.05,brass);sph((DX-.55,0,4.0),.2,brass)
# coil galvanometer at x=2.2 : coil lies in the x-z plane, seen from the front
G=(2.15,.2,0);cz=2.35
cube((G[0],G[1],.14),(3.3,1.9,.28),dark,bv=.07)
for sx in(-1,1):cube((G[0]+sx*.62,G[1],.55),(.22,.9,.7),dark,bv=.04)
def ov(a,rx,rz):return rx*math.copysign(abs(math.cos(a))**.8,math.cos(a)),rz*math.copysign(abs(math.sin(a))**.8,math.sin(a))
for lay in range(5):
    for k in range(9):
        y=G[1]-.36+.09*k;r=1.28+.085*lay
        if lay in(0,4) or k in(0,8):tube([(G[0]+ov(2*math.pi*i/110,r*1.12,r)[0],y,cz+ov(2*math.pi*i/110,r*1.12,r)[1]) for i in range(110)],.045,silk,True)
for sy in(-.44,.44):
    for i in range(1):
        n=120;v=[];f=[]
        for i in range(n):
            a=2*math.pi*i/n
            for r in(1.15,1.27):
                for dy in(-.035,.035):x,z=ov(a,r*1.12,r);v.append((G[0]+x,G[1]+sy+dy,cz+z))
        for i in range(n):
            j=(i+1)%n;a,b=i*4,j*4;f+=[(a,b,b+2,a+2),(a+1,a+3,b+3,b+1),(a+2,b+2,b+3,a+3),(a,a+1,b+1,b)]
        mesh('fl',v,f,dark,False)
# hanging magnet inside the coil, on a silk thread from a brass arch
tube([(G[0],G[1],cz+2.45-.0),(G[0],G[1],cz+.16)],.008,thread)
tube([(G[0]+1.55,G[1]+.62,.2),(G[0]+1.55,G[1]+.62,cz+2.0),(G[0]+1.35,G[1]+.5,cz+2.3),(G[0]+.8,G[1]+.3,cz+2.45),(G[0],G[1],cz+2.45)],.055,brass);sph((G[0],G[1],cz+2.45),.10,brass)
MAG=[cube((G[0]-.45,G[1],cz),(.9,.16,.2),steel,bv=.02),cube((G[0]+.45,G[1],cz),(.9,.16,.2),red,bv=.02),cyl((G[0],G[1],cz),.13,.26,brass,bv=.02)]
P=bpy.data.objects.new('piv',None);sc.collection.objects.link(P);P.location=(G[0],G[1],cz);bpy.context.view_layer.update()
for o in MAG:o.parent=P;o.matrix_parent_inverse=P.matrix_world.inverted()
# wires
def wire(a,b,sag,n=40,r=.028,side=(0,0,0)):
    return tube([tuple(a[k]+(b[k]-a[k])*u+(-sag*4*u*(1-u) if k==2 else 0)+side[k]*math.sin(math.pi*u) for k in range(3)) for u in np.linspace(0,1,n)],r,copper)
sph((G[0]-1.3,G[1]-.7,.36),.09,brass);sph((G[0]-.9,G[1]-.7,.36),.09,brass)
wire((DX+.05,-.05,3.3),(G[0]-1.3,G[1]-.7,.40),.55)
from scipy.interpolate import CubicSpline
q_=np.array([(J[0]+.955,-.12,.6),(J[0]+1.10,-.35,.22),(J[0]+1.45,-.8,.03),(J[0]+2.3,-1.2,.03),(J[0]+3.2,-1.15,.03),(G[0]-1.15,-.95,.12),(G[0]-.9,G[1]-.7,.36)]);cs=CubicSpline(np.arange(7),q_);p_=cs(np.linspace(0,6,140));p_[:,2]=np.maximum(p_[:,2],.03);tube([tuple(x) for x in p_],.028,copper)
# big foil-covered ball behind, on a glass foot
cyl((-6.1,3.4,.1),.8,.2,dark,bv=.05);cyl((-6.1,3.4,1.1),.12,2.0,glass);sph((-6.1,3.4,3.7),1.65,foil)
# candle and papers
CX,CY_=(4.85,-.5) ;cyl((CX,CY_,.05),.62,.1,brass,bv=.04);cyl((CX,CY_,.85),.24,1.5,wax,bv=.05);cyl((CX,CY_,1.66),.02,.16,wick)
cube((5.3,2.6,.05),(2.2,1.5,.1),paper,(0,0,.25));cube((5.25,2.62,.14),(2.0,1.35,.08),dark,(0,0,.05))
import json
def dump(n):
    json.dump(dict(jar=proj((J[0],0,4.0)),dis=proj((DX-.55,0,4.0)),jr=proj((J[0]+.27,0,4.)),dl=proj((DX-.75,0,4.)),mag=proj((G[0],G[1],cz)),fl=proj((CX,CY_,1.74)),fl2=proj((CX,CY_,2.2)),foil=proj((J[0],-.93,.8)),coil=proj((G[0],G[1],cz+1.5))),open(BL+f'/../a/lab_{n}.json','w'))
if cam=='w':camera((.55,-12.2,4.3),(.45,0,2.35),44,5.6,(0,-.2,2.4))
if cam=='j':camera((-1.2,-6.4,4.1),(-1.75,0,3.0),50,3.2,(-2.2,0,3.9))
if cam=='g':camera((.7,-7.0,4.4),(2.15,.1,2.45),56,3.5,(2.0,.1,2.4))
dump(cam)
lc=light('POINT',(CX,CY_-.05,2.05),0,(1,.56,.22),.09);la=light('AREA',(-9,-5,9),0,(.45,.62,1),5,(0,0,2));ls=light('POINT',((J[0]+.27+DX-.75)/2,-.15,4.05),0,(.60,.72,1),.05)
rl=light('AREA',(6,7,8),0,(.5,.65,1),3,(0,0,2))
def go(c,a,s):lc.data.energy=c;la.data.energy=a;rl.data.energy=a*.35;ls.data.energy=s
if A.get('pass')=='mag':
    go(1500,900,0);n=int(A.get('n',33));px,py=proj((G[0],G[1],cz));w_=.215;h_=.10
    sc.render.use_border=True;sc.render.use_crop_to_border=True;sc.render.border_min_x=px-w_;sc.render.border_max_x=px+w_;sc.render.border_min_y=1-py-h_;sc.render.border_max_y=1-py+h_
    json.dump(dict(x0=px-w_,x1=px+w_,y0=py-h_,y1=py+h_,n=n),open(BL+'/../a/mag.json','w'))
    i0,i1=[int(q) for q in A.get('r',f'0,{n}').split(',')]
    for i in range(i0,i1):P.rotation_euler=(0,0,math.radians(-28+56*i/(n-1)));render(f'mag_{i:02d}')
else:
    if cam=='g':go(1500,900,0);render('lab_g_all')
    else:
        go(1500,0,0);render(f'lab_{cam}_c');go(0,900,0);render(f'lab_{cam}_a');go(0,0,1500);render(f'lab_{cam}_sp')
