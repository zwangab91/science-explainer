import sys,numpy as np,warnings;warnings.filterwarnings('ignore')
from img import *
what,cfg=sys.argv[1],sys.argv[2]
C=dict(blob=dict(start='gauss',w=50,ent=.2,tsv=2,F=.5),disc=dict(start='disc',w=60,ent=.3,tsv=3,F=.6),two=dict(start='two',ent=.1,tsv=5,F=.6),two2=dict(start='two',ent=.1,tsv=3,F=.5))[cfg]
if what in('095','096','100','101'): o=load(what)
else:
    # synthetic truth sampled at the very same baselines, with the real error bars and random station errors
    o=load('101');rg=np.random.default_rng(3);X,Y=np.meshgrid(np.arange(-60,60.5,1),np.arange(-60,60.5,1));R=np.hypot(X,Y)
    if what=='sdisc': J=(R<35).astype(float)
    if what=='sdisc': 
        from scipy.ndimage import gaussian_filter;J=gaussian_filter(J,10/2.355)
    if what=='stwo': J=np.exp(-((X-15)**2+(Y-6)**2)/2/64)+.7*np.exp(-((X+15)**2+(Y+6)**2)/2/64)
    if what=='sring': J=np.exp(-(R-21)**2/2/9)
    J*=.6/J.sum();G={}
    n=[]
    for r in o:
        A=np.exp(2j*np.pi*UAS*(r[5]*X+r[6]*Y));V=(A*J).sum()
        g=[G.setdefault((r[0],r[1],a),np.exp(rg.normal(0,.5 if a=='LM' else .1)*.7+1j*rg.uniform(-3,3))) for a in r[3:5]]
        V=V*g[0]*g[1].conj()+r[8]*(rg.normal()+1j*rg.normal());n.append(r[:7]+(V,np.hypot(r[8],.02*abs(V))))
    o=n
s=Imager(o,48,110);H=[]
def cb(z):
    H.append(np.exp(z).reshape(48,48).astype('f4'))
I=s.run(cb=cb,**C);sel=np.unique(np.round(np.geomspace(1,len(H),160)-1).astype(int))
np.savez(os.path.dirname(os.path.abspath(__file__))+f'/../data/r_{what}_{cfg}.npz',I=I.reshape(48,48),H=np.array(H)[sel],chi=s.chi(I));print(what,cfg,'chi',np.round(s.chi(I),2),ring(s,I),'| b10',ring(s,I,10),flush=True)
