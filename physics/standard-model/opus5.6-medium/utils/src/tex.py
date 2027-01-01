# textures: case top (velvet, brass plates), lid lining, walnut
import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from scipy.ndimage import gaussian_filter,map_coordinates
rng=np.random.default_rng(4)
def noise(n,s): 
    a=gaussian_filter(rng.standard_normal((n,n)),s,mode='wrap');return (a-a.mean())/a.std()
def wood(n=2048,warp=30,seed=1):
    y,x=np.mgrid[0:n,0:n].astype(float)
    w=noise(n,(18,160))*1.0;w2=noise(n,(5,90));f=noise(n,(.7,26));p=noise(n,(.8,9))
    v=y/n*2*np.pi*9+w*2.1+w2*.35
    g=.5+.5*np.sin(v);g=g**1.7
    pores=np.clip(p-1.25,0,1)
    t=.42*g+.26*(f*.22+.5)+.2*(w2*.2+.5)
    c0=np.array([.052,.022,.010]);c1=np.array([.27,.125,.055])
    im=c0+(c1-c0)*np.clip(t,0,1)[...,None]**1.3
    im*=(1-.55*pores)[...,None]
    return np.dstack([im,np.clip(.35+.25*g-.3*pores+f*.03,0,1)]).astype('f4')
np.save('cache/wood.npy',np.maximum(wood(),.001).astype('f2'))
S=100;W,H=int(27.6*S),int(18.6*S)
fnt=lambda f,s:ImageFont.truetype(f'../fonts/{f}.ttf',s)
CX=[-10.4,-6.2,-2.0,3.6,9.7];RZ=[-6.7,-2.72,1.26,5.24]
N=[['up','charm','top'],['down','strange','bottom'],['electron','muon','tau'],['electron neutrino','muon neutrino','tau neutrino']]
F=['gluon','photon','W','Z']
met=Image.new('L',(W,H),0);dk=Image.new('L',(W,H),0);dm=ImageDraw.Draw(met);dd=ImageDraw.Draw(dk)
P=lambda x,z:((x+13.8)*S,(z+9.3)*S)
def plate(x,z,s,w=3.5,h=.78,fs=54):
    cx,cy=P(x,z+1.92);r=[cx-w*S/2,cy-h*S/2,cx+w*S/2,cy+h*S/2]
    dm.rounded_rectangle(r,14,fill=255);dd.rounded_rectangle([r[0]+7,r[1]+7,r[2]-7,r[3]-7],9,outline=120,width=2)
    f=fnt('cormorant-garamond-latin-600-normal',fs)
    while f.getlength(s)>w*S-34: fs-=1;f=fnt('cormorant-garamond-latin-600-normal',fs)
    dd.text((cx,cy-2),s,font=f,fill=255,anchor='mm')
    for sx in(-1,1):
        pass
def ring(x,z,r=1.36,w=6):
    cx,cy=P(x,z);dm.ellipse([cx-r*S-w,cy-r*S-w,cx+r*S+w,cy+r*S+w],outline=255,width=w+4)
for r in range(4):
    for c in range(3): plate(CX[c],RZ[r],N[r][c]);ring(CX[c],RZ[r])
    plate(CX[3],RZ[r],F[r]);ring(CX[3],RZ[r])
plate(CX[4],-.1,'Higgs');ring(CX[4],-.1)
for x in(.8,6.65):
    a=P(x,-8.6);b=P(x,8.6);dm.line([a,b],fill=235,width=4)
dm.rounded_rectangle([18,18,W-18,H-18],20,outline=235,width=4)
def out(met,dk,base,name,sz):
    n=rng.standard_normal((sz[1],sz[0]));n=gaussian_filter(n,1.0);n/=n.std();m2=gaussian_filter(rng.standard_normal((sz[1]//8+1,sz[0]//8+1)),6);m2/=m2.std();m2=np.kron(m2,np.ones((8,8)))[:sz[1],:sz[0]]
    v=np.array(base)*(1+.22*n+.10*gaussian_filter(m2,4))[...,None]
    m=np.asarray(met)/255.;d=np.asarray(dk)/255.
    bn=gaussian_filter(rng.standard_normal((sz[1],sz[0])),(.6,30));bn/=bn.std()
    b=np.array([.80,.52,.20])*(1+.07*bn)[...,None]*(1-.985*d)[...,None]
    c=v*(1-m)[...,None]+b*m[...,None];mm=m*(1-.9*d)
    np.save(name,np.maximum(np.dstack([c,mm]),0).astype('f2'))
VEL=[.012,.030,.052]
out(met,dk,VEL,'cache/top.npy',(W,H))
# lid lining  (27.6 x 18.6): gold-stamped title
met=Image.new('L',(W,H),0);dk=Image.new('L',(W,H),0);d=ImageDraw.Draw(met)
d.rounded_rectangle([18,18,W-18,H-18],20,outline=235,width=4);d.rounded_rectangle([60,60,W-60,H-60],14,outline=200,width=2)
f=fnt("cormorant-garamond-latin-500-normal",285);d.text((W/2,H*.40),'The Standard Model',font=f,fill=255,anchor='mm')
f=fnt('cormorant-garamond-latin-500-italic',150);d.text((W/2,H*.62),'what everything is made of',font=f,fill=235,anchor='mm')
d.line([(W/2-260,H*.515),(W/2+260,H*.515)],fill=235,width=4)
out(met,dk,VEL,'cache/lid.npy',(W,H))
