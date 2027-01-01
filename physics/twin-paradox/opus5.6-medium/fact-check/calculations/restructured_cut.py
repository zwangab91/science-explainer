"""Twin Paradox, the 11:08 cut. Every number in the film's own order, from 4 light-years and 80% of light speed.
"Now" is worked out from light alone (one flash starts two clocks), then checked against the Lorentz transformation.
Also: the detour counter, the ages read off the screen, and the two drawings that are not to one scale.
Run: python3 restructured_cut.py (no extra packages)."""
from math import sqrt
D, v = 4.0, 0.8
ok = lambda shown, calc, tol=.051: 'ok' if abs(shown - calc) <= tol else 'WRONG'
T = D / v; h = sqrt(T**2 - D**2); r = h / T
print(f'1. Ben, one leg: {T:.2f}; clock height {h:.2f} light-years, so Ada {h:.2f} years; rate {r:.2f}; whole trip {2*T:.0f} and {2*h:.0f}')
print(f'2. On her maps Ben ages {h*r:.2f} each way, {2*h*r:.2f} together: {2*T-2*h*r:.2f} years are missing')
# One flash from halfway, on Ada's map. The clocks are L apart and move at v. One meets the light, the other runs away.
L = D * r                                   # not derived in the film: 3 years at 0.8
print(f"3. Distance on Ada's map: {h:.0f} years x 0.8 = {h*v:.2f}; 4 x 0.6 = {L:.2f}")
meet, chase = (L/2)/(1+v), (L/2)/(1-v); head = (chase-meet)*r
print(f'   light meets one clock after {meet:.3f} years and catches the other after {chase:.3f}; head start on the clock {head:.2f}')
print(f"   going out: star's clock beside Ada {head+h*r:.2f}, Ben {h*r:.2f}, behind by {head:.2f}")
print(f'   coming home, mirror image: Ben ahead by {head:.2f}, so {T+head:.2f}; step {2*head:.2f}; then {h*r:.2f} more: {T+head+h*r:.2f}')
g = 1/sqrt(1-v*v)
def now_on_earth(t, x, u): return t - u*x   # Ben's time that shares "now" with (t, x) on a map moving at u
print(f'   Lorentz check: just before the turn {now_on_earth(T, D, v):.2f}, just after {now_on_earth(T, D, -v):.2f}')
print(f'4. Telescope at the turn: {T-D:.2f}; on the way home {(2*T-(T-D))/h:.1f} years of Ben for each of hers')
print('5. Counter on the detour: 10 x root(1 - speed^2)')
for b, s in ((0, 10), (.6, 8), (.8, 6), (.98, 2)): print(f'   speed {b:.2f}: {10*sqrt(1-b*b):.2f}, shown {s} {ok(s, 10*sqrt(1-b*b))}')
print('6. Ages read off the screen')
ben_map = lambda a: r*a if a <= h else T+head+r*(a-h)
ben_seen = lambda a: a/3 if a <= h else (T-D)+3*(a-h)
for when, what, shown, calc in (
  ('4:25', "Ada when Ben's clock says 4.3", 2.6, 4.3*r), ('4:37', 'Ben sees Ada, his year 5', 1.7, 5/3),
  ('5:04', "Ada when Ben's clock says 9.8", 5.9, 9.8*r), ('5:04', 'Ben sees Ada, his year 9.8', 5.4, 3+3*(9.8-9)),
  ('9:25', 'map, just after the turn', 8.2, T+head), ('9:25', 'telescope, at the turn', 1, ben_seen(3)),
  ('9:33', 'map, Ada 4.6', 9.2, ben_map(4.6)), ('9:33', 'telescope, Ada 4.6', 5.8, ben_seen(4.6)),
  ('9:44', 'map, Ada 6', 10, ben_map(6)), ('9:44', 'telescope, Ada 6', 10, ben_seen(6))):
    print(f'   {when} {what:30s} shown {shown}, calculated {calc:.2f} {ok(shown, calc)}')
print(f'7. Muons: 64.4 / 2.197 = {64.4/2.197:.1f} times longer')
print('8. Scales. Recap 9:52: Ben 46 pixels a year, Ada 70, so her 6 years look as long as his 10: '
      f'{10*46} against {6*70} (+40 for the break)')
print('   Flash on Ben\'s map 7:08 to 7:14: 2 light-years in 6.2 s; on Ada\'s map 7:27 to 7:36: 6 light-years in 9.1 s, same scale. '
      f'Screen speeds {400/6.24:.0f} and {1200/9.08:.0f} pixels a second')
