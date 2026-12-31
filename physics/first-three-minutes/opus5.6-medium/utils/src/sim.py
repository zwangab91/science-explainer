import numpy as np,sys,json
from cueq import q
r=np.random.default_rng(3);FPS=30
def soft(P,rad,k,box=None):
    d=P[:,None]-P[None];D=np.sqrt((d**2).sum(-1))+np.eye(len(P))*99;f=np.maximum(rad-D,0)*k;return (d/D[...,None]*f[...,None]).sum(1)
def A(): # quark soup -> triples -> annihilation. t from 28.5 to 86
    t0,t1=28.5,86.5;NT=81;N=NT*3;dt=1/60;n=int((t1-t0)*60)
    B=np.array([7.6,4.4,5.2]);P=(r.random((N,3))*2-1)*B;V=r.standard_normal((N,3))*2.2;tri=np.arange(N)//3
    # triples chosen from near neighbours at binding time: greedy matching done at tb0
    tb0=q('c1',0)+.6;tb=None;out=np.zeros((n//2,N,3),'f4');st=np.zeros((n//2,NT),'f4');cen=None
    kind=np.zeros(NT,int);
    for s in range(n):
        t=t0+s*dt
        if tb is None:
            speed=2.6;F=soft(P,.55,60);V+=F*dt+r.standard_normal((N,3))*3.2*np.sqrt(dt);V*=speed/np.maximum(np.linalg.norm(V,axis=1,keepdims=True),1e-6)*.15+.85
            o=np.abs(P)>B;V=np.where(o,-np.sign(P)*np.abs(V),V);P=P+V*dt
            if t>tb0:
                left=set(range(N));T=[]
                order=np.argsort((P**2).sum(1))
                for i in order:
                    if i not in left:continue
                    left.discard(i);L=np.array([x for x in left if x%3!=i%3]);j=L[np.argmin(((P[L]-P[i])**2).sum(1))];left.discard(j)
                    L=np.array([x for x in left if x%3 not in(i%3,j%3)]);k=L[np.argmin(((P[L]-P[i])**2).sum(1))];left.discard(k);T.append((i,j,k))
                T=np.array(T);tb=t+r.random(NT)**.8*3.4;tb[0]=t+.3;ph=r.random((NT,6))*6.28
        else:
            u=np.clip((t-tb)/.9,0,1);bound=u[:,None]
            C=P[T].mean(1);Vc=V[T].mean(1);F=np.zeros_like(P)
            rel=P[T]-C[:,None];F[T]=-rel*(60*bound[...,None])
            free=np.repeat(1-bound[:,0],1);w=np.zeros(N);w[T]=(1-bound)
            V+=F*dt+r.standard_normal((N,3))*np.sqrt(dt)*(3.2*w[:,None])
            Vr=V[T]-Vc[:,None];Vr*=(1-bound[...,None]*2.6*dt)
            # keep quarks lively inside
            Vr+=bound[...,None]*r.standard_normal((NT,3,3))*1.9*np.sqrt(dt)
            Fc=soft(C,1.25,26)*bound;Vc=Vc+Fc*dt+r.standard_normal((NT,3))*.55*np.sqrt(dt);sp=np.linalg.norm(Vc,axis=1,keepdims=True);tg=2.4*(1-bound)+.75*bound;Vc*=(1-.05*(1-np.minimum(tg/np.maximum(sp,1e-6),1)))
            o=np.abs(C)>B;Vc=np.where(o,-np.sign(C)*np.abs(Vc),Vc)
            V[T]=Vc[:,None]+Vr;P=P+V*dt
            if s%2==0: st[s//2]=u
        if s%2==0: out[s//2]=P
    np.savez('cache/A.npz',P=out,T=T,u=st,t0=t0)
def Bsim(): # 160 nucleons, computed abundances
    D=json.load(open('phys/bbn.json'));te=np.array(D['t']);Y=np.array(D['Y'])
    from clock import ut
    t0,t1=130.2,167.;n=int((t1-t0)*30);vt=t0+np.arange(n)/30;U=np.array([ut(x) for x in vt])
    Xn=np.interp(U,te,Y[:,0]+Y[:,2]+Y[:,3]*2+Y[:,4]+2*Y[:,5]);He=np.interp(U,te,4*Y[:,5])/.2450
    N=160;nn=24;kind=np.zeros(N,int);kind[:nn]=1 # 1 neutron
    ntot=Xn*160;dec=[]
    for k in range(4): dec.append(vt[np.argmax(ntot<24-(k+.4)*.95)])
    print('decays at',dec);T4=[vt[np.argmax(He>(j+.7)/10.35)] for j in range(10)];print('helium times',np.round(T4,2),'clock',[round(ut(x)) for x in T4])
    grp=[(4+2*j,5+2*j,nn+2*j,nn+2*j+1) for j in range(10)]
    B=np.array([8.2,4.4,4.6]);P=(r.random((N,3))*2-1)*B;
    for _ in range(80):P+=soft(P,1.35,.3);P=np.clip(P,-B,B)
    # place group members near one another at the start of the rush by relabeling happens naturally through weak springs
    V=r.standard_normal((N,3));out=np.zeros((n,N,3),'f4');sub=4;dt=1/30/sub
    fl=[] # flashes (t, x,y,z, kind)
    # failed pairs: (tstart, tbreak, neutron, proton)
    fails=[];cand=[(132.0,133.0),(132.9,133.8),(134.4,135.3),(135.6,136.6),(136.9,137.8),(138.6,139.6),(139.9,140.9),(141.4,142.4),(142.6,143.5)]
    bond={}
    busy=set()
    for f in range(n):
        t=vt[f]
        for a,b in cand:
            if abs(t-a)<1/60:
                fr=[i for i in range(4,24) if i not in busy];pr=[i for i in range(44,160) if i not in busy]
                d=((P[fr][:,None]-P[pr][None])**2).sum(-1)+ (np.abs(P[fr][:,None]).max(-1)>4)*5;i,j=np.unravel_index(d.argmin(),d.shape);fails.append((a,b,fr[i],pr[j]));busy|={fr[i],pr[j]}
        for s in range(sub):
            F=soft(P,1.15,70);tt=t+s*dt
            def pull(i,j,k,L=.62):
                d=P[j]-P[i];D=np.linalg.norm(d)+1e-6;ff=k*(D-L)*d/D
                # cancel soft repulsion, then spring
                rep=max(1.15-D,0)*70*(P[i]-P[j])/D;F[i]+=ff-rep;F[j]-=ff-rep;vv=(V[j]-V[i])*4;V[i]+=vv*dt;V[j]-=vv*dt
            for a,b,i,j in fails:
                if a<=tt<b: pull(i,j,min(60,14+90*max(0,tt-a)))
                elif b<=tt<b+1/30/sub*1.01:
                    d=P[i]-P[j];d/=np.linalg.norm(d);V[i]+=d*4.2;V[j]-=d*4.2;fl.append((tt,*((P[i]+P[j])/2),0));busy-={i,j}
            for g,T in zip(grp,T4):
                n1,n2,p1,p2=g
                if T-7<tt<T:
                    c=P[list(g)].mean(0);k_=5*min(1,(tt-T+7)/2)
                    for z in g:
                        d=c-P[z];D=np.linalg.norm(d)+1e-6;F[z]+=k_*max(D-1.25,0)*d/D-1.2*V[z]*min(1,(tt-T+7)/2)
                h_=abs(T-155.67)<.1;o1,o2,o3=(3.3,2.0,.8) if h_ else (2.6,1.35,.7)
                if tt>T-o1: pull(n1,p1,min(70,10+60*max(0,tt-T+o1)))
                if tt>T-o2: pull(n2,p1,min(70,8+70*(tt-T+o2)));pull(n2,n1,min(70,8+70*(tt-T+o2)))
                if tt>T-o3: 
                    for z in(n1,n2,p1): pull(z,p2,min(70,8+90*(tt-T+o3)))
            V+=F*dt+r.standard_normal((N,3))*1.5*np.sqrt(dt)*(1 if t<150 else .7);sp=np.linalg.norm(V,axis=1,keepdims=True);V*=np.where(sp>1.25,1-3*dt,1-.3*dt);o=np.abs(P)>B;V=np.where(o,-np.sign(P)*np.abs(V),V);P=P+V*dt
        out[f]=P
    for g,T in zip(grp,T4):
        k=int((T-t0)*30);fl.append((T,*out[min(k,n-1)][list(g)].mean(0),1));k=int((T-2.2-t0)*30);fl.append((T-2.2,*out[k][[g[0],g[2]]].mean(0),2))
    ds=np.array(dec);
    np.savez('cache/B.npz',P=out,t0=t0,dec=ds,T4=np.array(T4),fl=np.array(fl),grp=np.array(grp),fails=np.array(fails))
if 'A' in sys.argv: A()
if 'B' in sys.argv: Bsim()
