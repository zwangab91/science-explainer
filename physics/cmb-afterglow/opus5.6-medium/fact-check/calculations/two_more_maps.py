# Are the real microwave skies the right way round in "Moving at the Speed of Light" (3:29) and "Hawking Radiation" (2:46)?
# Speed of light: reference = NASA's WMAP W-band map itself, read with healpy (galactic coordinates). Hawking: reference = the
# Planck cube map, read in the orientation that handed.py found against WMAP: galactic (x,y,z) sits at cube direction (x,-z,-y).
# usage: python two_more_maps.py <folder with ls209.5.png and hr166.png (1920x1080 frames)> <wmapV_9yr.png> <libbh.so built from the Hawking film's bh.c> <folder with px.png ... nz.png> <wmap_band_iqumap_r9_7yr_W_v4_udgraded32.fits>
import sys,os,itertools,math,ctypes as C,numpy as np
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'afterglow_map.py')).read();exec(src.split('shots=[]')[0])
def planck(sm):
    F={k:gf(np.array(Image.open(f'{sys.argv[4]}/{k}.png').convert('L')).astype(float),sm) for k in('px','nx','py','ny','pz','nz')}
    ns={'np':np,'F':F};exec('def samp'+src.split('def samp')[1].split('RAD=')[0],ns)
    return lambda g:ns['samp'](np.stack([g[:,0],-g[:,2],-g[:,1]],1))
ALL=[(p,sg) for p in itertools.permutations(range(3)) for sg in itertools.product((1,-1),repeat=3)]
def mat(p,sg):Q=np.zeros((3,3));Q[range(3),p]=sg;return Q
def show(name,res):
    res.sort(key=lambda r:-r[0]);print(name)
    for r in res[:3]:print('   correlation %.2f  %s  axes %s signs %s  (%d points)'%(r[0],'right way round' if r[1]>0 else 'MIRRORED',*r[2:]))
def frame(n):f=np.array(Image.open(f'{sys.argv[1]}/{n}.png').convert('RGB')).astype(float);return f,(f[...,0]-f[...,2])/(f.sum(2)+30)
# 1. Speed of light (the film runs 3.6 s behind its cue list because of the title): the ship at rest, looking at Orion's belt, turned by 36 degrees, stars in equatorial axes
ra,de=5.6*np.pi/12,-np.pi/180;fw=np.array([np.cos(de)*np.cos(ra),np.cos(de)*np.sin(ra),np.sin(de)]);rt=np.cross(fw,[0,0,1.]);rt/=np.linalg.norm(rt);up=np.cross(rt,fw)
a=-math.radians(36);rt,up=rt*np.cos(a)+up*np.sin(a),up*np.cos(a)-rt*np.sin(a)
x_=(209.5-3.6-201.452)/(204.452+.72*10.892-201.452);zz=1.75-.75*x_*x_*(3-2*x_);c=(np.zeros(3),np.stack([rt,up,fw]),540/(960*zz))
f,w=frame('ls209.5');w=gf(w,4.)
import healpy as hp
m=hp.read_map(sys.argv[5]);m=hp.smoothing(np.where(np.abs(m)>1e10,hp.UNSEEN,m),fwhm=np.radians(2.5));g=np.random.default_rng(1).normal(size=(100000,3));g/=np.linalg.norm(g,axis=1)[:,None]
val=np.tanh(3*hp.get_interp_val(m,np.arccos(g[:,2]),np.arctan2(g[:,1],g[:,0]))/m[np.abs(hp.pix2vec(32,np.arange(12288))[2])>.3].std()/6);E=g@M;res=[]        # M turns equatorial into galactic, so g@M is equatorial
for p,sg in ALL:
    Q=mat(p,sg);x,y,ok=project(E@Q.T,c);ok&=(x>5)&(x<1914)&(y>5)&(y<960)
    if ok.sum()>2000:res.append((np.corrcoef(w[y[ok].astype(int),x[ok].astype(int)],val[ok])[0,1],round(np.linalg.det(Q)),p,sg,ok.sum()))
show('Moving at the Speed of Light, "the real microwave sky, mapped by NASA\'s WMAP" (3:29). True position = axes (0, 1, 2) signs (1, 1, 1)',res)
# 2. Hawking: the sky bent around the hole. The film's own ray tracer places the WMAP sky in the same view, in all 48 orientations
L=C.CDLL(os.path.abspath(sys.argv[3]));F=C.POINTER(C.c_float);D=C.POINTER(C.c_double)
class P(C.Structure):_fields_=[('W',C.c_int),('H',C.c_int),('ss',C.c_int)]+[(k,C.c_double) for k in('r','lat','lon')]+[('rain',C.c_int)]+[(k,C.c_double) for k in('pitch','yaw','roll','fov','t','expo','disc','sky','star','discT','tw')]+[('dbg',C.c_int)]
def R(ax,t):m=np.eye(3);i,j=[(1,2),(2,0),(0,1)][ax];m[i,i]=m[j,j]=math.cos(t);m[i,j]=-math.sin(t);m[j,i]=math.sin(t);return m
sr=np.ascontiguousarray(R(2,.4)@R(1,.9)@R(0,.5));bb=np.ones((2048,3),np.float32);L.set_bb(bb.ctypes.data_as(F));L.set_skyrot(sr.ctypes.data_as(D))
k=(166-153.16)/(181.-153.16);WW,HH=640,360
def render(tex):
    t=np.ascontiguousarray(np.repeat(tex[...,None],3,2),np.float32);l=np.ascontiguousarray(t.reshape(64,8,128,8,3).mean((1,3)),np.float32)
    L.set_tex(t.ctypes.data_as(F),1024,512,l.ctypes.data_as(F),128,64);o=np.zeros((HH,WW,4),np.float32)
    p=P(W=WW,H=HH,ss=1,r=44,lat=.03+.07*k,lon=0,rain=0,pitch=math.radians(-1.5),yaw=math.radians(1-2*k),roll=0,fov=math.radians(44),t=0,expo=1,disc=0,sky=1,star=0,discT=3750,tw=0,dbg=0)
    L.render(C.byref(p),o.ctypes.data_as(F));return o[...,0]
lon=(.5-(np.arange(1024)+.5)/1024)*2*np.pi;lat=(.5-(np.arange(512)+.5)/512)*np.pi;lo,la=np.meshgrid(lon,lat);d=np.stack([np.cos(la)*np.cos(lo),np.cos(la)*np.sin(lo),np.sin(la)],-1)
f,_=frame('hr166');h=f[...,0]+f[...,1];h=h.reshape(360,3,640,3).mean((1,3));h=gf(h,1.)-gf(h,20)
yy,xx=np.mgrid[0:HH,0:WW];rad=np.hypot(xx-319,yy-159);clear=(rad>100)&(yy>48)&(yy<270);res=[]   # keep clear of the hole and the printed text
ref=planck(2.);dd=d.reshape(-1,3)
for p,sg in ALL:
    Q=mat(p,sg);z=render(ref(dd@Q).reshape(512,1024));z=gf(z,1.)-gf(z,20)
    res.append((np.corrcoef(z[clear],h[clear])[0,1],round(np.linalg.det(Q)),p,sg,clear.sum()))
show('Hawking Radiation, sky bent around the black hole (2:46)',res)
