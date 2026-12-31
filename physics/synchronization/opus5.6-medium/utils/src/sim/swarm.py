# 1,000 simulated fireflies. One rule (shape measured in Photuris frontalis, bioRxiv 2026.01.19.700439): a flash seen just before
# its own hurries the next one, a flash seen just after delays it. Nudge size is our choice. Each sees only a few near neighbours.
import numpy as np,json
rg=np.random.default_rng(7);n=1000;T=.75
z=5+rg.random(n)**.8*30;x=(rg.random(n)-.5)*(8+z*1.25);y=.25+2.6*rg.random(n)**1.6   # metres; camera looks along +z
P=np.c_[x,y,z];w=1/(T*(1+.03*rg.standard_normal(n)));D=np.linalg.norm(P[:,None]-P[None],axis=2)
A=np.zeros((n,n),bool)
for i in range(n):
    o=np.argsort(D[i])[1:19];A[i,rg.choice(o,7,replace=False)]=1    # sees 7 of the 18 nearest
eps=.055;ph=rg.random(n);dt=1/240;ON=6.5;F=[[] for _ in range(n)];R=[]
for k in range(int(30/dt)):
    ph=ph+w*dt;f=ph>=1
    if f.any():
        ph[f]-=1
        for i in np.where(f)[0]:F[i].append(round((k+1)*dt,4))
        m=A[:,f].sum(1);d=(ph+.5)%1-.5;s=-eps*(k*dt>ON)*np.sin(2*np.pi*d)*np.minimum(m,3);s[f]=0;ph=ph+s
    if k%240==0:R.append(abs(np.exp(2j*np.pi*ph).mean()))
print('fireflies R each second',np.round(R,2));json.dump(dict(P=np.round(P,3).tolist(),F=F),open('../web/sim/fly.json','w'))
