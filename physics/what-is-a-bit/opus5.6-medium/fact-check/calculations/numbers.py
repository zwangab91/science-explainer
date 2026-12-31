# Recalculate every number spoken or shown in "What Is a Bit?" from first principles (plain Python).
import math, zlib, bz2, lzma
L=math.log2; P=8.3e9
print('population 8.3e9: log2 =',round(L(P),3),' 2^33 =',2**33,' enough for all:',2**33>P)
print('halvings:',{q:round(P/2**q,1) for q in (1,2,3,4,7,10,17,20,21,23)})
n=989;c=[n]
while n>1:n=-(-n//2);c.append(n)
print('crowd count:',c,'questions',23+len(c)-1)
print('birthday before July:',round(181/365.25,4),'bits if yes',round(-L(181/365.25),3))
print('Pope, no :',-math.log1p(-1/P)/math.log(2),'bits   yes:',round(L(P),2),'bits')
print('average over the Pope question:',(-math.log1p(-1/P)/math.log(2))*(1-1/P)+L(P)/P,'bits')
print('table: 1/2',L(2),'1/4',L(4),'1/1000',round(L(1000),2),'1/million',round(L(1e6),2),'1/8.3e9',round(L(P),2))
print('hello =',' '.join(f'{ord(x):08b}' for x in 'hello'),len('hello')*8,'bits;  m =',f"{ord('m'):08b}")
print('forks: 2^10',2**10,' 2^20',2**20,' 2^60 %.2e  2^263 %.2e  2^273 %.2e  2^300 %.2e'%(2.**60,2.**263,2.**273,2.**300))
# atoms from measured densities: Planck 2018 baryon density, comoving radius 46.5 billion light years
G=6.6743e-11;Mpc=3.0857e22;h2=100e3/Mpc;rho=3*h2**2/(8*math.pi*G)*0.02237;R=46.5e9*9.4607e15;V=4/3*math.pi*R**3
mb=1.6726e-27;Nb=rho*V/mb;X=.755;atoms=Nb*(X+(1-X)/4)
print('ordinary matter %.2e kg, protons+neutrons %.2e, atoms %.2e = 2^%.1f'%(rho*V,Nb,atoms,L(atoms)))
print('range 10^78 to 10^82 = 2^%.1f to 2^%.1f'%(78*L(10),82*L(10)))
print('random letters, 27 keys:',round(L(27),3),' 26 keys:',round(L(26),3))
s=b'The cat sat on the moon';print('sentence',len(s),'characters,',8*len(s),'switches')
print('real zip-type programs on this sentence alone (bytes, from',len(s),'):',dict(deflate=len(zlib.compress(s,9)[2:-4]),bz2=len(bz2.compress(s)),xz=len(lzma.compress(s))))
T=215.68;print('film file 289370409 bytes = %.2e bits; streamed at 1, 2, 5 Mbit/s: %s million bits'%(289370409*8,[round(T*x) for x in (1,2,5)]))
# Shannon 1951, table 1, 100-letter column, unsmoothed: bounds of eq. 17
q=[80,7,0,3,4,2,1,0,0,0,0,0,0,0,1,0,2]
tot=sum(q);print('Shannon column 100: sum',tot);q=[x/tot for x in q]+[0]*(28-len(q));q=sorted(q,reverse=True)
print('  upper',round(-sum(x*L(x) for x in q if x),2),' lower',round(sum((i+1)*(q[i]-q[i+1])*L(i+1) for i in range(27)),2),'  (Shannon, smoothed: 1.3 and 0.6)')
