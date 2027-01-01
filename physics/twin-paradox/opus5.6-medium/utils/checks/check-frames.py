import numpy as np
g=lambda v:1/np.sqrt(1-v*v)
B=lambda T,X,v:np.array([g(v)*(T-v*X),g(v)*(X-v*T)])
S,C,R=(0,0),(5,4),(10,0)
for v in(.8,-.8,0,.5):
    s,c,r=[B(*e,v) for e in(S,C,R)]
    iv=lambda a,b:np.sqrt((b-a)[0]**2-(b-a)[1]**2); sp=lambda a,b:(b-a)[1]/(b-a)[0]
    print(f'frame {v:+}: turn {c.round(3)} reunion {r.round(3)} | Ada legs dt {(c-s)[0]:.3f},{(r-c)[0]:.3f} v {sp(s,c):+.4f},{sp(c,r):+.4f} age {iv(s,c)+iv(c,r):.4f} | Ben v {sp(s,r):+.3f} age {iv(s,r):.4f}')
# Ben's age simultaneous with the turn in each Ada frame
print('Ben age at the turn: out',5-.8*4,' home',5+.8*4,' skipped',2*.8*4)
# The numbers on the three maps, worked out without the frame transformation above
v=.8;w=2*v/(1+v*v)                      # Ada's homebound speed on the map that keeps coasting
head=v*3;chase=head/(w-v)               # Ben's head start (light-years) and how long the chase lasts there
r=lambda q:np.sqrt(1-q*q)
print(f'map 2: Ada stands still 3 years, Ben ages {3*r(v):.3f}; chase at {w:.4f} c lasts {chase:.3f} years, clock rate {r(w):.4f}')
print(f'       Ben {3*r(v):.3f} + {chase*r(v):.3f} = {3*r(v)+chase*r(v):.3f}, Ada 3 + {chase*r(w):.3f} = {3+chase*r(w):.3f}')
a,z=5-v*4,5+v*4                         # Ben's age on her two "now" lines at the turn (year 5, 4 light-years away): no use of the final 10
print(f'map 3: Ben {a:.3f} before the turn (3 x 0.6 = {3*r(v):.3f}), {z:.3f} after it, jump {z-a:.3f}; {a:.3f} + {z-a:.3f} + {3*r(v):.3f} = {a+(z-a)+3*r(v):.3f}; Ada 3 + 3')
print(f'light clock: 4 / 0.8 = {4/v}, sqrt(5^2 - 4^2) = {np.sqrt(5**2-4**2)}, ratio {np.sqrt(5**2-4**2)/5}')
# One flash from halfway starts two clocks 4 light-years apart, seen from Ada's outbound map
half=4*r(v)/2;t1,t2=half/(1+v),half/(1-v)
print(f'flash: star clock starts at {t1:.3f}, Ben clock at {t2:.3f}; the star clock then shows {(t2-t1)*r(v):.3f} = 0.8 x 4 = {v*4:.3f}')
# What each twin sees in a telescope: the age of the other when the light now arriving left
ada=lambda T:T*.6 if T<=10 else None;x=lambda T:v*T if T<=5 else 8-v*T
print('Ada sees Ben at her age 0..6:',[round(float(T-x(T)),3) for T in (np.arange(7)/.6)],' (0 to 1 going out, 1 to 10 coming home)')
E_=lambda T:(T/(1+v) if T<=9 else 9/(1+v)+(T-9)/(1-v))   # when the light Ben receives at year T left Ada
print('Ben sees Ada at year 0,3,6,9,9.5,10:',[round(.6*E_(T),3) for T in (0,3,6,9,9.5,10)])
gm=1/r(v)
for nm,q in(('outbound',v),('homebound',-v)):
    trip=gm*((5-q*4)-(1-q*0));print(f'light that left Ben at 1: trip on the {nm} map {trip:.3f} years, Ben ages {trip*r(v):.3f}, so now {1+trip*r(v):.3f}')
# the reasons shown for the helper numbers
w=(0.8+0.8)/(1+0.8*0.8);print(f"speed home on map 2: {w:.4f}; clock rate {(1-w*w)**.5:.4f}; chase 2.4/({w:.4f}-0.8) = {2.4/(w-0.8):.2f} years, with the rounded 0.9756: {2.4/(0.9756-0.8):.2f}")
a,b=1.2/1.8,1.2/0.2;print(f"flash: star's clock after {a:.3f} years, Ben's after {b:.3f}; head start {b-a:.3f} x 0.6 = {(b-a)*.6:.3f}")
print(f"her own clock counts {12*(1-w*w)**.5:.2f} of the 12 years on the homebound map")
