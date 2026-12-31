import ctypes as ct,numpy as np,os
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from scipy.ndimage import gaussian_filter
from oid import denoise
_l=ct.CDLL('./pt.so');fp=np.ctypeslib.ndpointer('f4',flags='C');I=ct.c_int
_l.render.argtypes=[I]*6+[fp,fp,I,I,fp,I,fp,I,fp,fp,I,fp,I,I,fp,I,fp,fp,fp];_l.render.restype=None
def fnt(n,s): return ImageFont.truetype('fonts/'+n+'.ttf',s)
def coin_tex(ch,n=640):
    S=n*2;c=S/2;y,x=np.mgrid[0:S,0:S];r=np.hypot(x-c,y-c)/c;th=np.arctan2(y-c,x-c)
    h=np.where(r>.93,1.,0.)*.9
    bead=np.zeros((S,S))
    for k in range(72):
        a=2*np.pi*k/72;d=np.hypot(x-c-c*.875*np.cos(a),y-c-c*.875*np.sin(a))/(c*.024);bead=np.maximum(bead,np.sqrt(np.clip(1-d*d,0,1)))
    im=Image.new('L',(S,S));d=ImageDraw.Draw(im);f=fnt('cormorant-garamond-latin-600-normal',int(S*.80));b=d.textbbox((0,0),ch,font=f);d.text((c-(b[0]+b[2])/2,c-(b[1]+b[3])/2),ch,font=f,fill=255)
    L=np.asarray(im)/255.
    # laurel leaves either side
    lv=Image.new('L',(S,S));dd=ImageDraw.Draw(lv)
    for sgn in(-1,1):
        for k in range(9):
            a=np.pi/2+sgn*(.24+k*.16);R=c*.70
            for off in(-.075,.075):
                px=c+(R+off*c)*np.cos(a);py=c+(R+off*c)*np.sin(a);t=a+sgn*(np.pi/2)+(.55 if off>0 else -.55)*-sgn
                pts=[]
                for q in np.linspace(0,2*np.pi,24): u=.075*c*np.cos(q);w=.026*c*np.sin(q)*(1-.3*np.cos(q));pts.append((px+u*np.cos(t)-w*np.sin(t),py+u*np.sin(t)+w*np.cos(t)))
                dd.polygon(pts,fill=255)
    lv=np.asarray(lv)/255.;h=h+bead*.55+gaussian_filter(L,2.5)*1.0+gaussian_filter(lv,3)*.55
    h=gaussian_filter(h,1.6);occ=np.clip(1-1.6*np.clip(gaussian_filter(h,14)-h,0,1),.25,1);occ=occ*(.16+.84*np.clip(gaussian_filter(L,3)*1.3+(r>.92)+bead*.5+gaussian_filter(lv,3)*.6,0,1))
    f=lambda a:np.asarray(Image.fromarray(a.astype('f4')).resize((n,n),Image.LANCZOS))
    return np.stack([f(h),f(occ)],-1).astype('f4').copy()
def cached(name,fn):
    p=f'cache/{name}.npy'
    if not os.path.exists(p): np.save(p,fn())
    return np.load(p)
CH=cached('coinH',lambda:coin_tex('H'));CT=cached('coinT',lambda:coin_tex('T'))
EYE=np.eye(3)
def rot(ax,a):
    ax=np.asarray(ax,float);ax=ax/np.linalg.norm(ax);K=np.array([[0,-ax[2],ax[1]],[ax[2],0,-ax[0]],[-ax[1],ax[0],0]]);return np.eye(3)+np.sin(a)*K+(1-np.cos(a))*K@K
def prim(ty,mat,c,d,col=(1,1,1),ro=.3,R=EYE,ex=()):
    """R columns = local axes in world"""
    e=list(ex)+[0]*(7-len(ex));return np.array([ty,mat,*c,*np.asarray(R).T.ravel(),*d,*col,ro,*e],'f4')
YUP=np.array([[1,0,0],[0,0,1],[0,-1,0]],float) # local z -> world y ; local x->x, local y -> -z (away from viewer = up on screen)
YUP=np.stack([np.array([1,0,0.]),np.array([0,0,-1.]),np.array([0,1,0.])],1)
def cam(pos,tgt,fov,ap=0.,foc=None,clamp=12):
    p=np.array(pos,float);f=np.array(tgt,float)-p;dist=np.linalg.norm(f);f/=dist;r=np.cross(f,(0,1,0));r/=np.linalg.norm(r);u=np.cross(r,f)
    return np.array([*p,*r,*u,*f,1/np.tan(np.radians(fov/2)),foc or dist,ap,clamp],'f4')
def proj(c,P,W=1920,H=1080):
    q=np.asarray(P,float)-c[:3];x,y,z=q@c[3:6],q@c[6:9],q@c[9:12];return W/2+x/z*c[12]*H/2,H/2-y/z*c[12]*H/2,z
DT=np.zeros((2,2,3),'f4')
def render(c,prims,lights,glows,envc,mode,spp=4,seed=0,W=1920,H=1080,tex=None,dn=True):
    pr=np.ascontiguousarray(prims,'f4')
    if pr.ndim==2: pr=pr[None]
    li=np.ascontiguousarray(lights,'f4').reshape(-1,13);gl=np.ascontiguousarray(glows,'f4').reshape(-1,11) if len(glows) else np.zeros((1,11),'f4');ng=len(glows);tx=DT if tex is None else tex
    o=np.zeros((H,W,3),'f4');a=o.copy();n=o.copy()
    _l.render(W,H,0,H,spp,seed+1,c,pr,pr.shape[1],pr.shape[0],li,len(li),gl,ng,CH,CT,CH.shape[0],tx,tx.shape[1],tx.shape[0],np.asarray(envc,'f4'),mode,o,a,n)
    bad=~np.isfinite(o).all(-1)|(o.max(-1)>1e4)
    if bad.any(): o[bad]=0;a[~np.isfinite(a)]=0;n[~np.isfinite(n)]=0
    return denoise(o,a,n) if dn else o
def light(c,u,v,e,vis=0): return [*c,*u,*v,*e,vis]
def glow(c,ax,s1,s2,e): ax=np.asarray(ax,float);ax=ax/np.linalg.norm(ax);return [*c,*ax,s1,s2,*e]
