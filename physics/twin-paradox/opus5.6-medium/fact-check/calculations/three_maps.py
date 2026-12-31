"""Fact-check of the revised Twin Paradox cut (4:59): three maps, clocks started by a flash,
and what Ada sees against what she works out. Units: years and light-years, so light has speed 1.
Run: python3 three_maps.py (no extra packages)."""
import math
v, L, T = 0.8, 4.0, 5.0                      # ship speed, distance to the star, one leg on Ben's map
r = math.sqrt(1 - v*v)                       # rate of a moving clock at 80% of light speed
def view(t, x, u):                           # Ben's map -> a map coasting at speed u
    k = 1/math.sqrt(1 - u*u); return k*(t - u*x), k*(x - u*t)
def own(a, b): return math.sqrt((b[0]-a[0])**2 - (b[1]-a[1])**2)   # years on a clock going a -> b
say = lambda s, *a: print(s % a)
say("Triangle: 5 and 4 leave %.0f; clock rate %.2f", math.sqrt(T*T - L*L), r)

say("\nEach coasting map gives the same ages")
for name, u in (("Ben's map", 0), ("Ada's outbound map", v), ("Ada's homebound map", -v)):
    a, b, c = (view(t, x, u) for t, x in ((0, 0), (T, L), (2*T, 0)))
    say("  %-20s Ben %.2f, Ada %.2f", name, own(a, c), own(a, b) + own(b, c))

(t1, x1), (t2, x2) = view(T, L, v), view(2*T, 0, v); w = abs(x2-x1)/(t2-t1); q = math.sqrt(1-w*w)
say("\nMap 2 (outbound map keeps coasting)")
say("  Ben at Ada's year %.0f: %.2f", t1, t1*r)
say("  chase lasts %.2f on this map; Ada's speed %.4f, her clock's rate %.4f", t2-t1, w, q)
say("  during the chase Ben ages %.2f and Ada %.2f", (t2-t1)*r, (t2-t1)*q)
say("  rate at exactly 98%%: %.3f; at 97.6%%: %.3f", math.sqrt(1-.98**2), math.sqrt(1-.976**2))

gap = L*r; ts, tb = gap/2/(1+v), gap/2/(1-v); head = (tb-ts)*r
say("\nClocks started by a flash from the middle, on Ada's outbound map")
say("  clocks %.2f apart; the star's starts after %.3f, Ben's after %.3f", gap, ts, tb)
say("  star's clock when Ben's starts: %.2f (speed x distance = %.2f)", head, v*L)
say("  star's clock when it reaches Ada %.0f of her years later: %.2f; Ben's: %.2f", gap/v, head + gap/v*r, gap/v*r)
say("  just after the turn: Ben %.2f, a jump of %.2f; plus %.2f on the way home = %.0f", T+v*L, 2*v*L, 3*r, T+v*L+3*r)

say("\nSeen against worked out")
say("  at the turn Ada SEES Ben at %.0f, works out %.1f before and %.1f after", T-L, T-v*L, T+v*L)
say("  Ben's flashes reach Ada at her years %s", ", ".join("%.2f" % ((n/(1-v)*r) if n <= T-L else 3+(n-(T-L))/(1+v)*r) for n in range(1, 11)))
say("  Ada's flashes reach Ben at his years %s", ", ".join("%.2f" % (n/r*(1+v) if n <= 3 else 2*T-(6-n)/r*(1-v)) for n in range(1, 7)))

# Where things are drawn at 3:24 to 3:36, read from the film's drawing code (pixels, 1920 wide)
px, ada, ben0 = 212, 1500, 1235; star0 = ben0 + gap*px; tq = (star0-ada)/(v*px)
say("\nThe picture at 3:24 to 3:36")
say("  the star's clock passes Ada reading %.2f (it should read %.0f)", (tq-ts)*r, T)
say("  when Ben's clock starts it is drawn %.1f light-years from Ada (it should be 0)", (ada-(ben0-v*tb*px))/px)
