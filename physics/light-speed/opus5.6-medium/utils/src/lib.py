import os;ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import numpy as np,ctypes as C,json,cv2,os
O=ROOT+'/out/';lib=C.CDLL(ROOT+'/src/fx.so');fp=C.POINTER(C.c_float)
P=lambda a:a.ctypes.data_as(fp)
LUT=np.ascontiguousarray(np.load(O+'lut.npy'));lib.setlut(P(LUT),len(LUT))
ST=np.ascontiguousarray(np.load(O+'stars.npy'));NM=json.load(open(O+'names.json'))
mips=[np.load(O+'mw0.npy')]
while mips[-1].shape[1]>8:
    a=mips[-1];mips.append(np.ascontiguousarray(a.reshape(a.shape[0]//2,2,a.shape[1]//2,2,3).mean((1,3))))
MP=(fp*len(mips))(*[P(m) for m in mips]);MW=(C.c_int*len(mips))(*[m.shape[1] for m in mips])
G=np.array([[-.0548755604,-.8734370902,-.4838350155],[.4941094279,-.4448296300,.7469822445],[-.8676661490,-.1980763734,.4559837762]],np.float32)
nz=lambda v:np.asarray(v,float)/np.linalg.norm(v)
def bbrgb(T):
    u=(np.log10(np.maximum(T,100.1))-2)/7*(len(LUT)-1);i=np.clip(u.astype(int),0,len(LUT)-2);f=(u-i)[...,None];return LUT[i]*(1-f)+LUT[i+1]*f
D=C.c_double;F=C.c_float
def sky(W,H,omb,basis,mv,fov=90,k=1.,E=1.,gain=.05,pw=.62,sat=1.35,stars=True):
    im=np.zeros((H,W,3),np.float32);f=W/2/np.tan(np.radians(fov/2));fw,rt,up=[np.asarray(v,np.float32) for v in basis];mv=np.asarray(mv,np.float32)
    if gain>0:lib.diffuse(P(im),W,H,MP,MW,len(mips),P(G),D(omb),D(k),P(fw),P(rt),P(up),P(mv),F(f),F(gain))
    if stars:lib.stars(P(im),W,H,P(ST),len(ST),D(omb),D(k),P(fw),P(rt),P(up),P(mv),F(f),F(E*(f/(W/2))**0),F(pw),F(sat))
    return im
def aberr(d,omb,mv):
    d=np.asarray(d,float);b=1-omb;g=1/np.sqrt(omb*(2-omb));c=d@mv;den=1+b*c
    return d/(g*den)[...,None]+np.outer(((g-1)*c+g*b)/(g*den),mv)
def city(W,H,beta,x,y,z0,z1,fov=90,pitch=0,spp=4,seed=0):
    im=np.zeros((H,W,3),np.float32);f=W/2/np.tan(np.radians(fov/2));lib.city(P(im),W,H,D(beta),F(x),F(y),F(z0),F(z1),F(f),F(pitch),spp,seed);return im
def bloom(im,s=.12,th=0.,big=.05):
    H,W=im.shape[:2];x=np.minimum(np.maximum(im-th,0),40);o=im.copy()
    for q,w,sg in((2,s,3),(4,s*.7,5),(8,big,7),(16,big*.7,9)):
        a=cv2.resize(x,(W//q,H//q),interpolation=cv2.INTER_AREA);a=cv2.GaussianBlur(a,(0,0),sg);o+=w*cv2.resize(a,(W,H),interpolation=cv2.INTER_LINEAR)
    return o
def aces(x):
    x=np.maximum(x,0);return np.clip(x*(2.51*x+.03)/(x*(2.43*x+.59)+.14),0,1)
def tosrgb(x):return np.where(x<.0031308,12.92*x,1.055*np.power(np.maximum(x,1e-9),1/2.4)-.055)
# basis: forward Orion's belt
def rd(ra,de):ra*=np.pi/12;de*=np.pi/180;return np.array([np.cos(de)*np.cos(ra),np.cos(de)*np.sin(ra),np.sin(de)])
FW=rd(5.60,-1.0);N=np.array([0,0,1.])
def mkbasis(fw,upish):
    rt=nz(np.cross(fw,upish));return fw,rt,nz(np.cross(rt,fw))
def rolled(b,a):
    f,r,u=b;return f,r*np.cos(a)+u*np.sin(a),u*np.cos(a)-r*np.sin(a)
BS=mkbasis(FW,N)

GLW=np.ascontiguousarray(np.load(O+'glow.npy'));lib.setglow(P(GLW),len(GLW))
def _bbY(T):
    h,c_,k=6.62607015e-34,2.99792458e8,1.380649e-23;l=np.arange(380,781,5.);g=lambda x,m,a,b:np.exp(-.5*((x-m)/np.where(x<m,a,b))**2)
    V=.821*g(l,568.8,46.9,40.5)+.286*g(l,530.9,16.3,31.1);lm=l*1e-9;return 683*np.sum(2*h*c_**2/lm**5/np.expm1(h*c_/lm/k/T)*V)*5e-9
CMBK=_bbY(5450.)/float(bbrgb(np.array(5450.))@[.2126,.7152,.0722])
def glow(W,H,omb,basis,f,parts=7):
    im=np.zeros((H,W,3),np.float32);fw,rt,up=[np.asarray(v,np.float32) for v in basis]
    lib.glow(P(im),W,H,MP,MW,len(mips),P(G),D(omb),P(fw),P(rt),P(up),P(fw),D(f),D(CMBK),parts);return im
