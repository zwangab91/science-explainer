# real simulated 13.6 TeV pp events (Pythia 8, Monash tune): charged + neutral final states
import pythia8mc as P,numpy as np,json
def run(proc,seed,n):
    p=P.Pythia('',False)
    for s in ['Beams:eCM = 13600.','Random:setSeed = on',f'Random:seed = {seed}','Print:quiet = on']+proc:p.readString(s)
    p.init();r=[]
    for _ in range(n):
        if not p.next():continue
        a=[(q.id(),q.charge(),q.px(),q.py(),q.pz(),q.e()) for q in p.event if q.isFinal()]
        r.append(np.array(a))
    return r,p
soft,_=run(['SoftQCD:inelastic = on'],3,300)
nch=[int((abs(e[:,1])>.5).sum()) for e in soft];nt=[len(e) for e in soft]
print('inelastic: charged mean',np.mean(nch),'median',np.median(nch),'all final median',np.median(nt),'10/90%',np.percentile(nch,[10,90]))
hard,_=run(['HardQCD:gg2gg = on','PhaseSpace:pTHatMin = 60.'],5,30)
hig,_=run(['HiggsSM:gg2H = on','25:onMode = off','25:onIfMatch = 23 23','23:onMode = off','23:onIfAny = 13'],9,600)
c=lambda L:[int((abs(e[:,1])>.5).sum()) for e in L]
print('hard',c(hard));print('higgs',c(hig))
i=int(np.argsort(c(hard))[8]);
def sc(e):
    m=e[(abs(e[:,0])==13)&(np.hypot(e[:,2],e[:,3])>7)]
    if len(m)!=4: return -9
    u=m[:,2:5]/np.linalg.norm(m[:,2:5],axis=1,keepdims=True);g=u@u.T-2*np.eye(4);return -abs(u[:,2]).max()-g.max()*.6
S=[sc(e) for e in hig];j=int(np.argmax(S));m=hig[j][abs(hig[j][:,0])==13];v=m[np.hypot(m[:,2],m[:,3])>7][:,2:].sum(0);print('4mu mass',np.sqrt(v[3]**2-(v[:3]**2).sum()),S[j])
np.savez('cache/ev.npz',hard=hard[i],higgs=hig[j]);print(c(hard)[i],c(hig)[j])
# baryon number check
bn=lambda e:int(sum(np.sign(e[:,0])*((abs(e[:,0])>1000)&(abs(e[:,0])<10000))));print('net baryons',set(bn(e) for e in soft[:300]))
