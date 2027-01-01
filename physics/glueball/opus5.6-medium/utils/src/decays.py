# J/psi -> photon + X, X -> K0s K0s eta', K0s -> pi+ pi-, eta' -> pi+ pi- eta, eta -> 2 photons: exact kinematics, flat phase space, 1 tesla field.
import numpy as np,json,sys
r=np.random.default_rng(2370);MJ,MK,ME,MP,Me=3.0969,.497611,.95778,.13957,.547862
def lam(a,b,c): return np.sqrt(max((a*a-(b+c)**2)*(a*a-(b-c)**2),0))/(2*a)
def iso(): z=r.uniform(-1,1);f=r.uniform(0,2*np.pi);s=np.sqrt(1-z*z);return np.array([s*np.cos(f),s*np.sin(f),z])
def boost(p,P): # p in rest frame of P -> lab
    M=np.sqrt(P[0]**2-P[1:]@P[1:]);b=P[1:]/P[0];g=P[0]/M;bp=b@p[1:];b2=b@b
    return np.r_[g*(p[0]+bp),p[1:]+b*((g-1)*bp/max(b2,1e-15)+g*p[0])]
def two(P,m1,m2):
    M=np.sqrt(P[0]**2-P[1:]@P[1:]);k=lam(M,m1,m2);n=iso()*k;return boost(np.r_[np.hypot(k,m1),n],P),boost(np.r_[np.hypot(k,m2),-n],P)
def three(P,a,b,c):
    M=np.sqrt(P[0]**2-P[1:]@P[1:]);wm=lam(M,a+b,c)*lam(M-c,a,b)
    while 1:
        m=r.uniform(a+b,M-c)
        if r.uniform()*wm<lam(M,m,c)*lam(m,a,b): Q,C=two(P,m,c);A,B=two(Q,a,b);return A,B,C
def event():
    while 1:
        m=2.359+.085*np.tan(np.pi*(r.uniform()-.5))
        if 2*MK+ME+.02<m<3.0: break
    g,X=two(np.r_[MJ,0,0,0],0,m);K1,K2,E=three(X,MK,MK,ME);T=[]  # tracks: kind, charge, 4-momentum, start (m)
    for K in(K1,K2):
        d=r.exponential(.02684)*K[1:]/MK;a,b=two(K,MP,MP);T+=[('pi',1,a,d),('pi',-1,b,d)]
    a,b,e=three(E,MP,MP,Me);T+=[('pi',1,a,np.zeros(3)),('pi',-1,b,np.zeros(3))];g1,g2=two(e,0,0);T+=[('ph',0,g1,np.zeros(3)),('ph',0,g2,np.zeros(3)),('ph0',0,g,np.zeros(3))]
    s=sum(t[2] for t in T);assert np.allclose(s,[MJ,0,0,0],atol=1e-9);pcs=sum(t[2] for t in T[:-1]);assert abs(np.sqrt(pcs[0]**2-pcs[1:]@pcs[1:])-m)<1e-9
    return m,T
if __name__=='__main__':
    ev=[]
    while len(ev)<40:
        m,T=event()
        if all(abs(t[2][3])/np.linalg.norm(t[2][1:])<.80 for t in T) and all(np.hypot(*t[2][1:3])>.09 for t in T): ev.append(dict(m=m,T=[(k,q,list(p),list(d)) for k,q,p,d in T]))
    json.dump(ev,open('../data/events.json','w'));print('masses',[round(e['m'],3) for e in ev[:8]],'energy and momentum add up in every event')
