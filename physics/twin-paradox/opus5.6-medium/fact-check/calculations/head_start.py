"""Fact-check of the Twin Paradox, 11:31 cut: the new passages at 4:33 to 5:07 and 5:34 to 8:03.
Units: years and light-years, so light moves at 1. Only two inputs: 4 light-years and 0.8 of light speed.
Run: python3 head_start.py (no extra packages)."""
from math import sqrt
V, L = .8, 4.
g = 1/sqrt(1 - V*V)
def outbound(t, x, v=V):
    """A moment and place on Ben's map, carried over to Ada's outbound map (Lorentz transformation)."""
    k = 1/sqrt(1 - v*v); return k*(t - v*x), k*(x - v*t)

print("A. How fast does Ada go on her outbound map after the turn? (4:33 to 5:07)")
t1, x1 = outbound(L/V, L); t2, x2 = outbound(2*L/V, 0)
w = (x1 - x2)/(t2 - t1); r = sqrt(1 - w*w)
print("   from the turn and the reunion themselves: speed %.4f, chase %.3f years" % (w, t2 - t1))
print("   the printed rule (0.8 + 0.8) / (1 + 0.8 x 0.8) = %.4f; printed triangle root(1 - 0.9756^2) = %.3f" % ((V+V)/(1+V*V), sqrt(1 - .9756**2)))
print("   printed sums with the digits shown: 3 x 0.8 = %.1f; 2.4 / (0.9756 - 0.8) = %.2f; 13.7 x 0.6 = %.2f; 13.7 x 0.22 = %.2f" % (3*.8, 2.4/(.9756-.8), 13.7*.6, 13.7*.22))
print("   unrounded: Ben ages %.3f, Ada %.3f" % ((t2-t1)/g, (t2-t1)*r))

print("B. One flash from halfway starts both clocks (5:34 to 7:07)")
tf = -L/2                                          # Ben's map: 2 light-years each way, so 2 years before Ada leaves
fo, _ = outbound(tf, L/2); so, _ = outbound(0, L); bo, _ = outbound(0, 0)
print("   Ben's map: flash at %.0f, both clocks start at 0, %.0f when Ada arrives" % (tf, L/V))
print("   outbound map, from the events: flash at %.2f, star's clock starts at %.3f, Ben's at %.0f" % (fo, so, bo))
half = L/g/2; a, b = half/(1+V), half/(1-V)
print("   outbound map, from the two races: 1.2 / 1.8 = %.3f, 1.2 / 0.2 = %.1f, head start %.3f, x 0.6 = %.3f" % (a, b, b-a, (b-a)/g))
print("   the flash goes off 2 years before the goodbye on Ben's map and %.0f years before it on Ada's" % -fo)

print("C. Does the shortcut always work? races x slow clock against speed x distance")
for v in (.1, .3, .6, .8, .95):
    for d in (1., 4., 10.):
        k = 1/sqrt(1-v*v); h = d/k/2; race = (h/(1-v) - h/(1+v))/k; assert abs(race - v*d) < 1e-9
print("   yes, at 5 speeds and 3 distances")

print("D. From 3.2 to 5, 1.8 and 8.2 (7:07 to 8:05)")
gap = V*L; star = gap + 3/g
print("   star's clock beside Ada: 3.2 + 3 x 0.6 = %.1f; Ben before the turn %.1f, after it %.1f, jump %.1f" % (star, star-gap, star+gap, 2*gap))
print("   homebound map: now Ben's clock meets the light and the star's runs away: Ben's starts %.2f years early, x 0.6 = %.1f ahead" % (b-a, (b-a)/g))

print("E. Ages read off the screen (shown values, film time)")
def map2(ben):                                     # Ben's age after the turn -> Ada's age at the same moment of map 2
    return 3 + (ben*g - 3)*r
for s, ben, ada in (("4:25", 2.3, 3.2), ("4:29", 2.7, 3.3), ("4:36", 3.0, 3.4), ("4:46", 3.3, 3.6), ("4:56", 3.6, 3.7), ("5:03", 3.9, 3.8), ("5:06", 6.0, 4.5), ("5:10", 8.7, 5.5), ("5:14", 10., 6.)):
    c = map2(ben); print("   %s map 2: Ben %.1f, Ada %.1f, calculated %.2f %s" % (s, ben, ada, c, "ok" if abs(c-ada) <= .07 else "CHECK"))
for s, shown, calc in (("5:55 Ada when clocks say 1", .6, 1/g), ("7:10 star when Ada is 1.8", 4.3, gap+1.8/g), ("7:10 Ben when Ada is 1.8", 1.1, 1.8/g), ("7:42 Ben when Ada is 0.7", .4, .7/g),
                       ("8:20 telescope when Ada is 0.6", .2, .6/3), ("9:00 Ben, light 0.5 years out", 1.3, 1+.5/g), ("9:25 Ben, light 2.8 years out", 2.7, 1+2.8/g), ("9:30 Ben, light 11.4 years out", 7.8, 1+11.4/g),
                       ("9:55 map when Ada is 3.9", 8.8, 8.2+.9/g), ("9:55 telescope when Ada is 3.9", 3.8, 1+.9*3), ("10:00 map when Ada is 5.5", 9.7, 8.2+2.5/g), ("10:00 telescope when Ada is 5.5", 8.6, 1+2.5*3)):
    print("   %-34s shown %.1f, calculated %.2f %s" % (s, shown, calc, "ok" if abs(shown-calc) <= .2 else "CHECK"))

print("F. Drawn to scale? Clock centers on the outbound map in a 640-pixel-wide frame: Ben at 452 before the flash, 188 as Ada leaves")
px = (452-188)/(V*b); print("   %.0f pixels a light-year; clocks should be %.0f apart, drawn 132; at 6:13 (star's clock 0.5) Ben's should be at %.0f, drawn 388; at 6:16 (2.0) at %.0f, drawn 279" % (px, px*L/g, 452-px*V*(a+.5*g), 452-px*V*(a+2*g)))
