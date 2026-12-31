# evaporative cooling: 5000 colliding atoms in a bowl (2-D harmonic trap) whose rim is lowered. bowl height = r^2/2, start kT=1
import numpy as np,sys
r=np.random.default_rng(1);N=5000;F=24;WP=3.2;SUB=6;T0=54.6;T1=77.0;nf=int((T1-T0)*F);dt=WP/F/SUB
x=r.normal(size=(N,2));v=r.normal(size=(N,2));alive=np.ones(N,bool);tesc=np.full(N,1e9)
def rim(t): # height of the rim; narration: 62.2 lower / 67.6 again / 68.9 and again
    k=[(0,9.),(62.2,9.),(65.0,3.6),(67.6,3.2),(68.7,1.5),(68.95,1.45),(70.2,.62),(71.,.55),(75.5,.21),(99,.21)]
    return np.interp(t,[a for a,_ in k],[b for _,b in k])
X=np.zeros((nf,N,3),'f2');Ts=[];Ns=[];nc=0
for f in range(nf):
    t=T0+f/F;h=rim(t)
    for s in range(SUB):
        a=alive
        v[a]-=x[a]*dt/2;x+=v*dt*np.where(a,1,1)[:,None];v[a]-=x[a]*dt/2
        out=a&((x**2).sum(1)/2>h);alive[out]=False;tesc[out]=t
        # collisions: random pairs inside small cells, elastic
        idx=np.where(alive)[0];T=(v[idx]**2).mean();L=.16*np.sqrt(T)
        c=np.floor(x[idx]/L).astype(int);key=c[:,0]*100003+c[:,1];o=np.lexsort((r.random(len(idx)),key));k=key[o];i=idx[o]
        m=np.where((k[:-1]==k[1:]))[0];m=m[(np.arange(len(m))%2)==0] if 0 else m[np.r_[True,np.diff(m)>1]] if len(m) else m
        p,q=i[m],i[m+1];rel=v[p]-v[q];sp=np.linalg.norm(rel,axis=1);acc=r.random(len(m))<np.clip(sp/np.sqrt(T)*.55,0,1);p,q,sp=p[acc],q[acc],sp[acc]
        cm=(v[p]+v[q])/2;an=r.uniform(0,2*np.pi,len(p));u=np.stack([np.cos(an),np.sin(an)],1)*sp[:,None]/2;v[p]=cm+u;v[q]=cm-u;nc+=len(p)
    e=(v**2).sum(1)/2+(x**2).sum(1)/2
    X[f,:,:2]=x;X[f,:,2]=e;Ts.append((v[alive]**2).mean());Ns.append(alive.sum())
Ts=np.convolve(np.pad(Ts,6,'edge'),np.ones(13)/13,'valid')
np.savez('cache/evap.npz',X=X,tesc=tesc,T=Ts,N=Ns,T0=T0)
for t in(55,62,65,68,70,72,76.9): i=int((t-T0)*F);print(t,'T',Ts[i].round(3),'N',Ns[i],'rim/T',rim(t)/Ts[i])
print('collisions per atom',2*nc/N)
