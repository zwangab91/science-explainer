# Independent maximum-likelihood imaging of the public EHT 2017 M87* data (EHT 2019-D01-01), written for this film.
import numpy as np,sys,itertools,os
from scipy.optimize import minimize
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'csv','SR1_M87_2017_%s_%s_hops_netcal_StokesI.csv')
UAS=np.pi/180/3600*1e-6
def load(day,bands=('lo','hi'),gap=.06,sysn=.02):
    out=[]
    for b in bands:
        rows=[l.strip().split(',') for l in open(D%(day,b)) if l[0]!='#']
        t=np.array([float(r[0]) for r in rows]);bl=[(r[1],r[2]) for r in rows];x=np.array([[float(q) for q in r[3:]] for r in rows])
        ts=np.unique(t);sc=np.concatenate([[0],np.cumsum(np.diff(ts)>gap)]);S=dict(zip(ts,sc))
        g={}
        for i in range(len(t)): g.setdefault((S[t[i]],bl[i]),[]).append(i)
        for (s,p),I in g.items():
            I=np.array(I);w=1/x[I,4]**2;v=x[I,2]*np.exp(1j*np.radians(x[I,3]));V=(w*v).sum()/w.sum()
            sg=max(1/np.sqrt(w.sum()),0);sg=np.hypot(sg,sysn*abs(V));out.append((b,s,t[I].mean(),p[0],p[1],x[I,0].mean(),x[I,1].mean(),V,sg))
    return out
def closures(o):
    cp=[]
    for key in sorted({(r[0],r[1]) for r in o}):
        R={(r[3],r[4]):i for i,r in enumerate(o) if (r[0],r[1])==key};st=sorted({a for k in R for a in k})
        def get(a,b): return (R[(a,b)],1) if (a,b) in R else (R[(b,a)],-1) if (b,a) in R else None
        ref='AA' if 'AA' in st else st[0]
        for a,b in itertools.combinations([s for s in st if s!=ref],2):
            q=[get(ref,a),get(a,b),get(b,ref)]
            if None in q or any({x,y} in({'AA','AP'},{'JC','SM'}) for x,y in((ref,a),(a,b),(b,ref))): continue
            cp.append(q)
    return cp
class Imager:
    def __init__(s,o,n=56,fov=120):
        s.o=[r for r in o if {r[3],r[4]} not in({'AA','AP'},{'JC','SM'})];s.n=n;s.fov=fov;px=fov/n
        s.x=(np.arange(n)-(n-1)/2)*px;X,Y=np.meshgrid(-s.x,-s.x) # col 0 = east (x>0), row 0 = north
        s.X,s.Y=X.ravel(),Y.ravel();u=np.array([r[5] for r in s.o]);v=np.array([r[6] for r in s.o])
        s.A=np.exp(2j*np.pi*UAS*(np.outer(u,s.X)+np.outer(v,s.Y)));s.V=np.array([r[7] for r in s.o]);s.s=np.array([r[8] for r in s.o]);s.u,s.v=u,v
        s.cp=closures(s.o);s.ci=np.array([[q[0] for q in c] for c in s.cp]);s.cs=np.array([[q[1] for q in c] for c in s.cp])
        s.cph=(s.cs*np.angle(s.V[s.ci])).sum(1);s.csg=np.sqrt(((s.s/abs(s.V))[s.ci]**2).sum(1))
    def obj(s,z,mode,F,pri,al):
        I=np.exp(z);M=s.A@I;g=np.zeros(len(I));f=0
        def back(dM): return (s.A.conj().T@dM).real   # dM = df/dRe + i df/dIm
        if 1:
            ax=al['amp']*(mode=='clo');a=abs(M);r=(a-abs(s.V)*s.gc)/s.sa;f+=ax*(r**2).mean();dM=ax*2*r/s.sa*M/a/len(r)
            ph=(s.cs*np.angle(M[s.ci])).sum(1)-s.cph;w=1/s.csg**2;f+=al['cp']*2*(w*(1-np.cos(ph))).mean();dph=al['cp']*2*w*np.sin(ph)/len(ph)
            np.add.at(dM,s.ci.ravel(),((dph[:,None]*s.cs)*(1j*M[s.ci]/abs(M[s.ci])**2)).ravel());g+=back(dM)
        if mode!='clo':
            d=M-s.Vc;f+=al['vis']*(abs(d)**2/s.sv**2).mean();g+=back(al['vis']*2*d/s.sv**2/len(d))
        T=I.sum();f+=al['flux']*(T/F-1)**2;g+=al['flux']*2*(T/F-1)/F
        cx,cy=(I*s.X).sum()/T,(I*s.Y).sum()/T;f+=al['com']*(cx**2+cy**2)/100;g+=al['com']*(2*cx*(s.X-cx)+2*cy*(s.Y-cy))/T/100
        f+=al['ent']*(I*np.log(I/pri)).sum()/F;g+=al['ent']*(np.log(I/pri)+1)/F
        J=I.reshape(s.n,s.n);dx=np.diff(J,axis=1);dy=np.diff(J,axis=0);k=al['tsv']*s.n**2/F**2;f+=k*((dx**2).sum()+(dy**2).sum());G=np.zeros_like(J);G[:,1:]+=dx;G[:,:-1]-=dx;G[1:]+=dy;G[:-1]-=dy;g+=2*k*G.ravel()
        if al.get('tv'):
            e=1e-6;dx=np.zeros_like(J);dy=np.zeros_like(J);dx[:,:-1]=np.diff(J,axis=1);dy[:-1]=np.diff(J,axis=0);t=np.sqrt(dx**2+dy**2+e**2);k=al['tv']/F;f+=k*t.sum();G=np.zeros_like(J);a,b=dx/t,dy/t;G-=a+b;G[:,1:]+=a[:,:-1];G[1:]+=b[:-1];g+=k*G.ravel()
        return f,g*I
    def gains(s,I,ampp=.15,lm=1.):
        M=s.A@I;s.Vc=s.V.copy();s.gn={}
        for key in sorted({(r[0],r[1]) for r in s.o}):
            idx=[i for i,r in enumerate(s.o) if (r[0],r[1])==key];st=sorted({a for i in idx for a in s.o[i][3:5]});n=len(st);J={a:i for i,a in enumerate(st)}
            a=np.array([J[s.o[i][3]] for i in idx]);b=np.array([J[s.o[i][4]] for i in idx]);V=s.V[idx];m=M[idx];sg=s.s[idx];pr=np.array([lm if q=='LM' else ampp for q in st])
            def fn(p):
                g=np.exp(p[:n]+1j*p[n:]);r=(V-g[a]*g[b].conj()*m)/sg;return np.concatenate([r.real,r.imag,p[:n]/pr,[p[n:].mean()]])
            from scipy.optimize import least_squares
            best=None
            for k in range(3):
                p0=np.zeros(2*n);
                if k: p0[n:]=np.random.default_rng(k).uniform(-2,2,n)
                q=least_squares(fn,p0,max_nfev=60)
                if best is None or q.cost<best.cost:best=q
            g=np.exp(best.x[:n]+1j*best.x[n:]);s.Vc[idx]=V/(g[a]*g[b].conj());s.gn[key]=dict(zip(st,abs(g)))
        s.sv=s.s*abs(s.Vc)/abs(s.V)
    def chi(s,I):
        M=s.A@I;ph=(s.cs*np.angle(M[s.ci])).sum(1)-s.cph;return (2*(1-np.cos(ph))/s.csg**2).mean(),(abs(M-s.Vc)**2/s.sv**2).mean() if hasattr(s,'Vc') else -1
    def run(s,F=.6,start='gauss',w=40,ent=1.,tsv=1.,tv=0.,rounds=8,cb=None):
        from scipy.ndimage import gaussian_filter
        R=np.hypot(s.X,s.Y)
        p=np.exp(-R**2/2/(w/2.355)**2) if start=='gauss' else 1/(1+np.exp((R-w/2)/3)) if start=='disc' else np.exp(-((s.X-10)**2+s.Y**2)/2/8**2)+np.exp(-((s.X+10)**2+s.Y**2)/2/8**2)
        pri=p+1e-4*p.max();pri*=F/pri.sum();z=np.log(pri);al=dict(amp=1,cp=1,vis=1,flux=100,com=1,ent=ent,tsv=tsv,tv=tv)
        lm=np.array(['LM' in r[3:5] for r in s.o]);s.gc=1.;s.sa=np.sqrt(s.s**2+(np.where(lm,.5,.2)*abs(s.V))**2);blur=8/(s.fov/s.n)
        opt=lambda mode,z,k:minimize(s.obj,z,args=(mode,F,pri,al),jac=True,method='L-BFGS-B',options=dict(maxiter=k,maxcor=20),callback=cb).x
        rz=lambda z,b:np.log(gaussian_filter(np.exp(z).reshape(s.n,s.n),b,mode='constant').ravel()+1e-7*F)
        for k in range(4): z=opt('clo',z,250);z=rz(z,blur)
        for k in range(rounds):
            s.gains(np.exp(z)*F/np.exp(z).sum());z=opt('vis',rz(z,blur*(1-.5*k/rounds)),250)
        s.gains(np.exp(z));z=opt('vis',z,250);return np.exp(z)
def ring(s,I,blur=0):
    from scipy.ndimage import gaussian_filter,map_coordinates
    J=I.reshape(s.n,s.n);px=s.fov/s.n
    if blur:J=gaussian_filter(J,blur/2.355/px)
    best=None;th=np.linspace(0,2*np.pi,180,endpoint=False);r=np.linspace(8,50,170);c0=(s.n-1)/2
    for cy in np.arange(-14,14.1,1):
        for cx in np.arange(-14,14.1,1):
            P=map_coordinates(J,[c0+(cy+np.outer(r,np.sin(th)))/px,c0+(cx+np.outer(r,np.cos(th)))/px],order=1);rp=r[P.argmax(0)];q=rp.std()/rp.mean()
            if r[2]<rp.min() and rp.max()<r[-3] and rp.mean()>12 and (best is None or q<best[0]):
                Rn=P.max(0).mean();pk=P.mean(1)[abs(r-rp.mean()).argmin()];A=(P[abs(r-rp.mean())<8].mean(0)*np.exp(1j*th)).sum();best=(q,2*rp.mean(),map_coordinates(J,[[c0+cy/px],[c0+cx/px]],order=1)[0]/pk,np.degrees(np.arctan2(-A.real,-A.imag))%360)
    if best is None: return 'no ring'
    return dict(d=round(best[1],1),scatter=round(best[0],3),centre=round(float(best[2]),3),PA=round(best[3]))
