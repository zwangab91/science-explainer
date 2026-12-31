# night sky: real catalogue stars (HYG v3.8) + a drawn Milky Way glow placed on the true galactic plane
import numpy as np,csv,gzip,cv2,math
from sky import dirs
M=np.array([[-0.0548755604,-0.8734370902,-0.4838350155],[0.4941094279,-0.4448296300,0.7469822445],[-0.8676661490,-0.1980763734,0.4559837762]]) # equatorial -> galactic (J2000)
def rot(ax,a):
    a=math.radians(a);c,s=math.cos(a),math.sin(a);return np.array({'x':[[1,0,0],[0,c,-s],[0,s,c]],'y':[[c,0,s],[0,1,0],[-s,0,c]],'z':[[c,-s,0],[s,c,0],[0,0,1]]}[ax])
# galactic frame -> film frame (y up, view -z): centre of the galaxy ends up left of centre and above the horizon
G=rot('y',42)@rot('x',14)@rot('z',58)@np.array([[0,-1,0],[0,0,1],[-1,0,0]],float)
S=[]
for r in csv.DictReader(gzip.open('inputs/hyg.csv.gz','rt')):
    if r['proper']=='Sol':continue
    m=float(r['mag'])
    if m>8.3:continue
    ra,de=float(r['ra'])*math.pi/12,math.radians(float(r['dec']));v=G@M@np.array([math.cos(de)*math.cos(ra),math.cos(de)*math.sin(ra),math.sin(de)])
    try:bv=min(max(float(r['ci']),-.3),1.8)
    except:bv=.6
    k=(bv+.3)/2.1;c=np.array([.72+.42*k,.86-.06*k,1.18-.62*k]);S.append([*v,*(c*3.6*10**(-.4*(m-1.2)*.62))])
np.save('a/stars.npy',np.array(S,'f4'));print('stars',len(S))
nz=np.load('a/noise.npy').astype('f4')
def N(u,v,c):
    n=1024;return cv2.remap(nz[...,c],((u%1)*n).astype('f4'),((v%1)*n).astype('f4'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP)
def tri(d,f,o): w=np.abs(d)**4;w/=w.sum(-1,keepdims=True);return sum(w[...,i]*N(d[...,(i+1)%3]*f+o,d[...,(i+2)%3]*f+o*1.7+i*.3,(i+int(o*10))%4) for i in range(3))
for i in range(6):
    D=dirs(i,1024);D/=np.linalg.norm(D,axis=-1,keepdims=True);g=D@G;l=np.arctan2(g[...,1],g[...,0]);b=np.degrees(np.arcsin(g[...,2]));ang=np.degrees(np.arccos(np.clip(g[...,0],-1,1)))
    wob=b+2.*tri(g,.05,.21);disk=np.exp(-np.abs(wob)/(4.5+3.5*np.exp(-(ang/45)**2)))*(.22+.78*np.exp(-(ang/62)**2));bul=.75*np.exp(-(np.hypot(l*57.3/11,b/6.5))**1.5)
    cl=np.clip(1+.40*tri(g,.16,.33)+.24*tri(g,.42,.52)+.14*tri(g,1.1,.73),.15,3)
    rift=np.exp(-((b-1.2-1.8*tri(g,.10,.44))/(2.6))**2)*np.clip(.62+.55*tri(g,.20,.61)+.35*tri(g,.55,.12)+.2*tri(g,1.4,.92),0,1)*np.clip(1.25-ang/120,0,1)
    L=(disk+bul)*cl*(1-.92*rift);t=np.clip(np.exp(-(ang/40)**2)+.5*rift,0,1)[...,None];c=np.array([.80,.90,1.15])*(1-t)+np.array([1.16,.96,.74])*t
    np.save(f'a/mw{i}.npy',(L[...,None]*c*.052).astype('f2'))
