import numpy as np,json; from scipy.spatial import cKDTree
D=np.load('sim/liquid_ev.npy',mmap_mode='r'); F=len(D); L=3.6; mO,mH=15.999,1.008; R={}
com=lambda X:(X[...,0,:]*mO+(X[...,1,:]+X[...,2,:])*mH)/(mO+2*mH); fr=range(500,F-10,max(1,F//60))
sp=np.concatenate([np.linalg.norm(com(np.asarray(D[f+1],float))-com(np.asarray(D[f],float)),axis=1)/.008*1000 for f in fr]); R['liquid mean speed m/s']=sp.mean(); 
r=np.linspace(0,.8,161);h=np.zeros(160);c=0;rho=[]
for f in fr:
    O=np.asarray(D[f,:,0],float); z=O[:,2]; s=np.abs(z-z.mean())<1.2; rho.append(s.sum()/(L*L*2.4)*18.015/602.2)
    X=O.copy();X[:,:2]%=L; T=np.concatenate([X+[i*L,j*L,0] for i in(-1,0,1) for j in(-1,0,1)]); d=np.linalg.norm(X[s][:,None]-T[None],axis=-1) if 0 else None
    q=cKDTree(T);A=cKDTree(X[s]); n=A.count_neighbors(q,r+1e-9); h+=np.diff(n); c+=s.sum()
g=h/(4*np.pi/3*np.diff(r**3))/c/(np.mean(rho)/18.015*602.2); k=np.argmax(np.where((r[:-1]>.24),g,0)); R['density g/cm3']=np.mean(rho);R['g(r) first peak nm']=r[k]+.0025;R['peak height']=g[k]
# hydrogen bonds (O-O < 0.35 nm, H-O..O angle < 30 deg) in mid-slab: count and continuous lifetime
def hb(f):
    X=np.asarray(D[f],float);O=X[:,0]; W=O.copy(); W[:,:2]%=L; W[:,2]%=10; t=cKDTree(W,boxsize=[L,L,10]); p=np.array(list(t.query_pairs(.35))); S=set()
    for a,b in(p.T,p[:,::-1].T):
        v=O[b]-O[a]; v-=np.array([L,L,10])*np.round(v/[L,L,10]); v/=np.linalg.norm(v,axis=1)[:,None]
        for h_ in(1,2):
            u=X[a,h_]-O[a];u/=np.linalg.norm(u,axis=1)[:,None]; m=(u*v).sum(1)>np.cos(np.radians(30)); S|=set(zip(a[m],b[m]))
    return S
S0=hb(800); R['H-bonds per molecule']=2*len(S0)/D.shape[1]; al=set(S0);cont=[1.];inter=[1.]
for i in range(1,26):
    s=hb(800+i*5); al&=s; cont.append(len(al)/len(S0)); inter.append(len(S0&s)/len(S0))
t=np.arange(26)*.04; R['H-bond unbroken lifetime ps (1/e, 40 fs sampling)']=float(np.interp(-np.exp(-1),-np.array(cont),t)); R['bonded pair still together after 1 ps']=inter[25]
x=np.asarray(D[500:F:125,:,0,:2],float); R['diffusion 1e-9 m2/s (lateral)']=((x[8:]-x[:-8])**2).sum(-1).mean()/(4*8)*1000  # nm2/ps -> 1e-9 m2/s*... 1 nm2/ps=1e-6 m2/s
I=np.load('sim/ice.npy',mmap_mode='r'); X=np.asarray(I[1000:4500:50,:1280,0],float); zz=X.mean(0)[:,2]; b=(zz>.9)&(zz<2.0); R['ice bulk rms vibration nm']=np.sqrt(((X-X.mean(0))**2).sum(-1).mean(0)[b]).mean()
O=X[-1]; bx=np.load('sim/ice_box.npy'); d=O[b][:,None]-O[None]; d[...,:2]-=bx[:2]*np.round(d[...,:2]/bx[:2]); e=np.linalg.norm(d,axis=-1); e.sort(1); R['ice O-O nearest four nm']=e[:,1:5].mean()
u=[]; 
for i in np.where(b)[0][::5]:
    v=O-O[i]; v[:,:2]-=bx[:2]*np.round(v[:,:2]/bx[:2]); l=np.linalg.norm(v,axis=1); q=np.argsort(l)[1:5]; w=v[q]/l[q][:,None]; u+=[np.degrees(np.arccos(w[a]@w[c])) for a in range(4) for c in range(a)]
R['ice neighbour angle deg']=np.mean(u)
G=np.load('sim/gas.npy',mmap_mode='r'); kd=np.load('sim/gas_kind.npy'); v=np.linalg.norm(com(np.asarray(G[100:6000:200][:,:30],float)+0)-com(np.asarray(G[99:5999:200][:,:30],float)),axis=-1)/.05*1000; R['gas water mean speed m/s']=v.mean()
R={a:round(float(b),4) for a,b in R.items()}; json.dump(R,open('sim/validation.json','w'),indent=1); [print(a,b) for a,b in R.items()]
