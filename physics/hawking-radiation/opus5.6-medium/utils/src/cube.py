import numpy as np,cv2,itertools
from PIL import Image
from paths import ROOT
P=ROOT+'/downloads/planck/'
A=np.array([[0,0,255],[0,112,255],[0,221,255],[255,237,217],[255,180,0],[255,75,0],[100,0,0]],float);xi=np.array([0,42,85,127,170,212,255])/255
q=np.linspace(0,1,512);cm=np.stack([np.interp(q,xi,A[:,i]) for i in range(3)],1).astype('f4')
from scipy.spatial import cKDTree
T=cKDTree(cm);V=[]
for i in range(6):
    im=np.array(Image.open(P+f'{i}_cmb_planck_inp_1024.png').convert('RGB')).astype('f4');d,k=T.query(im.reshape(-1,3));V.append(q[k].reshape(1024,1024).astype('f4'))
    if i==0:print('mean colour residual',d.mean())
print('rms dT (uK):',np.std(np.stack(V))*600)
r=1/1.1485;m=(np.arange(1024)+.5)/1024*2-1;m=((m*r+1)/2*1024-.5).astype('f4');mx,my=np.meshgrid(m,m);V=[cv2.remap(v,mx,my,cv2.INTER_CUBIC).clip(0,1) for v in V]
S=[cv2.GaussianBlur(v,(0,0),4) for v in V]
def d2(face,s,t): # GL: s,t in [0,1], image row = t
    a,b=2*s-1,2*t-1;o=np.ones_like(a);return {0:(o,-b,-a),1:(-o,-b,a),2:(a,o,b),3:(a,-o,-b),4:(a,-b,o),5:(-a,-b,-o)}[face]
def inv(face,D):
    x,y,z=D;m={0:(-z/abs(x),-y/abs(x)),1:(z/abs(x),-y/abs(x)),2:(x/abs(y),z/abs(y)),3:(x/abs(y),-z/abs(y)),4:(x/abs(z),-y/abs(z)),5:(-x/abs(z),-y/abs(z))}[face];return (m[0]+1)/2,(m[1]+1)/2
def ori(v,k):v=np.rot90(v,k%4);return v[:,::-1] if k>3 else v
E=[];w=np.linspace(.02,.98,300)
for f in range(6):
    for (s,t) in((np.zeros(300),w),(np.ones(300),w),(w,np.zeros(300)),(w,np.ones(300))):
        D=np.array(d2(f,s,t));ax=f//2
        for g in range(6):
            if g//2==ax:continue
            if np.allclose(np.sign([1,-1][g%2])*D[g//2],1):E.append((f,s,t,g,*inv(g,D)))
sm=lambda I,s,t:I[np.clip((t*1023).round().astype(int),0,1023),np.clip((s*1023).round().astype(int),0,1023)]
best=None
for flip in(0,4):
    O={(i,k):ori(S[i],k+flip) for i in range(6) for k in range(4)};res=[]
    def go(asn,sc):
        f=len(asn)
        if f==6:res.append((sc,asn));return
        for i in range(6):
            if any(a[0]==i for a in asn):continue
            for k in range(4):
                if f==0 and (i,k)!=(0,0):continue
                c=[np.corrcoef(sm(O[(i,k)],s,t),sm(O[asn[g]],s2,t2))[0,1] for (F,s,t,g,s2,t2) in E if F==f and g<f]
                if c and min(c)<.7:continue
                go(asn+[(i,k)],sc+sum(c))
    go([],0);print('flip',flip,res[:3])
    if res and best is None:best=(flip,max(res)[1])
flip,asn=best
import os;os.makedirs(ROOT+'/assets/cmb',exist_ok=True)
for n,(i,k) in zip(['px','nx','py','ny','pz','nz'],asn):cv2.imwrite(ROOT+f'/assets/cmb/{n}.png',(ori(V[i],k+flip).copy()*255).round().astype('u1'))
print('seam correlations min',round(min(np.corrcoef(sm(ori(S[asn[F][0]],asn[F][1]+flip),a,b),sm(ori(S[asn[g][0]],asn[g][1]+flip),c,d))[0,1] for (F,a,b,g,c,d) in E),3))
