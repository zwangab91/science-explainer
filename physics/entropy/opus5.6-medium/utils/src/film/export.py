import numpy as np,json,math,sys
sys.path.insert(0,'../egg');import traj
g=np.load('../gas/gas100.npz');g4=np.load('../gas/gas4.npz')
def w(n,a):a.astype('<f4').tofile(f'web/data/{n}.bin');print(n,a.shape)
import os;os.makedirs('web/data',exist_ok=True)
for k in('pre','fwd','long','back','nud'):w(k,g[k])
w('err',np.log10(np.maximum(g['err'],1e-12)/.05));w('four',g4['r'])
if len(sys.argv)<2:sys.exit()  # the arrows need the full egg simulation, egg/fin.bin
# egg particle velocity arrows at clip frame K
s=open('../egg/scene.py').read();i=s.index('def _kf():');j=s.index('tmp=[]',i);X,Z=traj.XE,traj.ZB;exec(s[i:j])
K=int(sys.argv[1]);t=traj.C[K];si=int(round(t*720));F='../egg/fin.bin';f=open(F,'rb');N,S=np.fromfile(f,'i4',2);h=np.fromfile(f,np.dtype([('t','i4'),('s','i4'),('r','f4',3)]),N)
rec=np.dtype([('x','f4',(N,3)),('sh','f4',(S,12))]);D=np.memmap(F,rec,'r',offset=8+20*N)
x0=D['x'][si].astype(float);v=(D['x'][si+1]-D['x'][si-1])*360.;x0[:,2]-=.2
p,l,d=camera(K);fw=(l-p)/np.linalg.norm(l-p);rt=np.cross(fw,[0,0,1]);rt/=np.linalg.norm(rt);up=np.cross(rt,fw)
def pr(x):q=x-p;z=q@fw;f=62/36*1920;return np.stack([960+f*(q@rt)/z,540-f*(q@up)/z],1)
a=pr(x0);b=pr(x0-v*.018);sp=np.linalg.norm(v,axis=1);rg=np.random.default_rng(1)
# one arrow per 26px cell, taking the topmost particle
ix=np.lexsort((-x0[:,2],));seen={};o=[]
for i in ix:
    c=(int(a[i,0]//30),int(a[i,1]//30))
    if c in seen:continue
    seen[c]=1;o.append([*a[i].round(1).tolist(),*b[i].round(1).tolist()])
json.dump(dict(k=K,a=o),open('web/data/arrows.json','w'));print('frame',K,'t',t,'arrows',len(o),'median speed cm/s',np.median(sp))
