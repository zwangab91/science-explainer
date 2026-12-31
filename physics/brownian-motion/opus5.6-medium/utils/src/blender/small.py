from lib import *
from lib import _m
import random;from mathutils import noise as NZ
w=A['w'];gl=mat('gl',(1,1,1),0,0,1,1.45);wat=mat('wat',(.96,1,.99),0,0,1,1.333);slate=mat('sl',r=.45,noise=(5,(.018,.021,.026),(.040,.045,.052),(1,1,1)),bump=(35,.15,6));st=mat('stl',(.86,.85,.82),.12,1)
wood=mat('wood',r=.34,noise=(1.6,(.075,.032,.014),(.20,.095,.042),(1,9,9)),coat=.25);pap=mat('pap',r=.85,noise=(6,(.66,.58,.42),(.78,.70,.54),(1,1,1)))
def rock(loc,r,s,M,seed,rough=.25,facets=7):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=6,radius=1,location=(0,0,0));o=bpy.context.object;random.seed(seed)
    P=[(V((random.gauss(0,1),random.gauss(0,1),random.gauss(0,1))).normalized(),random.uniform(.55,.9)) for _ in range(facets*2)]
    for v in o.data.vertices:
        n=v.co.normalized();k=min([1.]+[d/max(1e-3,n.dot(p)) for p,d in P if n.dot(p)>0]);q=n*k
        q*=1+rough*.18*NZ.fractal(q*2.2+V((seed,0,0)),.6,2,7)+rough*.05*NZ.noise(q*22);v.co=V((q.x*s[0],q.y*s[1],q.z*s[2]))*r
    mz=min(v.co.z for v in o.data.vertices);o.location=(loc[0],loc[1],loc[2]-mz-.002*r);return _m(o,M,True)
if w=='tray':
    cube((0,.2,-.05),(6,3,.1),slate)
    g=mat('gran',(.5,.5,.5),.55,bump=(60,.3,8));N=g.node_tree;vo=N.nodes.new('ShaderNodeTexVoronoi');vo.inputs['Scale'].default_value=26;tc=N.nodes.new('ShaderNodeTexCoord');N.links.new(tc.outputs['Object'],vo.inputs['Vector']);cr=N.nodes.new('ShaderNodeValToRGB');cr.color_ramp.interpolation='CONSTANT'
    cr.color_ramp.elements.new(.5);cr.color_ramp.elements.new(.78)
    for i_,(p,c_) in enumerate(((0,(.045,.042,.04,1)),(.22,(.62,.40,.32,1)),(.5,(.66,.64,.60,1)),(.78,(.42,.40,.38,1)))):cr.color_ramp.elements[i_].position=p;cr.color_ramp.elements[i_].color=c_
    sp=N.nodes.new('ShaderNodeSeparateColor');N.links.new(vo.outputs['Color'],sp.inputs[0]);N.links.new(sp.outputs[0],cr.inputs[0]);N.links.new(cr.outputs[0],N.nodes['Principled BSDF'].inputs['Base Color'])
    lime=mat('lime',r=.9,noise=(7,(.50,.36,.19),(.72,.57,.35),(1,1,3.5)),bump=(28,.6,9))
    rock((0,0,0),.21,(1.15,.9,.85),g,5,.25);rock((.74,0,0),.19,(1.25,.8,.72),lime,12,.7,5)
    random.seed(8)
    for i in range(11): # shards of window glass
        a=random.random()*6.28;r=random.uniform(.03,.20) if i else 0;c=(-.74+r*math.cos(a)*1.2,r*math.sin(a)*.8);n=random.choice([3,4,4,5]);R=random.uniform(.05,.13) if i else .17
        an=sorted(random.random()*6.28 for _ in range(n)) if i else [.3,1.7,3.3,4.9];p=[(R*random.uniform(.7,1.2)*math.cos(x),R*random.uniform(.7,1.2)*math.sin(x)) for x in an];h=.012;n=len(p)
        v=[(x,y,z) for z in(0,h) for x,y in p];f=[tuple(range(n))[::-1],tuple(range(n,2*n))]+[(k,(k+1)%n,(k+1)%n+n,k+n) for k in range(n)];o=mesh('g',v,f,mat('gg%d'%i,(.80,.95,.88),.01,0,1,1.5),False);o.location=(c[0],c[1],.004+i*.0135);o.rotation_euler=(random.uniform(-.25,.25)*(i>0),random.uniform(-.25,.25)*(i>0),a)
        if i==3:o.rotation_euler=(1.15,.1,.5);o.location=(-.68,.06,.13);o.scale=(1.8,1.8,1)
    camera((0,-2.5,1.55),(0,.10,-.10),47,5,(0,-.05,.12));bg((.012,.016,.024),1)
    light('AREA',(-1.9,.5,1.8),30,(1,.93,.82),.8,(0,0,0));light('AREA',(2,-1.2,1.6),9,(.6,.75,1),1.2,(0,0,.1));light('AREA',(-.9,1.6,.7),14,(1,.95,.9),.7,(-.92,0,.05))
if w=='spoon':
    cube((0,.2,-.05),(4,3,.1),slate);L=.155;Wd=.108;D=.040;v=[];f=[];n=96;m=26;T=.0022
    prof=[(i/m,-D*(1-(i/m)**2.3)) for i in range(m+1)]
    for sgn in(0,1):
        for u,z in(prof if sgn==0 else [(a+.012,b-T) for a,b in prof[::-1]]):
            for k in range(n):
                a=2*math.pi*k/n;egg=1-.10*math.cos(a);v.append((u*L/2*math.cos(a),u*Wd/2*math.sin(a)*egg,z+D+T))
    R=2*(m+1)
    for i in range(R-1):
        for k in range(n):f.append((i*n+k,i*n+(k+1)%n,(i+1)*n+(k+1)%n,(i+1)*n+k))
    mesh('sp',v,f,st);v=[];f=[];z0=-D*.075
    pts=[(i/m*.963,) for i in range(m+1)]
    for i in range(m+1):
        u=i/m*.962
        for k in range(n):a=2*math.pi*k/n;egg=1-.10*math.cos(a);v.append((u*L/2*math.cos(a),u*Wd/2*math.sin(a)*egg,z0+D+T+.0022*(1-u*u)**.5))
    for i in range(m,-1,-1):
        u=i/m*.962;z=-D*(1-u**2.3)+.0002
        for k in range(n):a=2*math.pi*k/n;egg=1-.10*math.cos(a);v.append((u*L/2*math.cos(a),u*Wd/2*math.sin(a)*egg,min(z,z0)+D+T))
    for i in range(2*m+1):
        for k in range(n):f.append((i*n+k,i*n+(k+1)%n,(i+1)*n+(k+1)%n,(i+1)*n+k))
    mesh('wt',v,f,wat)
    v=[];f=[];S=40 # handle
    for i in range(S+1):
        t=i/S;x=L/2-.004+t*.30;wd=.0105*(1-.35*math.sin(math.pi*min(1,t*1.7)))+.011*max(0,t-.45)**1.3;z=D+T-.001+.030*math.sin(t*2.0)-.035*t*t
        for y,h in((-1,-.0),(-.6,.0025),(.6,.0025),(1,0),(.6,-.0022),(-.6,-.0022)):v.append((x,y*wd,z+h))
    for i in range(S):
        for k in range(6):f.append((i*6+k,i*6+(k+1)%6,i*6+6+(k+1)%6,i*6+6+k))
    o=mesh('h',v,f,st)
    camera((-.09,-.33,.33),(.032,.0,.022),46,4,(-.01,-.02,.035));bg((.006,.009,.014),1)
    light('AREA',(-.7,.45,.75),12,(1,.93,.82),.45,(0,0,0));light('AREA',(.9,.3,.5),2.2,(.55,.75,1),.6,(0,0,.03));light('AREA',(0,-.7,1.1),1.5,(.8,.9,1),.8,(0,0,.03))
if w=='drop':
    cube((0,0,-.006),(.9,.30,.012),gl,bv=.002);n=128;m=40;v=[(0,0,.050)];f=[];R=.088
    for i in range(1,m+1):
        u=i/m;z=.050*(1-u*u)**.72 if u<1 else 0
        for k in range(n):a=2*math.pi*k/n;v.append((u*R*math.cos(a),u*R*math.sin(a),z))
    for k in range(n):f.append((0,1+k,1+(k+1)%n))
    for i in range(m-1):
        for k in range(n):f.append((1+i*n+k,1+(i+1)*n+k,1+(i+1)*n+(k+1)%n,1+i*n+(k+1)%n))
    b0=len(v);v+=[v[1+(m-1)*n+k] for k in range(n)];f.append(tuple(b0+k for k in range(n))[::-1]);mesh('d',v,f,wat).location=(0,0,.0008)
    E_=mat('bk',(0,0,0),1);nt=E_.node_tree;tc=nt.nodes.new('ShaderNodeTexCoord');gr=nt.nodes.new('ShaderNodeTexGradient');gr.gradient_type='SPHERICAL';mp=nt.nodes.new('ShaderNodeMapping');mp.inputs['Location'].default_value=(.1,0,.05);mp.inputs['Scale'].default_value=(.9,1,1.5);nt.links.new(tc.outputs['Object'],mp.inputs[0]);nt.links.new(mp.outputs[0],gr.inputs[0]);cr=nt.nodes.new('ShaderNodeValToRGB');cr.color_ramp.elements[0].color=(.004,.018,.035,1);cr.color_ramp.elements[1].color=(.75,.90,.82,1);cr.color_ramp.elements[1].position=.95;nt.links.new(gr.outputs[0],cr.inputs[0]);b=nt.nodes['Principled BSDF'];nt.links.new(cr.outputs[0],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=1.3
    cube((0,1.5,.35),(5,.01,3),E_);cube((0,.35,-.7),(4,3.2,.01),mat('fl',(0,0,0),1,em=(.20,.42,.46),es=.75));camera((-.10,-.62,.16),(0,.0,.022),60,3.2,(0,-.06,.03));bg((.03,.05,.08),1)
    light('AREA',(-.8,1.0,.75),8,(1,.80,.55),.35,(0,0,.02));light('AREA',(.8,.9,.8),5,(.45,.70,1),.5,(0,0,.02));light('AREA',(0,-.5,1.2),1.5,(1,1,1),.7,(0,0,0))
if w=='glass':
    cube((0,.1,-.03),(2.6,1.3,.06),wood,bv=.008);H=.125
    lathe([(.0001,.0),(.031,.0),(.0335,.003),(.0385,H),(.0375,H+.001),(.0365,H),(.0318,.012),(.0290,.009),(.0001,.009)],(0,0,.0004),gl,n=160);lathe([(.0001,.0088),(.0292,.0088),(.0321,.0119),(.0362,.0936),(.0355,.0931),(.0001,.0930)],(0,0,.0004),wat,n=160)
    cube((.6,.9,.5),(4,.05,2.2),mat('wl',(.30,.34,.35),.9));win=mat('win',(1,1,1),1,em=(1,.86,.66),es=3.2);cube((-.08,.86,.36),(.62,.01,.60),win);bar=mat('bar',(.05,.045,.04),.6);cube((-.08,.85,.36),(.02,.02,.56),bar);cube((-.08,.85,.36),(.62,.02,.02),bar)
    camera((.02,-.52,.125),(.0,.0,.068),58,2.6,(0,-.03,.07));bg((.16,.17,.19),1)
    light('AREA',(-.75,.55,.6),16,(1,.85,.62),.45,(0,0,.05));light('AREA',(.8,-.3,.6),2.5,(.55,.75,1),.6,(0,0,.06))
if w=='perrin':
    cube((0,.1,-.03),(2.6,1.6,.06),wood,bv=.008);W_,H_=.42,.30;cube((0,0,.0006),(W_,H_,.0012),mat('pp',r=.9,noise=(3,(.72,.69,.60),(.80,.77,.69),(1,1,1))));cube((.012,-.01,.0001),(W_,H_,.0004),pap,(0,0,.03))
    br=mat('br',(.80,.55,.22),.22,1);blk=mat('blk',(.02,.02,.022),.3,coat=.5);X,Y=.262,.12
    cube((X,Y,.012),(.09,.12,.024),blk,bv=.008);cyl((X,Y+.03,.09),.011,.14,br);cyl((X,Y-.01,.17),.018,.17,br,(.25,0,0),.002);cyl((X,Y-.03,.263),.014,.03,blk,(.25,0,0),.002);cyl((X,Y+.012,.085),.009,.03,br,(.25,0,0));cube((X,Y,.062),(.07,.075,.006),blk,bv=.001);cyl((X-.02,Y+.03,.11),.014,.012,br,(0,math.pi/2,0),.001)
    ye=mat('ye',(.42,.05,.03),.35,coat=.5);le=mat('le',(.02,.02,.02),.4);wd=mat('wd',(.62,.42,.24),.7);a=.55;d=V((math.cos(a),math.sin(a),0));p0=V((.155,-.125,.0045));cyl(tuple(p0+d*.075),.0036,.12,ye,(0,math.pi/2,a),v=6);cyl(tuple(p0+d*.0085-d*.0),.0004,.013,wd,(0,math.pi/2,a),v=24,r2=.0034);cyl(tuple(p0+d*.0025),.0002,.004,le,(0,math.pi/2,a),v=16,r2=.0010)
    camera((0,-.27,.47),(.006,-.006,0),44,5.6,(0,-.01,0));bg((.05,.07,.10),.8)
    light('AREA',(-.8,.4,.8),16,(1,.88,.68),.4,(0,0,0));light('AREA',(.8,-.5,.8),2.5,(.55,.72,1),.8,(0,0,0))
    print('PC',[proj((sx*W_/2,sy*H_/2,.0012)) for sx,sy in((-1,1),(1,1),(1,-1),(-1,-1))],flush=True)
render(A.get('name',w))
