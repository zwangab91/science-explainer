import numpy as np; from scipy.ndimage import map_coordinates as mc,gaussian_filter as gf; from PIL import Image
n=640;S=[]
for k in(1,2,3): d=np.fromfile(f'out/f{k}.bin',np.float32);s=d[:n*n].reshape(n,n);S.append(np.where(s>=1,s,0))
N=3072; A=np.zeros((N,N),np.float32); rng=np.random.default_rng(4)
def stamp(k,cx,cy,rad,rot,amp=1,soft=0):
    x0,x1=int(max(0,cx-rad*1.05)),int(min(N,cx+rad*1.05));y0,y1=int(max(0,cy-rad*1.05)),int(min(N,cy+rad*1.05))
    if x1<=x0 or y1<=y0:return
    X,Y=np.meshgrid(np.arange(x0,x1)-cx,np.arange(y0,y1)-cy); c,s=np.cos(rot),np.sin(rot); x=(c*X+s*Y)/rad*n*.44; y=(-s*X+c*Y)/rad*n*.44; ay=y*2/3**.5; ax=x-ay/2
    h=mc(S[k],[ay+n/2,ax+n/2],order=1); h=np.clip(.45*(h>.5)+.35*np.clip(h-1,0,1.5)+.0,0,1)*amp
    A[y0:y1,x0:x1]=np.maximum(A[y0:y1,x0:x1],h)
HX,HY,HR=.5,.52,.16   # hero flake (fraction of texture, y down)
i=0
while i<620:
    x,y=rng.uniform(-.03,1.03,2); d=np.hypot(x-HX,y-HY); edge=min(x,1-x,1-y,y+.15); p=np.exp(-max(edge,0)/.13)+.05
    if rng.uniform()>p: continue
    r=rng.uniform(.02,.085)*(1.25 if edge<.1 else .7)
    if d<HR+r*.8: continue
    stamp(rng.integers(3),x*N,y*N,r*N,rng.uniform(0,6.28),rng.uniform(.45,.95)); i+=1
B=A.copy(); stamp(0,HX*N,HY*N,HR*N,.0,1)
ed=np.minimum.reduce([*np.meshgrid(np.linspace(0,1,N),np.linspace(0,1,N)),*np.meshgrid(1-np.linspace(0,1,N),1-np.linspace(0,1,N))]); haze=.22*np.exp(-ed/.09)*(.6+.4*gf(rng.normal(size=(N,N)),6)*20)
Image.fromarray((np.clip(B+haze,0,1)*255).astype(np.uint8)).save('tex/frost2.png'); A=np.clip(A+haze,0,1); Image.fromarray((A*255).astype(np.uint8)).save('tex/frost.png'); Image.fromarray((A*255).astype(np.uint8)).resize((900,900)).save('out/t.png')
