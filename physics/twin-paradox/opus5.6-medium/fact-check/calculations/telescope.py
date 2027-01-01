"""Fact-check of the 10:01 Twin Paradox cut: the chain of numbers from 4 light-years and 0.8 alone,
the telescope scene, and every pair of ages read off the screen. Units: years, light-years, light speed 1.
Run: python3 telescope.py (no extra packages)."""
import math
v, L = 0.8, 4.0
say = lambda s, *a: print(s % a)
say("The chain, in the film's order. Only 4 and 0.8 go in; 10 only comes out.")
T = L/v;                       say("  Ben, one leg: 4 / 0.8 = %.2f", T)
A = math.sqrt(T*T - L*L);      say("  Ada, one leg: root(5^2 - 4^2) = %.2f", A)
r = A/T;                       say("  clock rate: %.2f", r)
d = L*r;                       say("  star's distance on Ada's map: %.2f, reached after %.2f", d, d/v)
b1 = d/v*r;                    say("  Ben at the turn, outbound map: %.2f", b1)
w = 2*v/(1+v*v); q = math.sqrt(1-w*w); C = d/(w-v)
say("  Ada's speed on Map 2: (0.8+0.8)/(1+0.8*0.8) = %.4f, rate %.4f, chase %.3f", w, q, C)
say("  as printed on screen, 2.4 / (0.976 - 0.8) = %.2f, not 13.7; with 0.9756 it is %.2f", 2.4/(.976-.8), 2.4/(.9756-.8))
say("  Ben during the chase %.2f, Ada %.2f; totals %.2f and %.2f", C*r, C*q, b1+C*r, A+C*q)
t1, t2 = d/2/(1+v), d/2/(1-v); gap = (t2-t1)*r
say("  head start of the star's clock: light needs %.3f and %.3f years, so (%.3f) x 0.6 = %.2f; speed x distance = %.2f", t1, t2, t2-t1, gap, v*L)
say("  star's clock at the turn: %.2f; Ben %.2f before, %.2f after, jump %.2f", gap+A*r, gap+A*r-gap, gap+A*r+gap, 2*gap)
say("  on the way home Ben ages %.2f; sum %.2f", A*r, b1 + 2*gap + A*r)

say("\nThe telescope")
s0 = T - L; say("  light reaching Ada at the turn left Ben in year %.2f", s0)
for name, u in (("outbound", 1+v), ("homebound", 1-v)):
    say("  %-9s map: gap opens at %.1f a year, light under way %.3f years, Ben ages %.2f, so he is now %.2f", name, u, d/u, d/u*r, s0 + d/u*r)
say("  of those %.0f homebound-map years, Ada's own clock counts %.2f", d/(1-v), d/(1-v)*q)

# Ages read off the screen, tested against the physics for one and the same moment (n = Ada's own years)
seenB = lambda n: n/3 if n <= 3 else 1 + 3*(n-3)                     # Ben as Ada sees him
def map1(n): t = n/r; return t, seenB(n), (t/3 if t <= 9 else 3 + 3*(t-9))      # Ben, Ben seen by Ada, Ada seen by Ben
def map2(n): return (n*r if n <= 3 else b1 + (n-3)*C*r/A,)
def map3(n, after=False): return (n*r if n < 3 or (n == 3 and not after) else 2*T - (6-n)*r), seenB(n)
N = None
reads = {"Map 1": (map1, [(1.2,2.1,.4,N),(3,5,1,N),(.6,1.1,N,.4),(1.5,2.6,N,.9),(3.7,6.1,3.1,N),(6,10,10,N),(3.2,5.4,N,1.8),(4,6.7,N,2.2),(4.4,7.4,N,2.5),(5.7,9.5,N,4.5),(6,10,10,6)]),
 "Map 2": (map2, [(.6,.3),(1,.6),(1.3,.8),(3,1.8),(3,1.9),(3.2,2.3),(3.3,2.7),(3.5,3.2),(3.7,3.8),(4.7,6.3),(4.8,6.7),(5.8,9.5),(6,10)]),
 "Map 3": (map3, [(.5,.3,.2),(1.8,1.1,N),(3,1.8,1),(4,8.8,3.9),(5.5,9.7,8.4),(6,10,10)])}
say("\nAges read off the screen (rounded to one decimal)")
for name, (f, rows) in reads.items():
    bad = [x for x in rows if not any(all(y is None or abs(y-z) <= .0501 for y, z in zip(x[1:], f(n))) for n in (x[0]-.05+i/2000 for i in range(201)) if 0 <= n <= 6)]
    say("  %s: %d readings, %d wrong %s", name, len(rows), len(bad), bad or "")
say("  just after the turn: Ben %.1f, seen %.1f", *map3(3, True))
say("  light trip rows: 0.55 years -> %.2f, 1.1 -> %.2f, 9.3 -> %.2f (screen: 1.3, 1.7, 6.6)", *(1 + r*x for x in (.55, 1.1, 9.3)))
