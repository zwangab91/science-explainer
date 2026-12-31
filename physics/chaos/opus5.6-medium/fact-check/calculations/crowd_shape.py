# Does the crowd of 1,000 pendulums settle to a shape that can be known in advance? Run: python3 crowd_shape.py PATH
# Theory: if every state of the same energy is equally likely, angles (a,b) get weight sqrt(det M(a-b)) wherever the energy allows. No motion is simulated for this curve.
import numpy as np,sys
P=sys.argv[1].rstrip('/');L=.3;mb=.25;mr=.06;g=9.81
I1=mr*L*L/3+(2*mb+mr)*L*L;I2=mr*L*L/3+mb*L*L;C=(mr/2+mb)*L*L;G1=(mr/2+2*mb+mr)*g*L;G2=(mr/2+mb)*g*L
x=(np.arange(2000)+.5)/2000*2*np.pi-np.pi;a,b=np.meshgrid(x,x,indexing='ij');E=-(G1+G2)*np.cos(2.1);w=np.sqrt(I1*I2-(C*np.cos(a-b))**2)*(-G1*np.cos(a)-G2*np.cos(b)<E)
bins=np.linspace(-62,42,27);h=lambda z,w=None:np.histogram(z,bins,weights=w)[0]
T=h((-30*np.cos(a)-30*np.cos(b)).ravel(),w.ravel());T=T/T.sum()*1000
D=np.load(P+'/src/film/cache/crowd.npy');Z=-30*np.cos(D[:,:,0])-30*np.cos(D[:,:,1])
m=lambda s,e:np.mean([h(Z[:,k]) for k in range(int(s*48),int(e*48),7)],0)
R=m(21,61.5);print('per height bin, low to high');print('theory     ',T.round(0).astype(int));print('film curve ',R.round(0).astype(int))
rng=np.random.default_rng(0);noise=np.mean([abs(rng.multinomial(1000,R/R.sum())-R).sum() for _ in range(200)])/2
print('pendulums that would have to move bins to match the film curve (pure chance alone gives about %.0f):'%noise)
for s in(1,2,3,4,5,6,7,8,9,10,12,15,20): print('  %2d s: %.0f'%(s,abs(h(Z[:,int(s*48)])-R).sum()/2))
print('film curve against theory: %.0f'%(abs(R-T).sum()/2))
