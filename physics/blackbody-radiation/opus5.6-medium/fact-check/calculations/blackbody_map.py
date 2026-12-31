# Is the real sky map the right way round in the blackbody film's afterglow shot (3:27 to 3:33)?
# Places NASA's WMAP W-band map (a different satellite) on the film's sky dome in all 48 orientations, projects it through
# the film's camera (at the centre, looking outward) and compares it with the colours in the frame. Directions within 15 degrees
# of the Milky Way are left out, because the galaxy itself outshines the afterglow there in the WMAP map.
# usage: python blackbody_map.py <folder with 210.png (1920x1080 frame at 210 s)> <wmap_band_iqumap_r9_7yr_W_v4_udgraded32.fits> <folder with px.png ... nz.png>
import sys,itertools,numpy as np,healpy as hp
from PIL import Image
from scipy.ndimage import gaussian_filter as gf
u=210-(207.421-.35);y0=.5+u*.035;f=np.array([np.cos(y0),.18,np.sin(y0)]);f/=np.linalg.norm(f)      # from s_data.js
r=np.cross(f,[0,1,0]);r/=np.linalg.norm(r);up=np.cross(r,f);k=np.tan(np.radians(26))
im=np.array(Image.open(sys.argv[1]+'/210.png').convert('RGB')).astype(float);w=gf((im[...,0]-im[...,2])/(im.sum(2)+30),18.)
def at(W):
    q=W@np.stack([r,up,f]).T;z=q[:,2];x=960+540*q[:,0]/z/k;y=540-540*q[:,1]/z/k;ok=(z>0)&(x>5)&(x<1914)&(y>5)&(y<930);return w[y[ok].astype(int),x[ok].astype(int)],ok
n=np.random.default_rng(1).normal(size=(200000,3));n/=np.linalg.norm(n,axis=1)[:,None]
m=hp.read_map(sys.argv[2]);m=np.where(np.abs(m)>1e10,hp.UNSEEN,m);g=n[np.abs(n[:,2])>np.sin(np.radians(15))];val=hp.get_interp_val(m,np.arccos(g[:,2]),np.arctan2(g[:,1],g[:,0]));res=[]
for p in itertools.permutations(range(3)):
    for sg in itertools.product((1,-1),repeat=3):
        Q=np.zeros((3,3));Q[range(3),p]=sg;a,ok=at(g@Q.T);res.append((np.corrcoef(a,val[ok])[0,1],round(np.linalg.det(Q)),p,sg,ok.sum()))
res.sort(key=lambda r:-r[0]);print('sky seen from inside, "afterglow of the Big Bang, tiny differences exaggerated" (3:30)')
for r_ in res[:4]:print('   correlation %.2f  %s  axes %s signs %s  (%d points)'%(r_[0],'right way round' if r_[1]>0 else 'MIRRORED',*r_[2:]))
F={k_:gf(np.array(Image.open(f'{sys.argv[3]}/{k_}.png').convert('L')).astype(float),9) for k_ in('px','nx','py','ny','pz','nz')}
def samp(D):   # OpenGL cube lookup
    x,y,z=D.T;a=np.abs(D);m=a.argmax(1);o=np.zeros(len(D))
    for ax,sg,n in((0,1,'px'),(0,-1,'nx'),(1,1,'py'),(1,-1,'ny'),(2,1,'pz'),(2,-1,'nz')):
        k=(m==ax)&(np.sign(D[:,ax])==sg);A=a[k,ax]
        sc={'px':-z,'nx':z,'py':x,'ny':x,'pz':x,'nz':-x}[n][k]/A;tc={'px':-y,'nx':-y,'py':z,'ny':-z,'pz':-y,'nz':-y}[n][k]/A
        o[k]=F[n][((tc+1)/2*1023).astype(int),((sc+1)/2*1023).astype(int)]
    return o
a,ok=at(n);print('   film map file against the frame: x reversed in the lookup %.2f, not reversed %.2f'%tuple(np.corrcoef(a,samp(n[ok]*[q,1,1]))[0,1] for q in(-1,1)))
