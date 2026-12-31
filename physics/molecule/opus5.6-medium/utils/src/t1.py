import sys; sys.path.insert(0,'src'); from mr import *; from PIL import Image; import time
D=np.load('sim/liquid.npy',mmap_mode='r'); L=36.
f=D[300]*10
O=f[:,0]; me=int(np.argmin(np.linalg.norm(O-[18,18,50],axis=1)))
P=zy(np.concatenate([f+np.array([i*L,j*L,0]) for i in(-1,0,1) for j in(-1,0,1)])); n0=len(f); mei=4*n0+me
def st(cam,P,mei,r=(.88,.56),clear=2.6):
    n=len(P); cO=np.tile(srgb('2b6f8f'),(n,1));cH=np.tile(srgb('c9dbe0'),(n,1));rad=np.tile([r[0],r[1],r[1]],(n,1)); em=np.zeros(n)
    cO[mei]=YOU_O;cH[mei]=YOU_H;em[mei]=.45
    if clear:
        c=P[mei,0]; ax=c-cam[:3]; D_=np.linalg.norm(ax); ax/=D_; q=P[:,0]-cam[:3]; t=q@ax; d=np.linalg.norm(q-t[:,None]*ax,axis=1)
        rr=clear*np.clip((t)/D_,0,1)*.9+.3; s=np.where(t<D_-1.2,np.clip((d-rr)/1.6,0,1),1); s[mei]=1; rad=rad*s[:,None]
    return rad,cO,cH,em
c=P[mei,0]; h=(P[mei,1]+P[mei,2])/2-c; h/=np.linalg.norm(h)
pr=dict(BASE,ptPos=c,ptCol=np.array([2.2,1.15,.3])*.5,focusPt=c,lightCol=(2.3,2.1,1.85),skyAmb=(.10,.20,.27),fogDens=1/21,spec=.8)
t=time.time(); cam=look(c+np.array([5,3,11.]),c,(0,1,0),50)
a=render([cam]*4,np.stack([P]*4),*st(cam,P,mei),dict(pr,focus=12)); print(time.time()-t); Image.fromarray(a).resize((960,540)).save('out/a.png')
u=np.cross(h,P[mei,1]-c); u/=np.linalg.norm(u); E_=c-h*.9+u*1.0; cam=look(E_,c+h*4-u*.5,u,80)
r_,a1,a2,e=st(cam,P,mei,clear=0); r_[mei]=[0,.42,.42]
b=render([cam]*4,np.stack([P]*4),r_,a1,a2,e,dict(pr,focus=6,nearA=2.2,nearB=3.6,ptPos=c+h)); print(time.time()-t)
Image.fromarray(b).resize((960,540)).save('out/b.png'); Image.fromarray(np.concatenate([np.array(Image.open('out/a.png')),np.array(Image.open('out/b.png'))])).save('out/t.png')
