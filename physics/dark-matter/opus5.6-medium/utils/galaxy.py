import numpy as np,ctypes,os
from scipy.ndimage import map_coordinates
from eng import *
_L=ctypes.CDLL('./splat.so')
def splat(A,img=None,sort=1):
    A=np.ascontiguousarray(A,'f4')
    if img is None: img=np.zeros((H,W,3),'f4')
    _L.splat(A.ctypes.data_as(ctypes.c_void_p),len(A),img.ctypes.data_as(ctypes.c_void_p),W,H,int(sort));return img
def put(img):
    a=np.ones((H,W,4),'f2');a[...,:3]=np.clip(img[::-1],0,6e4);hdr.write(a.tobytes())
def clear(): hdr.write(np.zeros((H,W,4),'f2').tobytes())
def field(n,beta,seed,rep=1):
    r=np.random.default_rng(seed);k=np.hypot(*np.meshgrid(np.fft.fftfreq(n),np.fft.fftfreq(n)));k[0,0]=1
    f=np.fft.ifft2(np.fft.fft2(r.normal(size=(n,n)))*k**(-beta/2)*(k>1.5/n)).real;return (f/f.std()).astype('f4')
N1=field(1024,2.4,1);N2=field(1024,2.0,2);N3=field(1024,2.6,5)
def smp(f,u,v): return map_coordinates(f,[np.mod(u,1)*1024,np.mod(v,1)*1024],order=1,mode='grid-wrap')
NM=20000;_mm={}
def run(k):
    if k not in _mm: s=os.path.getsize(f'cache/gal{k}.f16')//(320000*6);_mm[k]=np.memmap(f'cache/gal{k}.f16','f2','r',shape=(s,320000,3))
    return _mm[k]
def pos(k,t): # t in Myr, snapshots every 8; cubic (Catmull-Rom) in time
    M=run(k);f=np.clip(t/8,0,len(M)-1.001);i=int(f);u=f-i;g=lambda j:M[min(max(j,0),len(M)-1),NM:].astype('f4')
    if u<1e-6: return g(i)
    a,b,c,d=g(i-1) if i>0 else 2*g(0)-g(1),g(i),g(i+1),g(i+2);return b+.5*u*(c-a+u*(2*a-5*b+4*c-d+u*(3*(b-c)+d-a)))
PIT=np.tan(np.radians(17.))
def arms(P,rot):
    """trailing two-arm pattern + weak four-arm, dust on the inner edge, all in the pattern frame"""
    r=np.hypot(P[:,0],P[:,1])+1e-3;th=np.arctan2(P[:,1],P[:,0])-rot;ph=th+np.log(r/3)/PIT
    lr=np.log(r)*.9;wob=.38*smp(N1,lr*.35,th/(2*np.pi))
    c=ph+wob;A=np.exp(4.2*(np.cos(2*c)-1))+.38*np.exp(5.*(np.cos(2*c+2.3)-1))*np.clip((r-3)/4,0,1)
    dst=np.exp(9*(np.cos(2*c+.62)-1))+.5*np.exp(9*(np.cos(2*c+2.7)-1))*np.clip((r-3)/4,0,1)
    n=smp(N2,ph/(2*np.pi)*1.,lr*.8+.3);cl=smp(N3,P[:,0]*np.cos(rot)/44+P[:,1]*np.sin(rot)/44,-P[:,0]*np.sin(rot)/44+P[:,1]*np.cos(rot)/44)
    env=np.clip((r-.8)/2.2,0,1)*np.clip((23-r)/9,0,1)
    return r,A*env*np.exp(.6*n+.35*cl-.1)*1.25,(dst*.95+.16)*env*np.clip(.55+.8*n-.3*cl,0,1.8)
_r=np.random.default_rng(11);NT=300000
RND=_r.random((NT,4)).astype('f4')
i0=0;ROLE={}
for nm,n in(('old',52000),('blue',26000),('hii',9000),('dust',42000),('pt',171000)): ROLE[nm]=slice(i0,i0+n);i0+=n
_w0=None
def particles(k,t,frozen=False,omega=-1):
    """k: 0 visible matter only, 1 with halo. returns (P, r_kpc, rgb, ext)"""
    global _w0
    P=pos(k,t)
    if frozen:
        if _w0 is None: _w0=arms(pos(0,0),0.)
        r,A,D=_w0
    else: r,A,D=arms(P,t*.0112) # pattern speed 11 km/s/kpc
    out=[]
    s=ROLE['old'];q=RND[s];rr=r[s];w=np.clip(rr/9,0,1)[:,None]
    col=(np.array([1.,.72,.42])*(1-w)+np.array([.46,.58,1.])*w)*(.0008+.0040*A[s]**1.2+.0034*np.exp(-rr/2.6))[:,None]*(.6+.8*q[:,:1]);col*=(1+3.0*np.exp(-rr/.9))[:,None]*np.clip((26-rr)/16,0,1)[:,None]
    out.append((P[s],.45+.75*q[:,1]*np.clip(rr/6,.45,1.3),col,np.zeros(len(rr))))
    s=ROLE['blue'];q=RND[s];b=np.clip(A[s]-.35,0,3)*(.15+q[:,0]**5*3.2)
    out.append((P[s],.07+.30*q[:,1]**3,np.array([.26,.46,1.])*(b*.16)[:,None],np.zeros(len(b))))
    s=ROLE['hii'];q=RND[s];b=np.clip(A[s]-.8,0,2)*(q[:,0]>.86)*(.4+q[:,1])
    out.append((P[s],.13+.18*q[:,2],np.array([1.,.16,.26])*(b*.42)[:,None],np.zeros(len(b))))
    s=ROLE['dust'];q=RND[s];e=np.clip(D[s]*.42,0,.6)*(.4+.9*q[:,0]);Pd=P[s].copy();
    out.append((Pd,0.12+.30*q[:,1],np.zeros((len(e),3)),e))
    s=ROLE['pt'];q=RND[s];w=np.clip(A[s]*.5,0,1)[:,None];b=(.012+.16*q[:,0]**5)*(.25+1.6*A[s])
    out.append((P[s],np.zeros(len(b)),(np.array([1.,.80,.60])*(1-w)+np.array([.62,.76,1.])*w)*b[:,None],np.zeros(len(b))))
    return tuple(np.concatenate([o[i] for o in out]) for i in range(4))
def proj(cam,P,rk,col,ext,gain=1.,zoomref=None):
    xy,z=cam(P);s=cam.f/z;m=(xy[:,0]>-200)&(xy[:,0]<W+200)&(xy[:,1]>-200)&(xy[:,1]<H+200)&(z>.1)&((ext>.004)|(col.max(1)>1e-4))
    r=rk*s;isp=rk==0;c=col*gain
    # sprites keep surface brightness; points fade with distance so that brightness per area is constant
    pf=np.clip((s/24.)**1.,.2,1.6);c=np.where(isp[:,None],c*pf[:,None],c)
    small=(~isp)&(r<1.7);c=np.where(small[:,None],c*((np.maximum(r,.2)/1.7)**2)[:,None],c);r=np.where(small,1.7,r)
    return np.c_[xy,z,r,c,ext][m]
_s=np.random.default_rng(4);_d=_s.normal(size=(2600,3));_d/=np.linalg.norm(_d,axis=1)[:,None];_b=.02+.5*_s.random(2600)**9*3;_t=_s.random((2600,1))
_sc=(np.array([1,.78,.55])*(1-_t)+np.array([.65,.8,1.])*_t)*_b[:,None]
def sky(cam,gain=1.):
    xy,z=cam(cam.pos+_d*1e3);m=z>1;n=m.sum();r=np.where(_b[m]>.25,2.2,1.)
    return np.c_[xy[m],np.full(n,1e9),r,_sc[m]*gain,np.zeros(n)]
