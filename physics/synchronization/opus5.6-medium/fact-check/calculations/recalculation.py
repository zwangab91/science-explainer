"""Pendulum timing, Huygens' plates, and whether the firefly rule alone makes a crowd fall into step. Written for this check.
usage: python3 -I recalculation.py"""
import numpy as np
def K(k):  # complete elliptic integral by the arithmetic-geometric mean
    a, b = 1., np.sqrt(1-k*k)
    while abs(a-b) > 1e-14: a, b = (a+b)/2, np.sqrt(a*b)
    return np.pi/2/a
T = lambda deg: K(np.sin(np.radians(deg)/2))/(np.pi/2)
print('time of one swing against a tiny swing: 20 deg %.4f, 50 deg %.4f, ratio %.4f' % (T(20), T(50), T(50)/T(20)))
print('metronome swings: 49 against 40 deg: %.2f%% longer; 45 against 50: %.2f%%, over 60 ticks at 200 a minute %.0f ms' % (100*(T(49)/T(40)-1), 100*(T(50)/T(45)-1), 60*.3*(T(50)/T(45)-1)*1e3))
# pendulum between cycloid plates: bob runs on a cycloid, height = s^2/(2L) along the arc, so the time is the same for every swing
def cyc(deg):
    L, g = 1., 9.81; s = L*np.sin(np.radians(deg)); v = 0.; t = 0.; h = 1e-5
    while s > 0: v -= h*g*s/L; s += h*v; t += h
    return 4*t/(2*np.pi*np.sqrt(L/g))
print('with Huygens\' plates: 20 deg %.4f, 50 deg %.4f' % (cyc(20), cyc(50)))
def swarm(shape, eps, n=1000, k=7, T=.75, spread=.03, seed=1, sec=40, p=1., flat=True, cap=3):
    """each firefly reacts to 7 of its 18 nearest; returns agreement of the whole crowd and agreement with its own neighbours, each 10 s"""
    r = np.random.default_rng(seed)
    if flat: P = np.c_[r.uniform(-20, 20, n), r.uniform(0, 40, n), r.uniform(0, 3, n)]
    else: z = 5+r.random(n)**.8*30; P = np.c_[(r.random(n)-.5)*(8+z*1.25), z, .25+2.6*r.random(n)**1.6]    # the film's own layout
    D = ((P[:, None]-P[None])**2).sum(2); near = np.argsort(D, 1)[:, 1:19]; A = np.zeros((n, n), bool)
    for i in range(n): A[i, r.choice(near[i], k, replace=False)] = True
    w = 1/(T*(1+spread*r.standard_normal(n))); q = r.random(n); dt = 1/240; out = []
    for s in range(int(sec/dt)):
        q += w*dt; f = q >= 1; q[f] -= 1
        if f.any():
            m = np.minimum((A[:, f] & (r.random((n, int(f.sum()))) < p)).sum(1), cap); d = (q+.5) % 1-.5; j = eps*m*shape(d); j[f] = 0; q = q+j
        if s % 2400 == 2399: z = np.exp(2j*np.pi*q); out.append((round(float(abs(z.mean())), 2), round(float(abs(z[near].mean(1)).mean()), 2)))
    return out
sine = lambda d: -np.sin(2*np.pi*d)            # the film's shape: strongest a quarter of the way through the cycle, nothing right beside the own flash
step = lambda d: -np.tanh(10*d)                # the preprint's fitted shape (its eta = 10): already strong a little before or after the own flash
abrupt = lambda d: -np.sign(d)*np.exp(-np.abs(d)/.15)   # my own extreme case: full strength the instant before or after the own flash
if __name__ == '__main__':
    print('1,000 fireflies; (whole crowd, own neighbours) every 10 s, 1 = perfect:')
    for lab, f in (('film shape', sine), ('preprint shape', step), ('abrupt shape', abrupt)):
        for e in (.01, .02, .055): print(f'  {lab}, nudge {e}:', *[swarm(f, e, seed=s, flat=False)[-1] for s in (1, 2, 3)], '| course:', swarm(f, e, seed=1, flat=False))
    print('  preprint shape, every second flash ignored:', swarm(step, .055, p=.5, flat=False)); print('  no nudge:', swarm(sine, 0., flat=False))
    print('  preprint shape, each sees 7 of the whole crowd:', end=' ')
    _s = np.argsort
    r = np.random.default_rng(3); n = 1000; A = np.zeros((n, n), bool)
    for i in range(n): A[i, r.choice(n, 7, replace=False)] = True
    w = 1/(.75*(1+.03*r.standard_normal(n))); q = r.random(n)
    for s in range(9600):
        q += w/240; f = q >= 1; q[f] -= 1
        if f.any(): m = np.minimum(A[:, f].sum(1), 3); d = (q+.5) % 1-.5; j = .02*m*step(d); j[f] = 0; q = q+j
        if s % 2400 == 2399: print(round(float(abs(np.exp(2j*np.pi*q).mean())), 2), end=' ')
    print()
