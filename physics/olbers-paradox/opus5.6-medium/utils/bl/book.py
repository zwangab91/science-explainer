import os as _os;_ROOT=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
from lib import *
from PIL import Image,ImageDraw,ImageFont
R=np.random.default_rng(3)
# page: Poe's own passage (Eureka, 1848, public domain), re-set
T=("Were the succession of stars endless, then the background of the sky would present us an uniform luminosity, like that displayed by the Galaxy — since there could be absolutely no point, in all that background, at which would not exist a star. The only mode, therefore, in which, under such a state of affairs, we could comprehend the voids which our telescopes find in innumerable directions, would be by supposing the distance of the invisible background so immense that no ray from it has yet been able to reach us at all.")
W_,H_=1600,2300;F=_ROOT+'/fonts/cormorant-garamond-latin-600-normal.ttf'
def page(fn,tx,hd,num):
    im=Image.new('RGB',(W_,H_),(226,208,170));d=ImageDraw.Draw(im);f=ImageFont.truetype(F,82);d.text((W_/2,150),hd,(60,42,28),ImageFont.truetype(F,62),anchor='mm');d.text((W_/2,2180),num,(60,42,28),ImageFont.truetype(F,56),anchor='mm')
    y=270;ws=tx.split();ln=[];x0,x1=170,W_-170
    def out(ln,last):
        nonlocal y
        tw=sum(f.getlength(w) for w in ln);g=(x1-x0-tw)/max(1,len(ln)-1) if not last else f.getlength(' ');x=x0
        for w in ln:d.text((x,y),w,(38,26,18),f);x+=f.getlength(w)+g
        y+=106
    for w in ws:
        if f.getlength(' '.join(ln+[w]))>x1-x0:out(ln,False);ln=[]
        ln.append(w)
        if y>2050:break
    else:out(ln,True)
    a=np.asarray(im).astype(float);n=R.normal(0,1,(60,42));n=np.asarray(Image.fromarray(n.astype('f4')).resize((W_,H_),3));a*=(1+.013*n[...,None]);Image.fromarray(np.clip(a,0,255).astype('u1')).save(fn)
page(_ROOT+'/bl/t/p1.png',T,'EUREKA.','101')
page(_ROOT+'/bl/t/p0.png','','','')
wood=mat('wood',(.12,.06,.03),.35,bump=(5,.05,4),noise=(4,(.05,.022,.010),(.13,.062,.028),(1,9,9)),coat=.3);cube((0,0,-.03),(3,2,.06),wood)
def pg(tex,s):
    M=mat('pg',(.8,.7,.5),.85,tex=tex);n=60;v=[];f=[];uv=[]
    for j in range(2):
        for i in range(n):
            u=i/(n-1);x=s*.155*u;z=.007+.027*math.sin(math.pi*min(1,u**.62))*(1-.35*u);v.append((x,(-.11+j*.222),z));uv.append(((u if s>0 else 1-u),j))
    f=[(i,i+1,n+i+1,n+i) if s>0 else (i+1,i,n+i,n+i+1) for i in range(n-1)];o=mesh('pg',v,f,M);l=o.data.uv_layers.new(name='u')
    for p in o.data.polygons:
        for li in p.loop_indices:l.data[li].uv=uv[o.data.loops[li].vertex_index]
    e=mat('edge',(.55,.46,.32),.9)
    for k in range(9):
        vv=[(x,y,max(.004,z-.0016*(k+1))) for x,y,z in v];vv=[(x*(1+.004*math.sin(k*3)),y,z) for x,y,z in vv];mesh('e',vv,f,e)
pg(_ROOT+'/bl/t/p1.png',1);pg(_ROOT+'/bl/t/p0.png',-1);cube((0,0,.002),(.33,.236,.004),mat('cov',(.10,.02,.015),.6),bv=.001)
wax=mat('wax',(.85,.75,.55),.5);b=wax.node_tree.nodes['Principled BSDF'];b.inputs['Subsurface Weight'].default_value=.6;b.inputs['Subsurface Radius'].default_value=(.02,.01,.004)
br=mat('br',(.75,.5,.2),.25,1)
cx,cy=.232,.075
lathe([(0,0),(.055,0),(.060,.004),(.056,.009),(.018,.012),(.014,.03),(.022,.038),(.022,.05),(0,.05)],(cx,cy,0),br);lathe([(0,.05),(.0125,.05),(.0128,.125),(.0105,.131),(0,.128)],(cx,cy,0),wax);tube([(cx,cy,.127),(cx+.001,cy,.139)],.0009,mat('wick',(.02,.02,.02),1))
fl=mat('fl',(0,0,0),1,em=(1,.55,.18),es=55);lathe([(0,0),(.0035,.004),(.0048,.010),(.0035,.020),(.0014,.030),(0,.036)],(cx+.001,cy,.133),fl)
light('POINT',(cx,cy,.155),2.3,(1,.58,.25),.008);light('AREA',(-1.2,1.2,1),2.4,(.45,.6,1),1,to=(0,0,0))
gl=mat('ink',(.9,.95,1),.03,tr=1,ior=1.5);ik=mat('ik',(.004,.004,.01),.1);lathe([(0,0),(.026,0),(.028,.004),(.028,.03),(.014,.038),(.014,.048),(.017,.05),(.012,.05),(.011,.037),(.025,.028),(.025,.004),(0,.004)],(-.06,.20,0),gl);cyl((-.06,.20,.013),.0245,.017,ik)
qu=mat('q',(.85,.83,.78),.7);pts=[(-.06+.07*u,.20+.12*u*u+.0,.012+.20*u) for u in np.linspace(0,1,14)];tube(pts,.0012,qu)
v=[];f=[]
for i in range(60):
    u=.3+.7*i/59;c=np.array((-.06+.07*u,.20+.12*u*u,.012+.20*u));w=.016*math.sin(math.pi*min(1,(u-.27)*1.25))**.6;d=np.array((.8,-.5,-.25));e=.0015*math.sin(i*2.3);v+=[tuple(c-d*w*.6+(0,0,.006+e)),tuple(c),tuple(c+d*(w+e)+(0,0,.004))]
    if i:k=3*i;f+=[(k-3,k-2,k+1,k),(k-2,k-1,k+2,k+1)]
mesh('fe',v,f,qu)
camera((-.02,-.40,.33),(.095,.02,.035),46,f=6.3,foc=(.08,-.01,.03));bg((.02,.03,.06),.3);render('book')
