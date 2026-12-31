import numpy as np,json,sys
S0=int(sys.argv[1]) if len(sys.argv)>1 else 0
C=json.load(open('src/cues.json'));at=lambda i,f=0:C[i]['s']+f*(C[i]['e']-C[i]['s'])
# ---- vortex lattice in a slab, London theory, triangular lattice, matched to vacuum above
d,h,lam0,xi=1.28,.45,.10,.04
b=4*np.pi/np.sqrt(3)/d;g1=b*np.array([np.sqrt(3)/2,-.5]);g2=b*np.array([0,1.]);n=np.arange(-18,19)
G=np.array([i*g1+j*g2 for i in n for j in n if (i,j)!=(0,0)]);Gm=np.hypot(*G.T);k=Gm*xi<4;G,Gm=G[k],Gm[k]
def coef(lam):
    S=np.exp(-Gm**2*xi**2/2)/(1+(lam*Gm)**2);kp=np.sqrt(Gm**2+1/lam**2);x=kp*h
    den=kp*np.tanh(x)+Gm; return S,kp,-Gm*S/den,S*kp*np.tanh(x)/den   # A is times cosh(x)
def fld(p,z,co):
    S,kp,A,Cc=co;az=abs(z);ph=p@G.T;c,s=np.cos(ph),np.sin(ph)
    if az<=h: r=np.exp(kp*(az-h))*(1+np.exp(-2*kp*az))/(1+np.exp(-2*kp*h));r2=np.exp(kp*(az-h))*(1-np.exp(-2*kp*az))/(1+np.exp(-2*kp*h));Z=S+A*r;dZ=A*kp*r2*np.sign(z)
    else: Z=Cc*np.exp(-Gm*(az-h));dZ=-Gm*Z*np.sign(z)
    return 1+c@Z, -(s*(dZ/Gm**2))@G
lat=[np.array([d,0]),np.array([d/2,d*np.sqrt(3)/2])]
sm=d/np.sqrt(7);ang=np.arctan2(np.sqrt(3)/2,2.5)
seeds=np.array([[0,0]]+[[sm*np.cos(ang+i*np.pi/3),sm*np.sin(ang+i*np.pi/3)] for i in range(6)])
zs=np.r_[np.linspace(4.5,1.5,8)[:-1],np.linspace(1.5,0,38)];out=[]
if __name__=='__main__':
    for s in np.linspace(0,1,36):
        T=1-.8*s;lam=lam0/np.sqrt(max(1-T**4,1e-7));co=coef(lam);p=seeds.copy();tr=[p.copy()]
        for a,bb in zip(zs[:-1],zs[1:]):
            m=6;hh=(bb-a)/m;z=a
            for _ in range(m):
                f=lambda q,zz:(lambda r:r[1]/r[0][:,None])(fld(q,zz,co))
                k1=f(p,z);k2=f(p+hh/2*k1,z+hh/2);k3=f(p+hh/2*k2,z+hh/2);k4=f(p+hh*k3,z+hh);p=p+hh/6*(k1+2*k2+2*k3+k4);z+=hh
            tr.append(p.copy())
        out.append(np.round(np.array(tr),4).tolist())
    json.dump(dict(zs=zs.tolist(),fr=out),open('assets/sup.json','w'))
    e=np.array(out[-1]);print('final radius in slab centre',np.hypot(*e[-1].T),'at top',np.hypot(*e[0].T))
    # ---- compass needles: planar rotors, I th'' = J sum sin(dth) - g th' + noise
    nx,ny=46,30;fps=30;t0=at('g1')-.6;t1=at('h1')+.8;F=int((t1-t0)*fps)
    tq=at('g2',.44);tw=at('g3',.12);best=None
    for seed in range(S0,S0+45,3):
        r=np.random.RandomState(seed);th=r.rand(ny,nx)*2*np.pi;v=r.randn(ny,nx)*1.3;dt=.05;rec=[];simw=0
        for fr in range(F):
            t=t0+fr/fps;hot=t<tq;wave=t>=tw;rate=5 if hot else(5+70*min(1,(t-tq)/.8) if t<tw-.6 else 10);T=2.2 if hot else 0;g=.4 if hot else(.45 if not wave else 0.)
            N=max(1,int(round(rate/fps/dt)));h_=rate/fps/N
            for _ in range(N):
                a=np.zeros_like(th);dx=np.sin(th[:,1:]-th[:,:-1]);dy=np.sin(th[1:]-th[:-1]);a[:,:-1]+=dx;a[:,1:]-=dx;a[:-1]+=dy;a[1:]-=dy
                gg=g+ (np.clip((np.arange(nx)-35)/11,0,1)**2*.8 if wave else 0)
                v+=h_*(a-gg*v)+(np.sqrt(2*g*T*h_)*r.randn(ny,nx) if T else 0)
                if wave:
                    simw+=h_;w=2*np.sin(np.pi/22);e=min(1,simw/12);v[:,0]=0;th[:,0]=ref[:,0]+.75*e*np.sin(w*simw)
                th=th+h_*v
            if t<tw:mu=np.angle(np.exp(1j*th).mean());ref=th-((th-mu+np.pi)%(2*np.pi)-np.pi)
            rec.append(th.copy())
        i=int((tw-t0)*fps);j=int((at('g2',.72)-t0)*fps);m1=abs(np.exp(1j*rec[j]).mean());m2=abs(np.exp(1j*rec[i-1]).mean());mu=np.angle(np.exp(1j*rec[i-1]).mean());sp=np.ptp((rec[i-1]-mu+np.pi)%(2*np.pi)-np.pi);m1>.85 and print(seed,'order',m1,m2,'spread',sp)
        if sp<.4 and(best is None or m1>best[0]):best=(m1,rec,i,seed)
    m1,rec,i,seed=best;rec=np.array(rec);rec+=1.9-np.angle(np.exp(1j*rec[i-1]).mean());print('use',seed)
    np.savez('assets/n%d.'%S0+'npz',rec=rec[::5]);rec.astype('<f4').tofile('assets/n%d.'%S0+'bin');json.dump(dict(t0=t0,F=F,nx=nx,ny=ny),open('assets/n%d.'%S0+'json','w'))
