import numpy as np, itertools
# 1 classical: all 16 deterministic plans. answer bits 0/1; question 0=blue 1=red; win iff a^b == x&y
w=[sum((a[x]^b[y])==(x&y) for x in(0,1) for y in(0,1)) for a in itertools.product((0,1),repeat=2) for b in itertools.product((0,1),repeat=2)]
print('wins of 4 over 16 plans:',{k:w.count(k) for k in set(w)})
# 2 quantum: Phi+ and spin measurement at angle t in the x-z plane
X=np.array([[0,1],[1,0]]);Z=np.diag([1,-1]);I=np.eye(2);phi=np.array([1,0,0,1])/2**.5
S=lambda t:np.cos(t)*Z+np.sin(t)*X
P=lambda t,s:(I+(1-2*s)*S(t))/2
def p(ta,tb):return np.array([[phi@np.kron(P(ta,a),P(tb,b))@phi for b in(0,1)] for a in(0,1)])
d=np.pi/180;A=[0,90*d];B=[45*d,-45*d]
tot=0
for x in(0,1):
  for y in(0,1):
    q=p(A[x],B[y]);win=sum(q[a,b] for a in(0,1) for b in(0,1) if (a^b)==(x&y));tot+=win/4;print(x,y,'match',round(q[0,0]+q[1,1],4),'win',round(win,4),'marginals',q.sum(1).round(3),q.sum(0).round(3))
print('quantum win',tot,np.cos(np.pi/8)**2)
for t in(0,45,90,135,180):q=p(.3,.3+t*d);print(t,'agree',round(q[0,0]+q[1,1],4),'=cos^2(t/2)',round(np.cos(t*d/2)**2,4))
# 3 Tsirelson: B^2 = 4 I - [A0,A1][B0,B1] => |B|<=2sqrt2 ; numeric max over random angles
r=np.random.default_rng(0);best=0
for _ in range(4000):
  a0,a1,b0,b1=r.uniform(0,2*np.pi,4);O=np.kron(S(a0),S(b0)+S(b1))+np.kron(S(a1),S(b0)-S(b1));best=max(best,np.linalg.eigvalsh(O)[-1])
print('max S numeric',best,2*2**.5,'-> win',.5+2*2**.5/8)
# 4 Delft: 196/245
from scipy.stats import binom
print('Delft',196/245,'simple binomial p at .75',binom.sf(195,245,.75),'Zurich win',.5+2.0747/8)
print('Earth-Moon light s',(384400-6371-1737)/299792.458,384400/299792.458,'1280 m us',1280/299.792458)
