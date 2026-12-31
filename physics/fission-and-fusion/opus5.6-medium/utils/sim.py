# ball-model nuclei. Short-range "glue" between near neighbours, contact repulsion, long-range push between protons.
import numpy as np,numba as nb
R0=.62 # drawn/contact radius ; contact distance 1.24
@nb.njit(cache=True)
def step(x,v,pr,grp,dt,kr,ka,kc,damp,cut,F):
    n=len(x);d0=2*R0;rc=d0*1.55;a=np.zeros_like(x)
    for i in range(n):
        for j in range(i):
            d=x[i]-x[j];r=np.sqrt((d*d).sum())+1e-9;f=0.
            if r<d0: f=kr*(d0-r)
            elif r<rc and (not cut or grp[i]==grp[j]): s=(r-d0)/(rc-d0);f=-ka*np.sin(np.pi*s)
            if pr[i] and pr[j]: f+=kc/(r*r+.2)
            for c in range(3): q=f*d[c]/r;a[i,c]+=q;a[j,c]-=q
    v[:]=(v+(a+F)*dt)*np.exp(-damp*dt);x+=v*dt
def ball(n,seed,it=6000):
    r=np.random.default_rng(seed);x=r.normal(size=(n,3));x*=(r.random(n)**(1/3)*R0*2.1*(n/.7)**(1/3)*.6/np.linalg.norm(x,axis=1))[:,None];v=x*0;z=np.zeros(n,bool)
    for k in range(it):
        F=-x*.6+r.normal(size=x.shape)*3*max(0,1-k/(it*.6)); step(x,v,z,z.astype('i8'),.01,120.,6.,0.,2.5,False,F);x-=x.mean(0)
    return x
def contacts(x,tol=1.12): d=np.linalg.norm(x[:,None]-x[None],axis=-1);return ((d<2*R0*tol)&(d>0)).sum(1)
if __name__=='__main__':
    O={}
    for n in(2,4,12,16,56): O[f'b{n}']=ball(n,n);print(n,contacts(O[f'b{n}']).mean(),contacts(O[f'b{n}']).max())
    x=ball(236,5);i=np.argsort(x[:,2]);x=x[i];c=contacts(x);print(236,c.mean(),'deep',c[np.linalg.norm(x,axis=1)<np.percentile(np.linalg.norm(x,axis=1),20)].mean(),'R',np.linalg.norm(x,axis=1).max())
    r=np.random.default_rng(1);grp=np.zeros(236,'i8');grp[144:]=1;nk=[141,142,143];grp[nk]=2,3,4
    pr=np.zeros(236,bool);pr[r.permutation(141)[:56]]=1;pr[144+r.permutation(92)[:36]]=1;assert pr.sum()==92
    v=x*0;T=[x.copy()];z0=np.zeros(236,bool);A=grp==0;B=grp==1;sm=lambda a,b,t:(lambda u:u*u*(3-2*u))(np.clip((t-a)/(b-a),0,1))
    D0=x[B].mean(0)[2]-x[A].mean(0)[2];D=D0;V=0.;cut=False;TS=2.25;ke=2*24. # push constant (model units), relative motion D''=ke/D^2
    for k in range(560*8):
        t=k/480;F=np.zeros_like(x);w=sm(1.35,1.75,t)
        el=.55*np.sin(2*np.pi*t*1.25)*sm(0,.25,t)*(1-w)      # wobble: stretch <-> squash, constant volume to first order
        F-=(1-w)*1.1*x*np.array([1+el,1+el,1-1.4*el])
        if not cut:
            Dn=D0+(9.6-D0)*sm(1.35,TS,t)**1.15;V=(Dn-D)*480;D=Dn
            if t>=TS: cut=True;V=max(V,1.2);O['cutf']=k//8;print('scission frame',k//8,'V',V)
        else: V+=ke/D**2/480;D+=V/480
        for q_,m,c in((0,A,-D*95/236),(1,B,D*141/236)): F[m]-=w*(2.2 if not cut else 3.)*(x[m]-[0,0,c])
        mv=np.zeros(3);
        if cut:
            for m,vz in((A,-V*95/236),(B,V*141/236)): v[m]=v[m]+[0,0,vz]-np.array([0,0,1.])*v[m].mean(0)[2]
            damp=0.
            for m in(A,B): u=v[m].mean(0);v[m]=u+(v[m]-u)*.988
        else: damp=3.;F[A,2]+=-V*95/236*damp*w;F[B,2]+=V*141/236*damp*w
        if not cut: F[nk]-=w*2.2*x[nk]
        elif 'nk' not in O: O['nk']=nk;v[nk]=np.array([[7,2,-2.5],[-6,4.5,1.5],[1.5,-7,1.]])
        step(x,v,z0,grp,1/480,120.,5.,0.,damp,cut,F)
        if k%8==7: T.append(x.copy())
    T=np.array(T);print(T.shape,'sep end',T[-1][B].mean(0)-T[-1][A].mean(0),'spread',np.linalg.norm(T[-1][A]-T[-1][A].mean(0),axis=1).max())
    O.update(fis=T.astype('f4'),pr=pr,grp=grp);np.savez('cache/sim.npz',**O)
    # check relative speed gained
    s=np.array([np.linalg.norm(t[B].mean(0)-t[A].mean(0)) for t in T]);print(s[::40].round(1))
