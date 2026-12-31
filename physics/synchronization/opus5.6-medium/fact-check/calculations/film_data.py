"""Reads the film's saved motion and measures what the voice and labels claim.
usage: python3 -I film_data.py PATH   (PATH = the film's src folder, which holds web/sim)"""
import sys, json, numpy as np
P = sys.argv[1]+'/web/sim/'; TAU = 2*np.pi
def load(k, n): a = np.fromfile(P+k+'.bin', 'f4').reshape(-1, 1+3*n); return a[:, 0], a[:, 1:1+n], a[:, 1+n:1+2*n], a[:, 1+2*n:]
x, th, am, ph = load('a', 24); R = abs(np.exp(1j*ph).mean(1)); ticks = [np.array(t) for t in json.load(open(P+'a.json'))]
def spread(t):  # how far apart the ticks of one common beat are: circular spread of tick times over one tick interval
    iv = .5/1.73*1.04; z = [];
    for k in ticks: q = k[(k > t-.6) & (k < t+.6)]; z += list(np.exp(1j*TAU*(q % iv)/iv))
    r = abs(np.mean(z)); return iv/TAU*np.sqrt(-2*np.log(r))*1e3
def travel(t): i = int(t*240); return np.ptp(x[max(0, i-144):i+1])
print('24 metronomes on the rolling board. time since start | film time | agreement R | swing degrees | board travel mm | tick spread, thousandths of a second')
for t in (0.1, 4, 6, 8, 10, 12, 14.7, 16, 18, 20, 24, 28, 30, 35, 60): print(f'{t:5.1f} | {t-4:5.1f} | {R[int(t*240)]:.3f} | {np.degrees(am[int(t*240)].min()):.0f} to {np.degrees(am[int(t*240)].max()):.0f} | {travel(t):.1f} | {spread(max(t,.7)):.0f}')
for k in ('f', 'f10'): _, _, _, p = load(k, 24); r = abs(np.exp(1j*p).mean(1)); print('board held still', k, 'R from', r.min().round(3), 'to', r.max().round(3))
o = [np.array(t) for t in json.load(open(P+'o.json'))]; n = [len(t) for t in o]; print('one set 25% faster: ticks in 30 s', n[11], 'others', sorted(set(n[:11]+n[12:])))
_, _, oa, op = load('o', 24); d = np.unwrap(op[:, 11]); print('  extra swings of the fast one against the crowd in 30 s:', round(float((d[-1]-d[0]-(np.unwrap(op[:, 0])[-1]-np.unwrap(op[:, 0])[0]))/TAU), 2))
x2, t2, a2, p2 = load('p', 2); g = np.degrees(np.angle(np.exp(1j*(p2[:, 0]-p2[:, 1]))))
print('two metronomes: time | leader minus follower, degrees | swing leader, follower'); 
for t in (0, 1, 2, 3, 4, 5, 6, 7, 8, 10, 12, 16, 24, 30): i = int(t*240); print(f'{t:4} | {g[i]:6.1f} | {np.degrees(a2[i,0]):.0f}, {np.degrees(a2[i,1]):.0f}')
xs, ts, as_, ps = load('s', 1); i = slice(8*240, 9*240+1); print('one metronome: board travel %.1f mm; weight against board, correlation of positions %.3f (below zero = opposite ways)' % (np.ptp(xs[i]), np.corrcoef(np.sin(ts[i, 0]), xs[i])[0, 1]))
F = json.load(open(P+'fly.json'))['F']; print('fireflies: number', len(F), 'mean gap between flashes %.3f s' % np.mean([np.mean(np.diff(f)) for f in F]))
for t in (1, 3, 5, 6.5, 8, 10, 12, 14, 16, 20, 25):
    q = np.concatenate([[u for u in f if t-.375 <= u < t+.375][:1] for f in F]); print(f'  t {t}: agreement {abs(np.exp(1j*TAU*q/.75).mean()):.2f}', end='')
C = np.fromfile(P+'cells.bin', 'f4').reshape(-1, 2200); print('\nheart cells agreement each second:', abs(np.exp(1j*TAU*C[::30]).mean(1)).round(2))
H = np.fromfile(P+'huy.bin', 'f4').reshape(-1, 3); n = len(H)//2; print('clocks: correlation of the two pendulums at the start %.2f, after 30 minutes %.2f; frame travel at the start %.4f mm, after 30 min %.5f mm' % (np.corrcoef(H[:n, 0], H[:n, 1])[0, 1], np.corrcoef(H[n:, 0], H[n:, 1])[0, 1], np.ptp(H[:n, 2]), np.ptp(H[n:, 2])))
