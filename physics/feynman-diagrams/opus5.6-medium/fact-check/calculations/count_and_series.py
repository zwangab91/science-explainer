from fractions import Fraction as R
def factorial2(n):
    r=1
    while n>1: r*=n; n-=2
    return r
import mpmath as mp
# zero-dimensional QED: every photon contraction counts 1, closed loops with an odd number of photons dropped (Furry)
N=6; M=2*N+2
def mul(a,b): 
    c=[R(0)]*(M+1)
    for i,x in enumerate(a):
        if x: 
            for j,y in enumerate(b):
                if i+j<=M: c[i+j]+=x*y
    return c
S=[R(1)]*(M+1)                      # 1/(1-x), open electron line
W=[R(0)]*(M+1); W[0]=R(1); c=R(1)   # (1-x^2)^(-1/2) closed loops
for k in range(1,M//2+1): c=c*R(2*k-1,2*k); W[2*k]=c
def avg(p): # series in g=e^2 : <phi^{2n}>=(2n-1)!!
    q=mul(p,W); return [q[2*n]*factorial2(2*n-1) if n else q[0] for n in range(M//2+1)]
def sm(a,b): L=len(a); return [sum(a[i]*b[n-i] for i in range(n+1)) for n in range(L)]
def inv(a):
    L=len(a); b=[1/a[0]]
    for n in range(1,L): b.append(-sum(a[i]*b[n-i] for i in range(1,n+1))/a[0])
    return b
Z=avg([R(1)]+[R(0)]*M); Zi=inv(Z)
s1=sm(avg(S),Zi); s2=sm(avg(mul(S,S)),Zi)
G4=[a-b for a,b in zip(s2,sm(s1,s1))]
print('two electrons:',[str(v) for v in G4[1:6]])
x=[R(0),R(1)]+[R(0)]*(M-1)
sx=sm(avg(mul(S,x)),Zi)[1:]; d=sm(avg(mul(x,x)),Zi)[1:]
L=min(len(sx),len(d)); G=sm(sm(sx[:L],inv(sm(s1[:L],s1[:L]))),inv(d[:L]))
print('vertex 1PI:',[str(v) for v in G[:6]])
mp.mp.dps=25
C=[mp.mpf(1)/2,mp.mpf('-0.328478965579193'),mp.mpf('1.181241456587'),mp.mpf('-1.9122457649'),mp.mpf('5.891')]
for nm,ai in(('Paris',"137.035999206"),('Berkeley',"137.035999046")):
    a=1/mp.mpf(ai)/mp.pi; t=mp.mpf(1); print(nm)
    for i,c in enumerate(C): t+=c*a**(i+1); print(i+1,mp.nstr(t,15))
    A2mu=[None,mp.mpf('5.19738676e-7'),mp.mpf('-7.37394170e-6'),mp.mpf('9.161970703e-4')]
    A2ta=[None,mp.mpf('1.83790e-9'),mp.mpf('-6.5830e-8'),mp.mpf('7.42924e-6')]
    md=sum((A2mu[k]+A2ta[k])*a**(k+1) for k in(1,2,3)); had=mp.mpf('1.693e-12');wk=mp.mpf('0.03053e-12')
    print('mass-dep QED',mp.nstr(md,5),'total',mp.nstr(t+md+had+wk,15),'vs meas diff ppt',mp.nstr((t+md+had+wk-mp.mpf('1.00115965218059'))*1e12,4))
print('older 6.675 shift',mp.nstr((mp.mpf('6.675')-mp.mpf('5.891'))*(1/mp.mpf('137.036')/mp.pi)**5,4))
print('A5 area',12672*.21*.148,'FIBA',28*15,'NBA',94*50*.3048**2, 12672*.21*.148/420, 132*96)
