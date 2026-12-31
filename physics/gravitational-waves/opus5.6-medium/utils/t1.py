import time; from eng import *
t=time.time(); S=np.asarray(make_sky()); print('sky',time.time()-t)
o=np.zeros((Hh,W,3),f32)
for a in range(2):
    t=time.time(); c=Cam((-14,0,2.5),(0,0,0),42)
    B=np.array([[0.4,-2.3,0.1,1.0],[-0.4,2.5,-0.1,0.85]]); bh_render(o,S,c.arr(),B,1.6,0.0,0.0); print('bh',time.time()-t)
    t=time.time(); y=post(o.copy(),0); print('post',time.time()-t)
cv2.imwrite('/tmp/gw/t_bh.png',(y[...,::-1]*255).astype(np.uint8))
n=1024;L=40; g=np.linspace(-L,L,n); X,Y=np.meshgrid(g,g); R=np.hypot(X,Y); th=np.arctan2(Y,X)
wv=np.sin(1.1*R-2*th)*1.0/np.sqrt(1+R*0.35)*ss(1,6,R)
T=(0.55*wv-4.0/np.sqrt(R**2+3)).astype(f32); C=(wv*1.1).astype(f32)
d=np.zeros((Hh,W),f32)
for a in range(2):
    t=time.time(); c=Cam((-30,-6,13),(0,0,-1.5),42)
    fab_render(o,d,S,T,C,L,float(T.min()),float(T.max()),c.arr(),np.array([[0,0,6,.5,.6,.9,8.]]),2.0,70.,0.8); print('fab',time.time()-t)
for s in (-1,1):
    P=c.proj([[0,s*1.7,-0.6]])[0]; orb(o,d,P[0],P[1],c.k*0.9/P[2],P[2]-2,1,1.5,1.7,2.2,0,NT)
y=post(o.copy(),0); cv2.imwrite('/tmp/gw/t_fab.png',(y[...,::-1]*255).astype(np.uint8))
