import numpy as np,ctypes as ct,os
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import oid
from scipy.ndimage import gaussian_filter
HERE=os.path.dirname(os.path.abspath(__file__));R=ct.CDLL(HERE+'/rt.so');F=ct.c_float
P=lambda a:a.ctypes.data_as(ct.c_void_p);fa=lambda *a:np.array(np.concatenate([np.ravel(x) for x in a]),np.float32)
W,H=1920,1080
FN=lambda n,s:ImageFont.truetype(HERE+'/fonts/'+n+'.ttf',s)
norm=lambda v:v/(np.linalg.norm(v,axis=-1,keepdims=True)+1e-12)
def ease(x):x=np.clip(x,0,1);return x*x*x*(x*(6*x-15)+10)
def ramp(t,a,b):return float(ease((t-a)/(b-a)))
def win(t,a,b,f=.4):return float(np.clip((t-a)/f,0,1)*np.clip((b-t)/f,0,1))
def lerp(a,b,u):return np.asarray(a,float)*(1-u)+np.asarray(b,float)*u
def path(t,keys):
    # smooth camera path: keys [(t, vec)], monotone eased between keys
    if t<=keys[0][0]:return np.array(keys[0][1],float)
    for (a,x),(b,y) in zip(keys,keys[1:]):
        if t<b:return lerp(x,y,ramp(t,a,b))
    return np.array(keys[-1][1],float)
_tex={}
def srgb(x):x=np.clip(x,0,1);return np.where(x<.0031308,12.92*x,1.055*x**(1/2.4)-.055)
def lin(h):
    if isinstance(h,str):h=np.array([int(h[i:i+2],16)/255 for i in(1,3,5)])
    h=np.asarray(h,float);return np.where(h<.04045,h/12.92,((h+.055)/1.055)**2.4)
def tex(name,img=None):
    # img: uint8 HxWx3 (top row first) ; static textures cached by name
    if img is None:return _tex[name]
    img=np.ascontiguousarray(img[...,:3],np.uint8);id=_tex.get(name,-1);_tex[name]=R.rt_tex(id,img.shape[1],img.shape[0],P(img));return _tex[name]
class Scene:
    def __init__(s,env=((.10,.13,.17),(.05,.06,.075),(.02,.02,.022))):R.rt_reset();R.rt_env(P(fa(*env)))
    def envtex(s,img,g=1.):img=np.ascontiguousarray(img,np.uint8);R.rt_envtex(img.shape[1],img.shape[0],P(img),F(g))
    def light(s,c,at,w,h,e,vis=False):
        c=np.array(c,float);n=norm(np.array(at,float)-c);up=np.array([0,1,0.]) if abs(n[1])<.95 else np.array([1,0,0.]);u=norm(np.cross(up,n));v=np.cross(n,u);R.rt_light(P(fa(c,u*w/2,v*h/2,e)),int(vis))
    def mat(s,base=(.8,.8,.8),rough=.6,spec=.04,metal=0,trans=0,sheen=0,emit=(0,0,0),tex=-1,flags=0):return R.rt_mat(P(fa(base,[rough,spec,metal,trans,sheen],emit)),tex,flags)
    def mesh(s,m,mat):
        p,n,t=[m[k] for k in 'pnt'];p=np.ascontiguousarray(p,np.float32);n=np.ascontiguousarray(n,np.float32);t=np.ascontiguousarray(t,np.uint32);uv=m.get('uv');c=m.get('c')
        uv=None if uv is None else np.ascontiguousarray(uv,np.float32);c=None if c is None else np.ascontiguousarray(c,np.float32)
        R.rt_mesh(len(p),len(t),P(p),P(n),None if uv is None else P(uv),None if c is None else P(c),P(t),mat)
    def render(s,cam,spp=4,scale=.75,seed=1,b=3,dn=True):
        spp=int(os.environ.get('SPP',spp));scale=float(os.environ.get('SCALE',scale))
        R.rt_commit();w,h=int(W*scale),int(H*scale);a,l,n=[np.empty((h,w,3),np.float32) for _ in range(3)];c=fa(cam['eye'],cam['at'],cam.get('up',(0,1,0)),[np.radians(cam.get('fov',35)),cam.get('ap',0),cam.get('fd') or np.linalg.norm(np.array(cam['at'],float)-cam['eye'])])
        R.rt_render(P(c),w,h,spp,seed,b,P(a),P(l),P(n));return oid.denoise(a,l,n) if dn else a
def proj(cam,p):
    e=np.array(cam['eye'],float);w=norm(np.array(cam['at'],float)-e);u=norm(np.cross(w,np.array(cam.get('up',(0,1,0)),float)));v=np.cross(u,w);q=np.atleast_2d(p)-e;z=q@w;k=H/2/np.tan(np.radians(cam.get('fov',35))/2);return np.stack([W/2+q@u/z*k,H/2-q@v/z*k,z],1)
def aces(x):x=x*.8;return np.clip(x*(2.51*x+.03)/(x*(2.43*x+.59)+.14),0,1)
_vg=None
def finish(a,exp=1.,bloom=.06,grain=0,vig=.28):
    global _vg
    h,w=a.shape[:2]
    if bloom:
        s=np.minimum(a,12)[::4,::4];b=sum(gaussian_filter(s,(k,k,0)) for k in(2,6,18))/3;b=np.stack([np.asarray(Image.fromarray(b[...,i]).resize((w,h),2)) for i in range(3)],2);a=a*(1-bloom)+b*bloom*1.5
    a=srgb(aces(a*exp))
    if _vg is None or _vg.shape[0]!=h:
        y,x=np.mgrid[-1:1:h*1j,-1:1:w*1j];_vg=((x*x*.7+y*y*.5)[...,None]).astype(np.float32)
    a=a*(1-vig*_vg**1.4);im=Image.fromarray((np.clip(a,0,1)*255+.5).astype(np.uint8))
    if (w,h)!=(W,H):im=im.resize((W,H),Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.2,45,1))
    return im
IV=(246,238,222);AM=(255,176,64);CY=(120,214,232);DIM=(190,186,176)
class Over:
    def __init__(s,im):s.im=im.convert('RGBA')
    def text(s,xy,t,size=40,col=IV,a=1.,font='inter-latin-500-normal',anchor='mm',shadow=True,track=0):
        if a<=0.003:return
        l=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(l);f=FN(font,size)
        def put(dr,fill):
            if track:
                ws=[f.getlength(c)+track for c in t];x=xy[0]-(sum(ws)-track)/2
                for c,k in zip(t,ws):dr.text((x,xy[1]),c,font=f,fill=fill,anchor='lm');x+=k
            else:dr.text(tuple(xy),t,font=f,fill=fill,anchor=anchor)
        if shadow:
            m=Image.new('L',(W,H),0);put(ImageDraw.Draw(m),255);bb=m.getbbox()
            if bb:
                bb=(max(bb[0]-30,0),max(bb[1]-30,0),min(bb[2]+30,W),min(bb[3]+30,H));c=m.crop(bb).filter(ImageFilter.GaussianBlur(9)).point(lambda v:min(int(v*1.5*a*.75),190));sh=Image.new('RGBA',c.size,(6,8,12,255));sh.putalpha(c);s.im.alpha_composite(sh,bb[:2])
        put(d,tuple(col)+(int(255*min(a,1)),));s.im.alpha_composite(l)
    def line(s,p,col=IV,w=3,a=1.):
        if a<=0.003 or len(p)<2:return
        x=np.array(p,float);bb=[int(max(x[:,0].min()-w-4,0)),int(max(x[:,1].min()-w-4,0)),int(min(x[:,0].max()+w+4,W)),int(min(x[:,1].max()+w+4,H))]
        if bb[2]<=bb[0] or bb[3]<=bb[1]:return
        k=3;l=Image.new('L',((bb[2]-bb[0])*k,(bb[3]-bb[1])*k),0);ImageDraw.Draw(l).line([((q[0]-bb[0])*k,(q[1]-bb[1])*k) for q in x],fill=255,width=int(w*k),joint='curve');l=l.resize((bb[2]-bb[0],bb[3]-bb[1]),Image.LANCZOS).point(lambda v:int(v*a));c=Image.new('RGBA',l.size,tuple(col)+(255,));c.putalpha(l);s.im.alpha_composite(c,tuple(bb[:2]))
    def out(s):return np.asarray(s.im.convert('RGB'))
# ---------- meshes
def grid(P3,uv=None,flip=False,c=None,wrap=False):
    n,m=P3.shape[:2];i=np.arange(n*m).reshape(n,m);a,b,cc,d=i[:-1,:-1],i[1:,:-1],i[1:,1:],i[:-1,1:];t=np.concatenate([np.stack([a,b,cc],-1).reshape(-1,3),np.stack([a,cc,d],-1).reshape(-1,3)])
    if wrap:du=np.concatenate([P3[1:2]-P3[-2:-1],P3[2:]-P3[:-2],P3[1:2]-P3[-2:-1]])
    else:du=np.gradient(P3,axis=0)
    dv=np.gradient(P3,axis=1);N=norm(np.cross(dv,du)) if not flip else norm(np.cross(du,dv))
    o=dict(p=P3.reshape(-1,3),n=N.reshape(-1,3),t=t)
    if uv is not None:o['uv']=uv.reshape(-1,2)
    if c is not None:o['c']=c.reshape(-1,3)
    return o
def guv(n,m):u,v=np.meshgrid(np.linspace(0,1,n),np.linspace(0,1,m),indexing='ij');return np.stack([u,v],-1)
def vnorm(p,t):
    a,b,c=p[t[:,0]],p[t[:,1]],p[t[:,2]];f=np.cross(b-a,c-a);n=np.zeros_like(p)
    for i in range(3):
        for k in range(3):n[:,k]+=np.bincount(t[:,i],f[:,k],len(p))
    return norm(n)
def sphere(c,r,n=48,m=96):
    th,ph=np.meshgrid(np.linspace(0,np.pi,n),np.linspace(0,2*np.pi,m),indexing='ij');d=np.stack([np.sin(th)*np.sin(ph),np.cos(th),np.sin(th)*np.cos(ph)],-1);o=grid(np.array(c)+np.asarray(r)*d,np.stack([ph/2/np.pi,1-th/np.pi],-1));o['n']=norm(d/np.asarray(r)).reshape(-1,3);return o
def tube(p,r,k=10,caps=True):
    p=np.asarray(p,float);n=len(p);r=np.broadcast_to(np.asarray(r,float),(n,));t=norm(np.gradient(p,axis=0));a=np.cross(t[0],[0,1,0.] if abs(t[0][1])<.9 else [1,0,0]);A=[]
    for i in range(n):a=norm(a-t[i]*(a@t[i]));A.append(a)
    A=np.array(A);B=np.cross(t,A);q=np.linspace(0,2*np.pi,k+1);d=A[:,None]*np.cos(q)[None,:,None]+B[:,None]*np.sin(q)[None,:,None];o=grid(p[:,None]+d*r[:,None,None]);o['n']=d.reshape(-1,3)
    if caps:o=join([o,sphere(p[0],r[0],7,12),sphere(p[-1],r[-1],7,12)])
    return o
def join(ms):
    o=dict(p=[],n=[],t=[]);k=0;hc=any('c' in m for m in ms);hu=any('uv' in m for m in ms);C=[];U=[]
    for m in ms:
        o['p'].append(m['p']);o['n'].append(m['n']);o['t'].append(m['t']+k);k+=len(m['p']);C.append(m.get('c',np.ones((len(m['p']),3))));U.append(m.get('uv',np.zeros((len(m['p']),2))))
    o={a:np.concatenate(b) for a,b in o.items()}
    if hc:o['c']=np.concatenate(C)
    if hu:o['uv']=np.concatenate(U)
    return o
def box(c,s,r=.0):
    c=np.array(c,float);s=np.array(s,float)/2;ms=[]
    for ax in range(3):
        for sg in(-1,1):
            u,v=[(1,2),(2,0),(0,1)][ax];q=np.zeros((2,2,3));q[...,ax]=sg*s[ax];g=np.array([-1,1]);q[...,u]=(g*s[u])[:,None];q[...,v]=(g*s[v])[None];m=grid(q+c,guv(2,2));N=np.zeros(3);N[ax]=sg;m['n']=np.tile(N,(4,1));ms.append(m)
    return join(ms)
def plane(y,sx,sz,c=(0,0),rep=1):
    q=np.zeros((2,2,3));q[...,0]=np.array([-sx,sx])[:,None]+c[0];q[...,2]=np.array([-sz,sz])[None]+c[1];q[...,1]=y;m=grid(q,guv(2,2)*rep);m['n'][:]=(0,1,0);return m
def xf(m,A=np.eye(3),t=(0,0,0)):
    o=dict(m);o['p']=m['p']@np.asarray(A).T+np.array(t,float);o['n']=norm(m['n']@np.linalg.inv(np.asarray(A)));return o
def rot(ax,a):
    x,y,z=norm(np.array(ax,float));K=np.array([[0,-z,y],[z,0,-x],[-y,x,0]]);return np.eye(3)+np.sin(a)*K+(1-np.cos(a))*K@K
# ---------- noise + textures
def fnoise(h,w,beta=1.,seed=0,sx=1.,sy=1.,lo=0):
    r=np.random.default_rng(seed);fy=np.fft.fftfreq(h)[:,None]*h*sy;fx=np.fft.rfftfreq(w)[None]*w*sx;f=np.sqrt(fx*fx+fy*fy);f[0,0]=1;a=f**-beta;a[f<lo]=0;z=np.fft.irfft2(np.fft.rfft2(r.standard_normal((h,w)))*a,(h,w));return ((z-z.mean())/z.std()).astype(np.float32)
def u8(x):return (srgb(x)*255+.5).astype(np.uint8)
def wood(h=2048,w=2048,seed=3,dark='#2a1710',lite='#6b4127',boards=5):
    y=np.linspace(0,1,h)[:,None];o=np.zeros((h,w,3),np.float32);b=np.minimum((y*boards).astype(int),boards-1)
    for k in range(boards):
        q=(b[:,0]==k);n=fnoise(h,w,1.3,seed+k*7,sx=9,sy=.7);g=.5+.5*np.sin((n*1.7+y*26)*3.1);f=fnoise(h,w,.55,seed+k*7+1,sx=30,sy=1);v=np.clip(.45*g+.25+.11*f+.10*np.sin(k*2.4),0,1);o[q]=(lin(dark)*(1-v[...,None])+lin(lite)*v[...,None])[q]
    e=np.abs((y*boards+.5)%1-.5)/boards;e=np.where((y*boards<.3)|(y*boards>boards-.3),1,e);o*=np.clip(e/.0012,.12,1)[...,None];return u8(o)
