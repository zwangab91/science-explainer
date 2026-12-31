# painted side of the van: x 0..5.7 m, z .3..2.1 m, 300 px/m; van faces LEFT on the picture. dark brown diagrams on cream
import numpy as np,cv2
S=300;W=int(5.7*S);H=int(1.8*S);im=np.zeros((H,W),np.uint8)
P=lambda x,z:(np.array([x,2.1-z])*S)
def pl(p,w=11): cv2.polylines(im,[np.round(np.array([P(*q) for q in p])*16).astype(np.int32)],False,255,w,cv2.LINE_AA,4)
def seg(a,b,arrow=True):
    pl([a,b]);a=np.array(a);b=np.array(b)
    if arrow:
        m=a+(b-a)*.56;u=(b-a)/np.linalg.norm(b-a);n=np.array([-u[1],u[0]]);t=np.array([P(*(m+u*.075)),P(*(m-u*.055+n*.055)),P(*(m-u*.055-n*.055))]);cv2.fillPoly(im,[np.round(t*16).astype(np.int32)],255,cv2.LINE_AA,4)
def wig(a,b,n=6,amp=.045,bow=0):
    a=np.array(a,float);b=np.array(b,float);u=(b-a);L=np.linalg.norm(u);u/=L;v=np.array([-u[1],u[0]]);s=np.linspace(0,1,40*n)
    pl(a+u*(s*L)[:,None]+v*(amp*np.sin(2*np.pi*n*s)+bow*4*s*(1-s))[:,None])
def dot(p): cv2.circle(im,tuple(np.round(P(*p)*16).astype(int).tolist()),int(.034*S*16),255,-1,cv2.LINE_AA,4)
# A: one photon passed between two electrons
a=(2.55,1.42);b=(2.75,1.02);seg((2.02,1.72),a);seg(a,(3.12,1.78));seg((2.02,.72),b);seg(b,(3.3,.76));wig(a,b,4);dot(a);dot(b)
# B: loop in the middle
a=(3.75,1.30);b=(4.02,1.30);c=(4.42,1.30);d=(4.70,1.30);seg((3.42,1.66),a);seg(a,(3.42,.94));wig(a,b,3,.04)
th=np.linspace(0,2*np.pi,90);pl(np.stack([4.22+.2*np.cos(th),1.30+.2*np.sin(th)],-1));wig(c,d,3,.04);seg(d,(5.05,1.68));seg((5.08,.98),d)
for p in(a,b,c,d): dot(p)
np.save('van_side.npy',im);cv2.imwrite('van_side.png',np.flipud(np.flipud(im)))
im2=np.zeros_like(im);im[:]=0
# back doors: x 0..2 m wide
a=(.72,1.05);b=(1.28,1.05);seg((.3,1.45),a);seg(a,(.3,.7));wig(a,b,5);seg((1.7,1.45),b);seg(b,(1.7,.7));dot(a);dot(b)
cv2.imwrite('van_back.png',im[:,:int(2*S)])
