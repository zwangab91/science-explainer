import numpy as np
I=np.eye(2);X=np.array([[0,1],[1,0]]);Y=np.array([[0,-1j],[1j,0]]);Z=np.diag([1,-1]);P=[X,Y,Z]
s=np.array([0,1,-1,0])/2**.5
bell={'opposite':np.kron(I,I)@s,'half-turn x':np.kron(I,X)@s,'half-turn y':np.kron(I,Y)@s,'half-turn z':np.kron(I,Z)@s}
assert np.allclose([[abs(np.vdot(a,b)) for a in bell.values()] for b in bell.values()],np.eye(4))
Rot={'opposite':np.diag([1,1,1]),'half-turn x':np.diag([1,-1,-1]),'half-turn y':np.diag([-1,1,-1]),'half-turn z':np.diag([-1,-1,1])}
bl=lambda r:np.real([np.trace(r@p) for p in P])
g=np.random.default_rng(1);worst=0;wp=0;wf=0
for _ in range(20000):
    v=g.normal(size=2)+1j*g.normal(size=2);v/=np.linalg.norm(v);n=bl(np.outer(v,v.conj()));psi=np.kron(v,s).reshape(4,2);tot=0
    for k,b in bell.items():
        c=b.conj()@psi;p=np.vdot(c,c).real;c=c/p**.5;m=bl(np.outer(c,c.conj()));worst=max(worst,abs(m-Rot[k]@n).max());wp=max(wp,abs(p-.25));tot=tot+p*m
        wf=max(wf,abs(Rot[k]@m-n).max())
    wp=max(wp,abs(tot).max())
print('Bob arrow = half-turned original: max error',worst);print('each answer 1/4, and four arrows cancel: max error',wp);print('after correction equals original: max error',wf)
# joint state after measurement: Alice's two particles each have zero arrow
for k,b in bell.items():
    M=np.outer(b,b.conj()).reshape(2,2,2,2);print(k,'arrows left on Alice particles',bl(np.trace(M,axis1=1,axis2=3)).round(12),bl(np.trace(M,axis1=0,axis2=2)).round(12))
# singlet opposite along any axis
e=0
for _ in range(2000):
    n=g.normal(size=3);n/=np.linalg.norm(n);S=sum(a*b for a,b in zip(n,P));e=max(e,abs(np.vdot(s,np.kron(S,S)@s).real+1))
print('entangled pair opposite on every line: max error',e)
# best strategy without entanglement (measure on random axis, resend): 2/3
c=g.uniform(-1,1,2_000_000);print('measure and phone fidelity',np.mean((1+c*c)/2))
N=7e27;b=2*N;print('bits',b,'years at 1e12 bit/s',b/1e12/3.156e7);d=(1.0**2+1.5237**2)**.5
th=np.linspace(0,2*np.pi,20001)[:-1];D=np.sqrt(1+1.5237**2-2*1.5237*np.cos(th)).mean();print('mean Earth-Mars',D,'AU',D*499.005/60,'light-min')
