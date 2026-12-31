# printed words on old paper by candlelight
from lib import *
from PIL import Image,ImageDraw,ImageFont,ImageFilter
W_,H_=2400,1700;F=BL+'/../fonts/cormorant-garamond-latin-%s.ttf';im=Image.new('L',(W_,H_),255);d=ImageDraw.Draw(im)
def t(y,s,f,sz,fill=28):d.text((W_/2,y),s,font=ImageFont.truetype(F%f,sz),fill=fill,anchor='mm')
for i,s in enumerate(("“ The only use made of light","in the experiment was","to see the instruments. ”")):t(520+185*i,s,'500-italic',168)
d.line([(W_/2-160,1090),(W_/2+160,1090)],fill=70,width=4);t(1195,"James Clerk Maxwell, 1865",'500-normal',92,45)
rng=np.random.default_rng(3);a=np.array(im.filter(ImageFilter.GaussianBlur(1.1)),float)/255;n=rng.normal(size=(H_//8,W_//8));n=np.array(Image.fromarray(n.astype('f4')).resize((W_,H_),3));a=np.clip(a+(1-a)*n*.10,0,1);
from mathutils import noise as MN
st=np.array([[MN.fractal(V((x*.018,y*.018,2.)),1,2,5) for x in range(150)] for y in range(106)],'f4');st=np.array(Image.fromarray(st).resize((W_,H_),3));base=np.stack([.80+.07*st,.69+.085*st,.50+.09*st],-1);ed=np.minimum.reduce([np.arange(W_)[None].repeat(H_,0),W_-np.arange(W_)[None].repeat(H_,0),np.arange(H_)[:,None].repeat(W_,1),H_-np.arange(H_)[:,None].repeat(W_,1)]);base*=(.72+.28*np.clip(ed/160,0,1))[...,None]
Image.fromarray((np.clip(base*a[...,None]+(1-a[...,None])*np.array([.05,.035,.025]),0,1)*255).astype('u1')).save(BL+'/page.png')
wood=mat('wood',r=.38,coat=.25,noise=(2.2,(.08,.035,.016),(.24,.12,.055),(.35,7,7)),bump=(26,.06,4));brass=mat('brass',(.83,.55,.20),.2,1);wax=mat('wax',(.86,.78,.62),.45);wick=mat('wk',(.02,.02,.02),.9);pm=mat('pm',r=.85,tex=BL+'/page.png');pg=mat('pg',(.62,.52,.36),.85);feather=mat('fe',(.75,.72,.66),.7);glass=mat('glass',(.30,.36,.42),.03,0,1,1.47);ink=mat('ink',(.004,.005,.012),.08)
cube((0,0,-.25),(60,40,.5),wood)
nx,ny=80,56;PW,PH=12.,8.5
def sheet(z,rot,M,cu=.0,off=(0,0)):
    v=[];f=[]
    for j in range(ny):
        for i in range(nx):
            u,w=i/(nx-1),j/(ny-1);x=(u-.5)*PW;y=(w-.5)*PH;h=z+cu*((abs(u-.5)*2)**3*.5+(1-w)**4*u*.5+.02*math.sin(5*u+3*w));v.append((x,y,h))
    for j in range(ny-1):
        for i in range(nx-1):a=j*nx+i;f.append((a,a+1,a+nx+1,a+nx))
    o=mesh('sh',v,f,M);uv=o.data.uv_layers.new();
    for l in o.data.loops:vi=l.vertex_index;uv.data[l.index].uv=((vi%nx)/(nx-1),(vi//nx)/(ny-1))
    o.rotation_euler=(0,0,rot);o.location=(*off,0);return o
sheet(.01,.09,pg,.1,(.5,-.2));sheet(.05,-.05,pg,.15,(-.4,.3));sheet(.10,0.,pm,.38)
cyl((7.5,1.7,.05),.95,.12,brass,bv=.05);cyl((7.5,1.7,1.2),.36,2.2,wax,bv=.06);cyl((7.5,1.7,2.4),.03,.22,wick)
lathe([(0,.1),(.8,.1),(.85,.2),(.85,.9),(.6,1.2),(.45,1.25),(.45,1.6),(.55,1.65),(.40,1.65),(.38,1.2),(.75,.85),(.75,.2),(0,.2)],(-7.6,2.4,0),glass);cyl((-7.6,2.4,.45),.72,.5,ink)
camera((.9,-13.2,13.6),(.75,.45,.2),39,5,(0,-.3,.2))
import json;json.dump(dict(fl=proj((7.5,1.7,2.5)),fl2=proj((7.5,1.7,3.1))),open(BL+'/../a/let.json','w'))
c=light('POINT',(7.3,1.6,3.1),0,(1,.56,.22),.12);a=light('AREA',(-10,4,10),0,(.45,.62,1),5,(0,0,0))
c.data.energy=4200;render('let_c');c.data.energy=0;a.data.energy=1300;render('let_a')
