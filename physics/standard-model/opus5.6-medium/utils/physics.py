import math
# 1. apple recipe
NA=6.02214076e23; m=200.
w=.86*m; s=.14*m      # water, sugar (glucose proxy)
mol_w=w/18.015; mol_s=s/180.156
Z=mol_w*10+mol_s*96; A=mol_w*18.0+mol_s*180.0
Z*=NA;A*=NA;N=A-Z
print('apple 200 g: electrons %.2e up %.2e down %.2e'%(Z,2*Z+N,Z+2*N))
# 2. muon rate through an apple 7.5 cm wide: vertical intensity I0*cos^2, flat-detector flux 1 /cm2/min (PDG)
F=1.; I0=F/(math.pi/2); J=I0*2*math.pi/3; r=3.75
print('muons through apple /min: %.0f'%(J*math.pi*r*r))
# 3. top vs gold / tungsten
u=.93149410; print('gold atom GeV',196.96657*u,'top/gold',172.6/(196.96657*u),'mu/e',105.6583755/.51099895)
# 4. electron g/2 from alpha (QED series: Aoyama, Kinoshita, Nio 2019; hadronic+weak same paper)
C=[.5,-.328478965579193,1.181241456587,-1.912245764]
def g2(ainv,A5):
    x=1/ainv/math.pi; a=sum(c*x**(i+1) for i,c in enumerate(C))+A5*x**5
    a+=2.7475719e-12 + 1.693e-12 + .03053e-12   # mu,tau loops; hadronic; weak
    return 1+a
for n,ai in (('Rb 2020',137.035999206),('Cs 2018',137.035999046)):
    for A5 in(6.737,5.891): print(n,A5,'%.15f'%g2(ai,A5),'exp - th = %.2e'%(1.00115965218059-g2(ai,A5)))
print('1e-12 of Earth circumference: %.0f micrometres'%(40075e3*1e-12*1e6))
# 5. pp chain
mp,mn,me,md=938.27209,939.56542,.510999,1875.61294
print('p+p->d e+ nu Q = %.3f MeV; proton wait: see Adelberger 2011'%(2*mp-md-me))
print('2p alone unbound; p->n costs',mn-mp+me,'deuteron binding',mp+mn-md)
# 6. dark matter share (Planck 2018)
print('dark share of matter',.1200/(.1200+.02237))
# 7. Bohr radius vs electron mass
print('a0 at m/10: %.2f nm'%(.0529*10))
