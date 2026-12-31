# Photon-by-photon simulation of light in the real IceCube array. Units: m, ns.
import numpy as np, numba as nb, json, math
C=.299792458; NP=1.31; NG=1.356   # phase index (cone angle) and group index (travel speed) near 400 nm
COSC=1/NP; G=.90
R=np.array([list(map(float,l.split())) for l in open('icecube.geo') if len(l.split())==5])
P=R[:,:3].copy(); P[:,2]+=1948.   # detector centre = 1948 m below the surface
@nb.njit
def le(z):   # effective scattering length (m) by depth: simplified from Ackermann et al. 2006 (dust layer near 2,050 m)
    d=1948-z
    dust=math.exp(-((d-2050)/45)**2)
    b=25. if d<2000 else 45.
    return 1/(1/b+dust/6.)
@nb.njit
def la(z):
    d=1948-z
    dust=math.exp(-((d-2050)/45)**2)
    a=110. if d<2000 else 190.
    return 1/(1/a+dust/25.)
CELL=20.;ORG=np.array([-640.,-640.,-640.]);NC=64
RD=6.                       # enlarged sensor radius, corrected by area
grid=-np.ones((NC,NC,NC,4),np.int32)
for i,p in enumerate(P):
    a=((p-RD-ORG)//CELL).astype(int);b=((p+RD-ORG)//CELL).astype(int)
    for x in range(a[0],b[0]+1):
        for y in range(a[1],b[1]+1):
            for z in range(a[2],b[2]+1):
                s=grid[x,y,z];k=np.where(s<0)[0]
                if len(k):s[k[0]]=i
@nb.njit
def rot(d,ct,ph):
    st=math.sqrt(max(0,1-ct*ct));x,y,z=d
    if abs(z)>.99999:return np.array([st*math.cos(ph),st*math.sin(ph),ct*(1 if z>0 else -1)])
    q=math.sqrt(1-z*z);c=math.cos(ph);s=math.sin(ph)
    return np.array([st*(x*z*c-y*s)/q+x*ct,st*(y*z*c+x*s)/q+y*ct,-st*c*q+z*ct])
@nb.njit
def run(n,pos,tim,dirs,P,grid,seed,keep,KS):
    np.random.seed(seed);H=[(0,0.)];H.pop();T=np.full((keep,KS,4),np.nan)
    for i in range(n):
        p=pos[i].copy();d=dirs[i].copy();t=tim[i];ab=-math.log(np.random.random())
        if i<keep:T[i,0,:3]=p;T[i,0,3]=t
        k=1;last=-1
        while ab>0 and k<400:
            s=-math.log(np.random.random())*le(p[2])*(1-G);dead=s/la(p[2])>ab
            if dead:s=ab*la(p[2])
            ab-=s/la(p[2]);u=0.
            while u<s:                         # march through cells looking for a sensor
                st=min(8.,s-u);m=p+d*(u+st*.5)
                a=int((m[0]-ORG[0])/CELL);b=int((m[1]-ORG[1])/CELL);c=int((m[2]-ORG[2])/CELL)
                if 0<=a<NC and 0<=b<NC and 0<=c<NC:
                    for j in range(4):
                        q=grid[a,b,c,j]
                        if q<0:break
                        if q==last:continue
                        v=P[q]-(p+d*u);w=v[0]*d[0]+v[1]*d[1]+v[2]*d[2]
                        if 0<w<=st+RD and v[0]**2+v[1]**2+v[2]**2-w*w<RD*RD:H.append((q,t+(u+w)*NG/C));last=q
                u+=st+1e-6
            p=p+d*s;t+=s*NG/C
            if i<keep and k<KS:T[i,k,:3]=p;T[i,k,3]=t
            k+=1
            if dead:break
            r=np.random.random();ct=(1+G*G-((1-G*G)/(1-G+2*G*r))**2)/(2*G)
            d=rot(d,ct,np.random.random()*6.2831853)
    return H,T
EFF=.25*.5*(.127/RD)**2       # quantum efficiency x glass/angle loss x (tube radius / enlarged radius)^2
def hits(H,ph_per):
    n=len(P);q=np.zeros(n);first=np.full(n,np.inf)
    a=np.array([h[0] for h in H]);t=np.array([h[1] for h in H]);np.add.at(q,a,ph_per*EFF)
    rng=np.random.default_rng(5);k=rng.poisson(q);o=np.argsort(t);a,t=a[o],t[o]
    out=[]
    for i in np.where(k>0)[0]:
        s=t[a==i];out.append([int(i),round(float(rng.choice(s,min(k[i],4000)).min()),1),int(k[i])])
    return out
def track(E,x0,d,L,n,seed):  # muon of E GeV from x0 along d for L metres. Light: bare cone + showers from its energy loss
    rng=np.random.default_rng(seed);d=np.array(d,float);d/=np.linalg.norm(d);s=np.arange(0,L,1.)
    base=34000*np.ones(len(s));cont=.26*0+3.6e-4*E*.917      # GeV per metre lost in showers
    w=rng.pareto(1.35,len(s));w*=(rng.random(len(s))<.25);w=np.minimum(w,60);w*=cont*len(s)/w.sum();ph=base+w*1e5
    i=rng.choice(len(s),n,p=ph/ph.sum());ss=s[i]+rng.random(n);sh=rng.random(n)>(base/ph)[i]
    c=np.full(n,COSC);c[sh]=np.clip(COSC+rng.laplace(0,.22,sh.sum()),-1,1)
    f=rng.random(n)*2*np.pi;pos=np.array(x0)+ss[:,None]*d;D=np.array([rot(d,a,b) for a,b in zip(c,f)])
    return pos,ss/C,D,ph.sum()/n,ph.sum()
def cascade(E,x0,d,n,seed):
    rng=np.random.default_rng(seed);d=np.array(d,float);d/=np.linalg.norm(d);s=rng.gamma(6,1.1,n)
    c=np.clip(COSC+rng.laplace(0,.24,n),-1,1);f=rng.random(n)*2*np.pi
    return np.array(x0)+s[:,None]*d,s/C,np.array([rot(d,a,b) for a,b in zip(c,f)]),E*1e5/n,E*1e5
def go(name,src,keep,KS,extra):
    pos,t,D,w,tot=src;H,T=run(len(pos),pos,t,D,P,grid,1,keep,KS);h=hits(H,w)
    np.nan_to_num(T,nan=-1e9).astype('<f4').tofile(f'../app/tex/{name}.bin')
    json.dump(dict(hits=h,keep=keep,KS=KS,photons=tot,**extra),open(f'../app/tex/{name}.json','w'))
    q=np.array([x[2] for x in h]);print(name,'sim',len(pos),'photons %.2g'%tot,'sensors',len(h),'pe',q.sum(),'max',q.max(),'t',min(x[1] for x in h),np.percentile([x[1] for x in h],[50,95]))
if __name__=='__main__':
    json.dump([[round(v,2) for v in p] for p in P.tolist()],open('../app/tex/doms.json','w'))
    # hero: 40 TeV muon born 60 m below the lowest sensors, heading up at a slant
    d=np.array([.52,.20,.83]);d/=np.linalg.norm(d);x0=np.array([-330.,-110.,-560.])
    n=1500000
    go('muon',track(4e4,x0,d,1600,n,3),5000,60,dict(x0=x0.tolist(),d=d.tolist(),L=1600))
    x1=[40.,-60.,-250.];go('bert',cascade(1.04e6,x1,[.3,.2,-.93],n,4),7000,80,dict(x0=x1))
    x2=[60.,110.,-330.];go('ernie',cascade(1.14e6,x2,[-.1,.3,-.95],n,6),7000,80,dict(x0=x2))
    # check: straight-line arrival times on a line fit give back the direction
    h=json.load(open('../app/tex/muon.json'))['hits'];X=P[[a[0] for a in h]];t=np.array([a[1] for a in h]);q=np.array([a[2] for a in h]);m=q>=3
    A=np.c_[t[m],np.ones(m.sum())];W=np.sqrt(q[m])[:,None];v=np.linalg.lstsq(A*W,X[m]*W,rcond=None)[0][0];u=v/np.linalg.norm(v)
    from scipy.optimize import minimize   # then fit the light-cone arrival times
    tc=math.sqrt(1-COSC**2)/COSC
    def f(p):
        dd=np.array([math.sin(p[0])*math.cos(p[1]),math.sin(p[0])*math.sin(p[1]),math.cos(p[0])]);r=X[m]-np.array(p[2:5])*100;l=r@dd;rho=np.sqrt(np.maximum(0,(r*r).sum(1)-l*l))
        te=(l+rho*(NG/math.sqrt(1-COSC**2)-1*COSC/math.sqrt(1-COSC**2)))/C;e=t[m]-te-p[5]*100;return np.sum(np.where(e>-15,np.log1p(np.maximum(e,0)/30),(e/15)**2)+np.abs(e)*.001)
    c0=X[m].mean(0);b=None
    for k in range(6):
        p0=[math.acos(u[2])+.03*(k-2),math.atan2(u[1],u[0])+.02*(k%3-1),*(c0/100),float(np.median(t))/100];r=minimize(f,p0,method='Nelder-Mead',options=dict(maxiter=6000,xatol=1e-5,fatol=1e-4));b=r if b is None or r.fun<b.fun else b
    p=b.x;dd=np.array([math.sin(p[0])*math.cos(p[1]),math.sin(p[0])*math.sin(p[1]),math.cos(p[0])])
    print('line fit off by %.2f deg'%np.degrees(np.arccos(u@d)),' cone fit off by %.2f deg'%np.degrees(np.arccos(dd@d)))
