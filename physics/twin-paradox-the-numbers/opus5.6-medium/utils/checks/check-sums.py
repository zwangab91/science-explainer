# Every sum that "The Twin Paradox: The Numbers" shows, recalculated, and the same results from the Lorentz transformation.
from fractions import Fraction as F
from math import isclose, sqrt
v, D = F(4, 5), F(4)                 # the two inputs: speed (light = 1) and distance in light-years
g = F(5, 3); assert g*g*(1-v*v) == 1 # gamma; 1/gamma is the clock rate
rate = 1/g
def boost(u, t, x): k = 1/sqrt(1-float(u)**2); return k*(t-float(u)*x), k*(x-float(u)*t)
def ok(name, got, want, tol=1e-9):
    assert isclose(float(got), float(want), abs_tol=tol), (name, float(got), want); print(f'{name:58s} {float(got):.4f}')
T = D/v;                         ok('1  Ben, one way: 4 / 0.8', T, 5)
h = sqrt(T**2-D**2);             ok('1  height of the clock: sqrt(25 - 16)', h, 3); ok('1  rate 3 / 5', h/T, .6); assert rate == F(3, 5)
ok('2  light gains on her, going out', 1-v, .2); ok('2  years of Ben per flash going out: 1 / 0.2', 1/(1-v), 5)
ok('2  Ada\'s birthdays on Ben\'s map: 1 / 0.6', 1/rate, 5/3); ok('2  each from farther away by 0.8 x 5/3', v/rate, 4/3); ok('2  years between her flashes for Ben', 1/rate+v/rate, 3)
ok('2  closing speed coming home', 1+v, 1.8); ok('2  flashes she meets coming home: 5 x 1.8', T*(1+v), 9); ok('2  per year of hers', T*(1+v)/3, 3); ok('2  news of the turn reaches Ben', T+D, 9)
# the count, flash by flash
ben = [n/(1-v) if n/(1-v) <= T else (n+2*D)/(1+v) for n in map(F, range(1, 11))]      # when Ben's n-th flash meets Ada (years of Ben)
ada = [t+(v*t if t <= T else 2*D-v*t) for t in (n/rate for n in range(1, 7))]         # when Ada's n-th flash reaches Ben
assert sum(t <= T for t in ben) == 1 and max(ben) == 10 and sum(t <= 9 for t in ada) == 3 and max(ada) == 10; print('2  counts: Ada sees 1 + 9 = 10, Ben sees 3 + 3 = 6')
L = D*rate;                      ok('3  distance on her map: 3 x 0.8 = 4 x 0.6', L, 2.4); assert 3*v == L
b = 3*rate;                      ok('3  Ben so far on her map: 3 x 0.6', b, 1.8); ok('3  out and home without the turn', 2*b, 3.6)
w = (v+v)/(1+v*v);               ok('4  (0.8 + 0.8) / (1 + 0.64)', w, .9756, 5e-5); ok('4  her rate at that speed', sqrt(1-w*w), .2195, 5e-5)
C = L/(w-v);                     ok('4  the chase: 2.4 / (0.9756 - 0.8)', C, 41/3); ok('4  Ben at the end: 1.8 + 13.67 x 0.6', b+C*rate, 10); ok('4  Ada at the end: 3 + 13.67 x 0.2195', 3+float(C)*sqrt(1-w*w), 6)
a = L/2;                         ok('5  each clock from the flash: 2.4 / 2', a, 1.2); s, q = a/(1+v), a/(1-v); ok('5  light to the star\'s clock: 1.2 / 1.8', s, 2/3); ok('5  light to Ben\'s clock: 1.2 / 0.2', q, 6)
ok('5  head start', q-s, 16/3); lag = (q-s)*rate; ok('5  5 1/3 x 0.6', lag, 3.2); assert lag == v*D
ok('5  star\'s clock when it reaches her', lag+3*rate, 5); ok('6  Ben just before the turn', 5-lag, 1.8); ok('6  Ben just after the turn', 5+lag, 8.2); ok('6  the jump', 2*lag, 6.4)
x, y = L/(1+v), L/(1-v);         ok('7  light on its way, map going out: 2.4 / 1.8', x, 4/3); ok('7  ... Ben since then', 1+x*rate, 1.8); ok('7  light on its way, map coming home: 2.4 / 0.2', y, 12); ok('7  ... Ben since then', 1+y*rate, 8.2)
ok('7  1.8 + 6.4 + 1.8', b+2*lag+b, 10)
# the same things from the Lorentz transformation, with no step of the film's reasoning
t, _ = boost(v, 5, 4); ok('   turn on the map going out', t, 3); ok('   Ben then', t*float(rate), 1.8)
t2, _ = boost(-v, 5, 4); r, _ = boost(-v, 10, 0); ok('   Ben at the turn, map coming home', 10-(r-t2)*float(rate), 8.2)
te, xe = boost(v, 1, 0); ta, xa = boost(v, 5, 4); ok('   light travel, map going out', ta-te, 4/3); te, _ = boost(-v, 1, 0); ok('   light travel, map coming home', t2-te, 12)
t, _ = boost(v, 10, 0); ok('   the reunion on the map that never turns', t-3, 41/3)
u, d = F(3, 5), F(3); ok('   "your turn": Ben', 2*d/u, 10); ok('   "your turn": Ada', 2*d/u*F(4, 5), 8); assert 1-u*u == F(4, 5)**2
print('all right')
