# Is the real sky map the right way round in the afterglow film's own frames?
# For each shot, places the printed WMAP 9-year sky on the film's ball or sky dome in all 48 orientations, projects it
# through the film's camera, and compares it with the colours in the frame.
# Last line per shot: the film's own map file, looked up directly, against the frame. It checks the camera geometry used here.
# usage: python afterglow_map.py <folder with 196.5.png, 214.png, 228.6.png (1920x1080 frames at those seconds)> <wmapV_9yr.png> <folder with px.png ... nz.png> [radius of the sky dome]
import sys,itertools,numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter as gf
im=np.array(Image.open(sys.argv[2]).convert('RGB')).astype(float); s=im.sum(2)+1; sig=(im[...,0]+im[...,1]-im[...,2])/s
M=np.array([[-0.0548755604,-0.8734370902,-0.4838350155],[0.4941094279,-0.4448296300,0.7469822445],[-0.8676661490,-0.1980763734,0.4559837762]])
V=[];S=[]
for cx,ra0 in((139.5,0.),(410.,180.)):          # the WMAP picture: two half skies, seen from inside, east to the left
    r=133.;y,x=np.mgrid[0:343,0:550];X=(x-cx)/r;Y=-(y-171.5)/r;ok=(X**2+Y**2<.80)&(s>90)
    g=gf(np.where(ok,sig,0),2.)/np.maximum(gf(ok*1.,2.),.2)
    X,Y,g=X[ok],Y[ok],g[ok];Z=np.sqrt(1-X*X-Y*Y);d=np.stack([Z,-X,Y],1)
    a=np.radians(ra0);R=np.array([[np.cos(a),-np.sin(a),0],[np.sin(a),np.cos(a),0],[0,0,1]])
    v=(d@R.T)@M.T;k=np.abs(v[:,2])>.45;V.append(v[k]);S.append(g[k])
V=np.concatenate(V);S=np.concatenate(S)          # galactic directions (right-handed) and WMAP colour
def ss(a,b,x):t=min(max((x-a)/(b-a),0),1);return t**3*(t*(6*t-15)+10)
lerp=lambda a,b,t:a+(b-a)*t
def rot(rx,ry):
    c,s_=np.cos(rx),np.sin(rx);A=np.array([[1,0,0],[0,c,-s_],[0,s_,c]]);c,s_=np.cos(ry),np.sin(ry);return A@np.array([[c,0,s_],[0,1,0],[-s_,0,c]])
def cam(P,Q,fov):
    f=(Q-P)/np.linalg.norm(Q-P);r=np.cross(f,[0,1,0]);r/=np.linalg.norm(r);return P,np.stack([r,np.cross(r,f),f]),np.tan(np.radians(fov/2))
def project(W,c):
    q=(W-c[0])@c[1].T;z=q[:,2];return 960+540*q[:,0]/z/c[2],540-540*q[:,1]/z/c[2],z>0
L26,L28,L30,L31=189.167,210.803,223.579,236.549   # start times of the spoken lines, from timeline.json
shots=[]
t=196.5;u=t-(L26-.45);shots.append(('ball seen from outside, "real data" (3:16)',t,rot(.28,.6+u*.13),cam(np.array([0,0,3.95]),np.zeros(3),36),True))
t=214.;u=t-(L28-.1);shots.append(('ball seen from outside, "this picture: 19 hours old" (3:34)',t,rot(.18,3.4+u*.10),cam(np.array([0,-.28,4.6-.05*u]),np.array([0,-.28,0]),36),True))
t=228.6;u=t-(L30-.45);E=L31-.55-(L30-.45);k=ss(-2,E+2,u)
shots.append(('sky seen from the ground, "if your eyes could see it" (3:49)',t,np.eye(3),cam(np.array([lerp(12.5,10,k),1.4,lerp(25,22.5,k)]),np.array([lerp(1,.4,k),lerp(8.6,7.6,k),0]),46),False))
F={k:gf(np.array(Image.open(f'{sys.argv[3]}/{k}.png').convert('L')).astype(float),4) for k in('px','nx','py','ny','pz','nz')}
def samp(D):   # OpenGL cube lookup
    x,y,z=D.T;a=np.abs(D);m=a.argmax(1);o=np.zeros(len(D))
    for ax,sg,n in((0,1,'px'),(0,-1,'nx'),(1,1,'py'),(1,-1,'ny'),(2,1,'pz'),(2,-1,'nz')):
        k=(m==ax)&(np.sign(D[:,ax])==sg);A=a[k,ax]
        sc={'px':-z,'nx':z,'py':x,'ny':x,'pz':x,'nz':-x}[n][k]/A;tc={'px':-y,'nx':-y,'py':z,'ny':-z,'pz':-y,'nz':-y}[n][k]/A
        o[k]=F[n][((tc+1)/2*1023).astype(int),((sc+1)/2*1023).astype(int)]
    return o
RAD=float(sys.argv[4]) if len(sys.argv)>4 else 900.   # radius of the sky dome in the film's scene
for name,t,R,c,ball in shots:
    f=np.array(Image.open(f'{sys.argv[1]}/{t:g}.png').convert('RGB')).astype(float)
    if ball:w=(f[...,0]-f[...,2])/(f.sum(2)+30);w=gf(w,5.)
    else:w=f.sum(2);w=gf(w,9.)-gf(w,120.)
    res=[]
    for p in itertools.permutations(range(3)):
        for sg in itertools.product((1,-1),repeat=3):
            Q=np.zeros((3,3));Q[range(3),p]=sg;n=(V@Q.T)@R.T;W=n*(1. if ball else RAD);x,y,ok=project(W,c)
            if ball:ok&=np.einsum('ij,ij->i',n,c[0]-W)>.35*np.linalg.norm(c[0]-W,axis=1)
            ok&=(x>5)&(x<1914)&(y>5)&(y<(1075 if ball else 380))
            m=ok.sum()
            if m<400:continue
            a=w[y[ok].astype(int),x[ok].astype(int)];res.append((np.corrcoef(a,S[ok])[0,1],round(np.linalg.det(Q)),p,sg,m))
    res.sort(key=lambda r:-r[0]);print(name)
    for r in res[:3]:print('   correlation %.2f  %s  axes %s signs %s  (%d points)'%(r[0],'right way round' if r[1]>0 else 'MIRRORED',r[2],r[3],r[4]))
    rng=np.random.default_rng(1);n=rng.normal(size=(60000,3));n/=np.linalg.norm(n,axis=1)[:,None];W=(n@R.T)*(1. if ball else RAD);x,y,ok=project(W,c)
    if ball:ok&=np.einsum('ij,ij->i',n@R.T,c[0]-W)>.35*np.linalg.norm(c[0]-W,axis=1)
    ok&=(x>5)&(x<1914)&(y>5)&(y<(1075 if ball else 380));a=w[y[ok].astype(int),x[ok].astype(int)]
    print('   film map file against the frame: x reversed in the lookup %.2f, not reversed %.2f'%tuple(np.corrcoef(a,samp(n[ok]*[q,1,1]))[0,1] for q in(-1,1)))
