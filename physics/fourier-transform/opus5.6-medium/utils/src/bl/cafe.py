from lib import *
import json
# café at dusk. layers: fg (table, phone, cup, jar), scr (phone's own glow), room, pa and pb (people). view=w wide, c close
VW=A.get('view','w');LAY=A.get('lay','fg')
wood=mat('wood',r=.32,noise=(5,(.10,.042,.016),(.27,.125,.05),(1,9,9)),coat=.35)
cer=mat('cer',(.78,.74,.68),.18,coat=.5);cof=mat('cof',(.045,.016,.006),.06,coat=.6);crema=mat('cre',r=.35,noise=(60,(.30,.13,.04),(.52,.27,.10),(1,1,1)))
met=mat('met',(.72,.72,.74),.22,1);blk=mat('blk',(.012,.013,.016),.35,.2);gls=mat('gls',(.004,.004,.005),.04,0,coat=1);brs=mat('brs',(.80,.52,.22),.25,1);glass=mat('glass',(1,1,1),.0,0,1,1.45);sug=mat('sug',(.42,.20,.07),.6,bump=(300,.8,2))
Z=.75
FG=[]
if 1:
    n0=set(bpy.data.objects)
    cyl((0,.12,Z-.018),.46,.036,wood,bv=.006,v=160);cyl((0,.12,Z-.045),.44,.02,blk);cyl((0,.12,.36),.03,.7,blk)
    # phone 71 x 147 mm, leaning back
    pw,ph,pt=.0715,.147,.0082;tilt=math.radians(20);ry=math.radians(-9);px,py=-.035,0.0
    from mathutils import Matrix
    P=Matrix.Translation((px,py,Z))@Matrix.Rotation(ry,4,'Z')@Matrix.Rotation(-tilt,4,'X')
    def rr(w,h,r,n=14):
        p=[]
        for cx,cz,a0 in((w/2-r,h/2-r,0),(-w/2+r,h/2-r,90),(-w/2+r,-h/2+r,180),(w/2-r,-h/2+r,270)):
            for i in range(n+1):a=math.radians(a0+90*i/n);p.append((cx+r*math.cos(a),cz+r*math.sin(a)))
        return p
    def slab(w,h,r,y0,y1,M,bv=0):
        q=rr(w,h,r);n=len(q);v=[(x,y0,z+ph/2) for x,z in q]+[(x,y1,z+ph/2) for x,z in q];f=[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)]
        o=mesh('slab',v,f,M,False);o.matrix_world=P
        if bv:bevel(o,bv)
        return o
    slab(pw,ph,.0115,0,pt,met,.0012);slab(pw-.003,ph-.003,.0105,-.0002,.0004,gls)
    SW,SH_=pw-.0065,ph-.0065
    SC=[P@V((x*SW/2,-.0005,z*SH_/2+ph/2)) for x,z in((-1,1),(1,1),(1,-1),(-1,-1))]
    q=rr(SW,SH_,.0095);em=mat('scr',(0,0,0),.5,em=(.35,.62,1.),es=4.);scr=mesh('scr',[(x,-.0006,z+ph/2) for x,z in q],[tuple(range(len(q)))],em,False);scr.matrix_world=P
    # sugar jar behind, holding the phone up
    jx,jy=px+.004,py+.105
    lathe([(0,0),(.030,0),(.034,.004),(.034,.085),(.031,.093),(.031,.100),(.0285,.100),(.0285,.093),(.0315,.084),(.0315,.007),(.028,.0045),(0,.0045)],(jx,jy,Z+.0005),glass);lathe([(0,.0052),(.0275,.0052),(.0311,.0078),(.0311,.058),(.018,.063),(0,.061)],(jx,jy,Z+.0005),sug);cyl((jx,jy,Z+.107),.033,.014,brs,bv=.002)
    # cup and saucer
    cx,cy=.118,.035
    lathe([(0,0),(.034,0),(.036,.003),(.060,.009),(.075,.016),(.0755,.018),(.074,.0185),(.058,.0125),(.036,.007),(0,.006)],(cx,cy,Z+.0005),cer)
    lathe([(0,.0075),(.021,.0075),(.022,.010),(.024,.012),(.036,.028),(.042,.050),(.0435,.068),(.0425,.0695),(.0410,.068),(.0395,.050),(.0335,.030),(.022,.017),(0,.015)],(cx,cy,Z),cer)
    lathe([(0,0),(.0403,0)],(cx,cy,Z+.0585),crema);a=np.linspace(-1.25,1.25,24);tube([(cx+.0325,cy,Z+.0262)]+[(cx+.0335+.029*math.cos(t),cy-.0,Z+.044+.017*math.sin(t)) for t in a]+[(cx+.036,cy,Z+.0608)],.0042,cer)
    lathe([(.0398,-.0012),(.0385,.0004),(.0365,.0006),(.035,0)],(cx,cy,Z+.0586),cof)
    # spoon
    o=tube([(cx-.02,cy-.062,Z+.0175),(cx+.02,cy-.0585,Z+.0195),(cx+.075,cy-.05,Z+.021)],.0017,met);sph((cx-.032,cy-.063,Z+.0165),.011,met,(1.5,1,.28))
    FG=[o for o in bpy.data.objects if o not in n0]
n0=set(bpy.data.objects)
wall=mat('wall',(.10,.035,.022),.8);dark=mat('dark',(.03,.022,.02),.6);flo=mat('flo',(.12,.06,.03),.4)
cube((0,5.2,1.6),(12,.1,3.4),wall);cube((0,2,-.05),(12,9,.1),flo);cube((0,2,3.2),(12,9,.1),dark)
cube((1.7,4.3,.55),(3.6,.6,1.1),mat('ctr',(.20,.09,.035),.4))
r=random.Random(4);bul=mat('bul',em=(1,.56,.20),es=55);cool=mat('win',em=(.10,.24,.62),es=1.5);bott=[mat('b%d'%i,c,.1,em=c,es=1.2) for i,c in enumerate(((.7,.25,.05),(.10,.38,.22),(.75,.5,.12),(.45,.08,.05)))]
for x in(-2.9,-1.55):cube((x,5.1,1.65),(1.1,.05,1.7),cool)
for x,y,z in((-1.9,3.4,1.62),(-.9,3.9,1.78),(.15,3.3,1.55),(1.1,4.0,1.72),(2.1,3.6,1.6),(3.0,4.1,1.78),(-2.9,3.9,1.7),(.6,2.5,1.66),(-1.25,2.4,1.5)):sph((x,y,z),.055,bul,seg=24);cyl((x,y,z+.55),.006,1.,dark)
for k in range(3):
    cube((1.7,5.0,1.45+.36*k),(3.2,.22,.025),dark)
    for i in range(24):
        if r.random()<.8:cyl((.2+i*.13+r.uniform(-.02,.02),4.95,1.57+.36*k),.032,.2,r.choice(bott),v=16)
for x,y in((-1.7,2.9),(-.55,3.5)):cyl((x,y,.74),.4,.03,dark);sph((x+.1,y,.82),.03,bul,seg=16)
ROOM=[o for o in bpy.data.objects if o not in n0]
meta=json.load(open(BL+'/people/people.json'))
def person(p,x,y,rz,fr,s=1.):
    N=meta[p]['n'];raw=np.fromfile(BL+f'/people/p{p}.bin','f4');k=N*3*33;Q_=raw[:k].reshape(33,N,3)[fr]/100;uv=raw[2*k:2*k+2*N].reshape(N,2);lo=Q_[:,1].min()
    v=[(float(q[0]-Q_[:,0].mean()),float(-(q[2]-Q_[:,2].mean())),float(q[1]-lo)) for q in Q_];o=mesh('p',v,[(i,i+1,i+2) for i in range(0,N,3)],mat('per%d'%p,r=.7,tex=BL+f'/people/p{p}.png'));U=o.data.uv_layers.new()
    for l in o.data.loops:U.data[l.index].uv=(float(uv[l.vertex_index][0]),float(uv[l.vertex_index][1]))
    o.location=(x,y,0);o.rotation_euler=(0,0,rz);return o
PA=[];PB=[]
if LAY in('pa','pb','all'):
    PA=[person(0,-.62,3.0,1.9,32),person(4,-1.12,3.1,-1.7,32)];PB=[person(6,.95,3.7,2.7,32),person(2,1.5,3.75,-2.6,32),person(1,2.1,3.85,.4,32),person(5,.42,3.8,2.0,32)]
cams=dict(w=((-.02,-.50,Z+.098),(.022,.02,Z+.092),44,2.6),c=((-.075,-.335,Z+.098),(-.028,.0,Z+.079),56,3.2))
c_=cams[VW];camera(c_[0],c_[1],c_[2],c_[3],(px,py+.02,Z+.07))
light('AREA',(-.7,.9,Z+1.0),16,(1,.60,.28),.35,(0,0,Z));light('AREA',(.9,.5,Z+.9),9,(1,.66,.36),.5,(0,0,Z));light('AREA',(-1.1,-.9,Z+.7),7,(.45,.62,1),.8,(0,0,Z+.05));light('AREA',(0,1.6,Z+1.3),14,(1,.55,.25),1.2,(0,.1,Z))
for x,y in((-1.9,3.0),(.2,2.8),(2.,3.2)):light('POINT',(x,y,1.55),55,(1,.60,.28),.12)
bg((.25,.12,.06),.12)
L_=[o for o in bpy.data.objects if o.type=='LIGHT']
sc.render.image_settings.color_mode='RGBA'
if LAY=='fg':show(ROOM+PA+PB,True);show([scr],False);sc.render.film_transparent=True;[setattr(o,'visible_camera',False) for o in ROOM+PA+PB]
if LAY=='scr':show(ROOM+L_,False);sc.render.film_transparent=True;bg((0,0,0),0);scr.visible_camera=False;scr.visible_glossy=False
if LAY=='room':show(FG,False)
if LAY in('pa','pb'):show(FG,False);sc.render.film_transparent=True;[setattr(o,'visible_camera',False) for o in ROOM+(PB if LAY=='pa' else PA)];show(PB if LAY=='pa' else PA,False)
if LAY!='fg' and LAY!='scr':sc.render.resolution_x//=2;sc.render.resolution_y//=2
if LAY=='fg':json.dump(dict(scr=[proj(p) for p in SC],cup=proj((cx,cy,Z+.066))),open(BL+f'/../a/cafe_{VW}.json','w'))
name=f'cafe_{VW}_{LAY}';sc.render.filepath=BL+f'/t/{name}.exr';bpy.ops.render.render(write_still=True)
im=bpy.data.images.load(sc.render.filepath);w,h=im.size;a=np.empty(w*h*4,np.float32);im.pixels.foreach_get(a);a=np.nan_to_num(np.maximum(a.reshape(h,w,4)[::-1],0));np.save(BL+f'/../a/{name}.npy',a.astype('f2'))
from PIL import Image
Image.fromarray((np.clip(a[...,:3]/max(np.percentile(a[...,:3],98.5),1e-6),0,1)**(1/1.78)*255).astype('u1')).save(BL+f'/log/{name}.jpg');print('DONE',name,np.percentile(a[...,:3],98.5))
