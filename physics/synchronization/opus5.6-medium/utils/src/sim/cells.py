# pacemaker cells: each has its own rate (spread 6%), each pulls on its nearest 80 neighbours. Pull strength is our choice.
import numpy as np,json
rg=np.random.default_rng(5);n=2200
P=[]
while len(P)<n:                                  # packed in a flattened spindle, no two too close
    c=rg.uniform(-1,1,(400,3));c=c[(c**2).sum(1)<1]*[2.6,1.0,.55]
    for q in c:
        if len(P)<n and (not P or np.min(((np.array(P)-q)**2).sum(1))>.0095*1.0):P.append(q)
P=np.array(P);D=np.linalg.norm(P[:,None]-P[None],axis=2);N=np.argsort(D,1)[:,1:81];w=1.1*(1+.06*rg.standard_normal(n));ph=rg.random(n);dt=1/120;K0=16;O=[];R=[]
for k in range(int(16/dt)):
    K=K0*np.clip((k*dt-4)/2,0,1)                # neighbours start to feel each other after 4 s
    ph=ph+dt*(w+K/(2*np.pi)*np.sin(2*np.pi*(ph[N]-ph[:,None])).mean(1))
    if k%4==0:O.append(ph.copy())
    if k%120==0:R.append(abs(np.exp(2j*np.pi*ph).mean()))
print('cells R each second',np.round(R,2));O=np.array(O,np.float32);O.tofile('../web/sim/cells.bin');json.dump(np.round(P,3).tolist(),open('../web/sim/cells.json','w'));print(O.shape)
