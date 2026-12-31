from lib import *
import random;random.seed(3)
wood=mat('wood',r=.34,noise=(1.6,(.075,.032,.014),(.20,.095,.042),(1,9,9)),coat=.25);wall=mat('wall',(.20,.23,.22),.9,bump=(30,.15,5))
br=mat('br',(.80,.55,.22),.22,1,bump=(60,.02,3));br2=mat('br2',(.62,.40,.15),.34,1);gl=mat('gl',(1,1,1),0,0,1,1.45);mah=mat('mah',r=.25,noise=(3,(.10,.025,.012),(.22,.065,.03),(1,8,8)),coat=.5)
pap=mat('pap',r=.85,noise=(6,(.66,.58,.42),(.78,.70,.54),(1,1,1)));ink=mat('ink',(.03,.02,.015),.6);blk=mat('blk',(.02,.02,.025),.2,coat=.6);mir=mat('mir',(.9,.92,.95),.03,1);wat=mat('wat',(.95,1,.98),0,0,1,1.333)
grn=mat('grn',(.10,.22,.05),.5);pet=mat('pet',r=.45,noise=(14,(.62,.10,.36),(.80,.26,.55),(1,1,1)));stam=mat('st',(.85,.75,.45),.6);fea=mat('fea',(.80,.78,.72),.7);frame=mat('fr',(.55,.52,.45),.5);lea=mat('lea',(.16,.05,.03),.45,bump=(90,.1,4))
cube((0,.1,-.03),(2.6,1.3,.06),wood,bv=.008);cube((0,.95,.8),(5,.05,3),wall)
# simple (single lens) microscope on its box
X,Y=.06,.02
cube((X,Y,.032),(.21,.14,.064),mah,bv=.004);cube((X,Y,.066),(.214,.144,.006),mah,bv=.002);cube((X,Y-.0705,.04),(.02,.003,.02),br,bv=.001)
cyl((X-.055,Y,.073),.017,.008,br,bv=.002);cyl((X-.055,Y,.17),.0062,.20,br);
for z in(.085,.155,.262):cyl((X-.055,Y,z),.0095,.012,br2,bv=.002)
cyl((X-.078,Y,.155),.004,.03,br,(0,math.pi/2,0));cyl((X-.095,Y,.155),.013,.008,br2,(0,math.pi/2,0),.002)
# stage ring with slide
lathe([(.021,-.0025),(.036,-.0025),(.036,.0025),(.021,.0025),(.021,-.0025)],(X+.005,Y,.176),br);cube((X-.037,Y,.176),(.03,.012,.005),br,bv=.001)
cube((X+.005,Y,.1797),(.072,.024,.0014),gl,bv=.0003);ball((X+.005,Y,.1804),.0055,wat,(1,1,.35)) if 'ball' in globals() else sph((X+.005,Y,.1804),.0055,wat,s=(1,1,.35))
# lens arm
cube((X-.025,Y,.2585),(.066,.009,.006),br,bv=.0015);lathe([(.0035,-.013),(.0035,-.009),(.012,.0),(.0155,.004),(.0155,.010),(.0125,.0115),(.0045,.006),(.0025,.0)],(X+.005,Y,.2585),br);
# mirror
tm=.75;cyl((X+.005,Y,.108),.024,.005,br2,(0,-.55,0),.001);cyl((X+.0036,Y,.1106),.0215,.001,mir,(0,-.55,0));cyl((X-.02,Y,.092),.003,.052,br,(0,math.pi/2.3,0))
# vial with Clarkia
VX,VY=-.235,.10
lathe([(.0001,.002),(.024,.002),(.027,.006),(.0275,.085),(.021,.10),(.019,.115),(.0215,.120),(.0195,.121),(.0172,.115),(.019,.10),(.0252,.084),(.0248,.008),(.0001,.007)],(VX,VY,0),gl);lathe([(.0001,.0078),(.0246,.0085),(.0250,.07),(.0001,.0702)],(VX,VY,0),wat)
def flower(c,n,s,rot):
    n=V(n).normalized();q=n.to_track_quat('Z','Y')
    for k in range(4):
        a=rot+k*math.pi/2;v=[];f=[];NU=14;NV=15
        for i in range(NU+1):
            u=i/NU
            for j in range(NV+1):
                w=j/NV*2-1
                # narrow claw widening into three lobes
                wd=.05+.40*max(0,(u-.28)/.72)**1.1
                r=u
                if u>.62:
                    lob=max(math.exp(-(w/.22)**4),.80*math.exp(-((abs(w)-.78)/.24)**4),.52);r=.62+(u-.62)*(lob*1.05)/ .92
                x=r*s;y=w*wd*s;z=s*(.30*u*u-.12*u)+s*.10*abs(w)**2*u+s*.03*math.sin(5*w+k)*u
                p=V((x*math.cos(a)-y*math.sin(a),x*math.sin(a)+y*math.cos(a),z));p.rotate(q);v.append(tuple(V(c)+p))
        for i in range(NU):
            for j in range(NV):b=i*(NV+1)+j;f.append((b,b+1,b+NV+2,b+NV+1))
        o=mesh('p',v,f,pet);m=o.modifiers.new('s','SOLIDIFY');m.thickness=.0005
    for k in range(4):
        a=rot+.78+k*math.pi/2;e=V((.28*math.cos(a)*s,.28*math.sin(a)*s,.42*s));e.rotate(q);tube([c,tuple(V(c)+e*.6),tuple(V(c)+e)],.0005,stam);o=cyl(tuple(V(c)+e),.0011,.006,stam,(a,.6,0))
    e=V((0,0,.55*s));e.rotate(q);tube([c,tuple(V(c)+e)],.0007,fea)
stems=[((.005,0,.02),(.03,-.01,.15),(.062,-.03,.215),(.5,-.75,.45),.031),((-.006,.004,.02),(-.02,0,.16),(-.045,-.015,.262),(-.35,-.85,.35),.034),((0,-.006,.02),(.0,.0,.17),(.012,-.012,.292),(.15,-.7,.7),.030),((.004,.006,.02),(.035,.02,.17),(.075,.02,.275),(.8,-.4,.4),.027)]
for i,(a,b,c,n,s) in enumerate(stems):
    pts=[]
    for t in [k/20 for k in range(21)]:p=[(1-t)**2*a[j]+2*t*(1-t)*b[j]+t*t*c[j] for j in range(3)];pts.append((VX+p[0],VY+p[1],p[2]))
    tube(pts,.0013,grn);flower(pts[-1],n,s,.3+i)
    for k in(9,12,15):
        p=pts[k];a_=random.random()*6.28;L=.045;d=V((math.cos(a_),math.sin(a_)*.7,.35));sd=d.cross(V((0,0,1))).normalized()
        vv=[];ff=[]
        for u in range(9):
            w=.0042*math.sin(math.pi*min(1,u/8*.97+.03));q=V(p)+d*L*u/8+V((0,0,-.012*(u/8)**2))
            vv+= [tuple(q-sd*w),tuple(q),tuple(q+sd*w)]
        for u in range(8):
            for e in(0,1):ff.append((u*3+e,u*3+e+1,u*3+e+4,u*3+e+3))
        mesh('lf',vv,ff,grn)
# papers, quill, ink, book
cube((.27,-.10,.001),(.20,.26,.0012),pap,(0,0,-.22));cube((.285,-.085,.0022),(.20,.26,.0010),pap,(0,0,-.10))
for i in range(13):
    x0,y0=-.078,.105-i*.0155;pts=[];th=-.10
    n=70 if i%5!=4 else 38
    for k in range(n):
        x=x0+k*.0022;y=y0+.0022*math.sin(k*1.9+i)*abs(math.sin(k*.37+i*2))+.0008*math.sin(k*3.7);pts.append((.285+x*math.cos(th)-y*math.sin(th),-.085+x*math.sin(th)+y*math.cos(th),.0029))
    tube(pts,.00035,ink)
lathe([(.0001,.001),(.026,.001),(.028,.006),(.026,.030),(.012,.038),(.011,.048),(.0135,.050),(.009,.050),(.0085,.036),(.0001,.030)],(.41,.12,0),blk)
q0,q1=V((.408,.118,.034)),V((.50,.20,.235));tube([tuple(q0),tuple((q0+q1)/2+V((.012,0,0))),tuple(q1)],.0014,fea)
vv=[];ff=[];d=(q1-q0);sd=V((.75,-.6,0)).normalized()
for u in range(25):
    t=.30+.70*u/24;c=q0+d*t+V((.024*t*(1-t)*2,0,0));w=.016*math.sin(math.pi*min(1,((t-.30)/.70)*.86+.10));vv+=[tuple(c-sd*w*.6+V((0,0,-.004))),tuple(c),tuple(c+sd*w+V((0,0,-.006)))]
for u in range(24):
    for e in(0,1):ff.append((u*3+e,u*3+e+1,u*3+e+4,u*3+e+3))
mesh('q',vv,ff,fea)
z=0
for i,(w,h) in enumerate([(.25,.042),(.22,.034)]):
    cube((.30,.30,z+h/2),(w,.17,h),lea,(0,0,.1-.25*i),.003);cube((.303,.297,z+h/2),(w-.006,.17,h-.008),pap,(0,0,.1-.25*i));z+=h
camera((-.02,-.86,.33),(.045,.05,.135),43,3.2,(.05,.0,.18))
bg((.05,.07,.10),.6)
light('AREA',(-1.7,-.05,1.05),46,(1,.90,.74),.75,(0,.05,.1),sy=1.0);light('AREA',(.9,-1.6,1.3),5,(.55,.70,1),1.6,(0,0,.1));light('AREA',(-.3,.8,1.3),5,(1,.85,.65),.4,(0,.3,.1))
sc.view_settings.view_transform='Raw';render(A.get('name','desk'))
