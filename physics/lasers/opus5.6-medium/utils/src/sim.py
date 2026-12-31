"""Monte Carlo of light in a rod. One rule: a photon meeting a loaded atom makes a copy (same line, same direction);
meeting an empty atom it is swallowed; both with the SAME target size. Spontaneous emission is isotropic."""
import numpy as np,json,sys
L,R,N,K=10.,1.2,900,.36
def run(seed,load,tmax,seed_axis=None,inject=None,A=0.,P=0.,Rm=.75,mirrors=True,cap=420):
    g=np.random.default_rng(seed);a=np.empty((0,3))
    while len(a)<N:
        q=g.uniform(-1,1,3)*[L/2-.15,R*.93,R*.93]
        if np.hypot(q[1],q[2])<R*.93 and (len(a)==0 or np.min(((a-q)**2).sum(1))>.15**2):a=np.vstack([a,q])
    st=(g.random(N)<load).astype(int);ev=[[] for _ in range(N)];s0=st.copy()
    seg=[];act=[];dt=.02;cnt=[]
    def add(t,p,d,k):seg.append([t,*p,*d,None,k]);act.append(len(seg)-1)
    if seed_axis is not None:
        i=np.argmin(np.abs(a[:,0]-(-L/2+.5))+2*np.hypot(a[:,1],a[:,2]));st[i]=1;s0[i]=1;st[i]=0;ev[i].append([.0,0]);add(0,a[i],(1,0,0),0)
    out=lost=st_n=ab_n=0
    for n in range(int(tmax/dt)):
        t=n*dt
        if inject:
            for ti in inject:
                if ti<=t<ti+dt-1e-9:
                    q=g.uniform(-1,1,2)*R*.6;add(t,(-L/2-3,*q),(1,0,0),0)
        if act:
            S=np.array([[*seg[i][:7]] for i in act]);p=S[:,1:4]+S[:,4:7]*(t-S[:,0])[:,None];d=S[:,4:7]
            dead=set();u=g.random(len(act));inside=np.abs(p[:,0])<L/2-.05
            for k in np.nonzero((u<K*dt)&inside)[0]:
                # local mix of loaded and empty atoms just around the photon decides which happens
                near=np.nonzero(np.abs(a[:,0]-p[k,0]-.1)<.2)[0] if abs(d[k][0])>.999 else np.nonzero(((a-p[k])**2).sum(1)<.35**2)[0]
                if len(near)<5:continue
                f=st[near].mean();cp=g.random()<f;c=near[st[near]==(1 if cp else 0)];j=c[np.argmin(((a[c,1:]-p[k,1:])**2).sum(1))]
                th=t+.02
                if cp:
                    if len(act)<cap:st[j]=0;ev[j].append([round(th,3),0]);add(th,(p[k,0]+.02 if abs(d[k][0])>.999 else a[j,0],a[j,1],a[j,2]),d[k],1);st_n+=1
                else:st[j]=1;ev[j].append([round(th,3),1]);seg[act[k]][7]=th;dead.add(int(k));ab_n+=1
            keep=[]
            for k,i in enumerate(act):
                if k in dead:continue
                s=seg[i]
                if k<len(p):
                    x=p[k]+d[k]*dt
                    if abs(d[k][0])>.9999 and mirrors:
                        if x[0]>L/2 and d[k][0]>0:
                            tc=s[0]+(L/2-s[1]);s[7]=tc
                            if g.random()<Rm:seg.append([tc,L/2,s[2],s[3],-1,0,0,None,s[8]]);keep.append(len(seg)-1)
                            else:seg.append([tc,L/2,s[2],s[3],1,0,0,tc+30,2]);out+=1
                            continue
                        if x[0]<-L/2 and d[k][0]<0:
                            tc=s[0]+(s[1]+L/2);s[7]=tc;seg.append([tc,-L/2,s[2],s[3],1,0,0,None,s[8]]);keep.append(len(seg)-1);continue
                    elif np.hypot(x[1],x[2])>R*1.02 or abs(x[0])>L/2+.05:
                        if inject and x[0]<0 and d[k][0]>0:keep.append(i);continue
                        s[7]=t+9;s[8]=3 if s[8]!=0 or not inject else 4;lost+=1;continue
                keep.append(i)
            act[:]=keep
        if A:
            for j in np.nonzero((st==1)&(g.random(N)<A*dt))[0]:
                d=g.normal(size=3);d/=np.linalg.norm(d);st[j]=0;ev[j].append([round(t,3),0]);add(t,a[j],d,3)
        if P:
            for j in np.nonzero((st==0)&(g.random(N)<P*dt))[0]:st[j]=1;ev[j].append([round(t,3),1])
        cnt.append(sum(1 for i in act if abs(seg[i][4])>.999))
    for s in seg:
        if s[7] is None:s[7]=tmax+99
    return dict(atoms=np.round(a,3).tolist(),s0=s0.tolist(),ev=ev,seg=[[round(float(v),3) for v in s] for s in seg],cnt=cnt,out=out,lost=lost,stim=st_n,abs=ab_n,dt=dt)
if __name__=='__main__':
    # same rule, same rod, two starts
    e=run(3,0.,28,inject=[i*.4 for i in range(40)],A=.10,mirrors=False);thr=sum(1 for s in e['seg'] if s[8]==4)
    print('unloaded rod: 40 in,',thr,'straight through (expected %.1f)'%(40*np.exp(-K*L)),'copies',e['stim'],'swallowed',e['abs'])
    json.dump(e,open('web/a/simA.json','w'))
    best=None;KW=dict(seed_axis=1,A=.003,P=.22,cap=560)
    for s in range(260):
        q=run(s,.8,9.6,**KW);c=np.array(q['cnt']);T=[np.argmax(c>=k)*.02 if (c>=k).any() else 99 for k in(2,3,4,5,8)]
        o=[x for x in q['seg'] if abs(x[4])>.999];first_bad=(np.diff(c)<0).any()
        sc=max(T[0]-4,0)+max(2.2-T[0],0)+abs((T[2]-T[0])-(T[4]-T[2]))+max(0,1.2-(T[2]-T[0]))*3+abs(T[4]-8)+3*first_bad
        if best is None or sc<best[0]:best=(sc,s,T,int(c.max()))
    print(best);s=best[1]
    b=run(s,.8,60,**KW);c=np.array(b['cnt']);b['T']=[float(x) for x in best[2]];ot=np.array([x[0] for x in b['seg'] if x[8]==2]);print('peak',c.max(),'out',b['out'],c[::250],len(b['seg']));print('exit times',np.histogram(ot,bins=np.arange(0,61,1))[0])
    json.dump(b,open('web/a/simB.json','w'))
    # threshold check: average growth per pass vs loaded fraction
    for f in(.3,.5,.7,.8):
        m=[run(1000+k,f,9.0,seed_axis=1)['cnt'][-1] for k in range(60)];print('loaded',f,'photons after one pass %.2f'%np.mean(m),'theory %.2f'%np.exp((2*f-1)*K*8.9))
