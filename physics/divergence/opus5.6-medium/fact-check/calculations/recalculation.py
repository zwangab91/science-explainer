"""The numbers and pictures of the film "Divergence", worked out again by other methods.
usage: python3 -I recalculation.py PATH     (PATH = the film's unpacked `src` folder; needs numpy)"""
import sys, json, importlib.util, numpy as np
P = sys.argv[1].rstrip('/')+'/'; R = np.random.default_rng(1)
s = importlib.util.spec_from_file_location('field', P+'field.py'); F = importlib.util.module_from_spec(s); s.loader.exec_module(F)   # the film's flow is the thing under test
X, W = np.polynomial.legendre.leggauss(120); X, W = (X+1)/2, W/2
def faces(lo, hi):   # points, outward normals and areas for a box, Gauss-Legendre (the film uses a midpoint grid)
    lo, hi = np.array(lo, float), np.array(hi, float)
    for a in range(3):
        u, v = [k for k in range(3) if k != a]
        for sg, x in ((-1, lo[a]), (1, hi[a])):
            A, B = np.meshgrid(lo[u]+X*(hi[u]-lo[u]), lo[v]+X*(hi[v]-lo[v]), indexing='ij'); Q = np.zeros(A.shape+(3,)); Q[..., a] = x; Q[..., u] = A; Q[..., v] = B; yield a, sg, Q, np.outer(W, W)*(hi[u]-lo[u])*(hi[v]-lo[v])
def flux(f, lo, hi):
    o = i = 0
    for a, sg, Q, dA in faces(lo, hi): n = sg*f(Q)[..., a]*dA; o += n[n > 0].sum(); i -= n[n < 0].sum()
    return o, i
print('1. Pond. Divergence of the water at 2,000 random spots (away from the drain), by central differences')
p = R.uniform([-10, -10, .4], [10, 10, 5.6], (2000, 3)); p = p[np.linalg.norm(p-F.D, axis=1) > .5]; h = 1e-4; I = np.eye(3)*h
print('   largest', f'{max(abs(sum((F.vel(p+I[k], 60.)-F.vel(p-I[k], 60.))[:, k]/2/h for k in range(3)))):.1e}', '| typical speed', round(float(np.linalg.norm(F.vel(p, 60.), axis=1).mean()), 2))
half = [((-4, -3, 0), (0, 3, 2.4)), ((0, -3, 0), (4, 3, 2.4)), ((0, -3, 0), (4, 0, 2.4)), ((0, -3, 0), (2, 0, 2.4)), ((0, -1.5, 0), (2, 0, 2.4)), ((0, -1.5, 0), (2, 0, 1.2)), ((1, -1.5, 0), (2, 0, 1.2)), ((1, -1.5, 0), (2, -.75, 1.2)), ((1, -1.5, 0), (2, -.75, .6)), ((1, -1.5, 0), (1.5, -.75, .6)), ((1.125, -1.125, 0), (1.5, -.75, .6))]
up = lambda lo: (lo[0], lo[1], 1e-6)
print('   liters a second missing in each box on screen:', [float(round((lambda f: f[1]-f[0])(flux(lambda q: F.vel(q, 60.), up(a), b))/F.Q*5, 1)+0.) for a, b in half])
C = json.load(open(P+'cues.json'))['cues']; q = {(c['id'], c['i']): (c['t0'], c['t1']) for c in C}
def expect(c, t0, t1, H=.8):   # specks expected through the walls: 3 specks in each cubic unit, times the flow
    o = i = 0; T = np.linspace(t0, t1, 25)
    for t in T: a, b = flux(lambda x: F.vel(x, t), np.array(c)-H+[0, 0, 1e-6], np.array(c)+H); o += a; i += b
    return round(3*i/25*(t1-t0)), round(3*o/25*(t1-t0))
print('   specks expected in, out: first box', expect((-3.4, .5, 1.6), q['b1', 0][0]+.2, q['b3', 1][1]+.3), '(film 48, 49); drain box', expect((1.37, -.83, .8), q['b4', 1][0]-.2, q['s1', 0][0]+.15), '(film 54, 16)')
print('2. Balloon. Share of air left when heated from 60 C at constant pressure:', {T: f'{100*333.15/(273.15+T):.1f}%' for T in (74, 88, 102, 110)})
print('3. Spring. Box between two spheres, radii 1 to 2: area ratio', (2.7/1.35)**2, 'speed ratio', (1.35/2.7)**2)
tw = np.tan(.36); om = 4*np.arcsin(tw**2/(1+tw**2)); r = lambda x: x/np.linalg.norm(x, axis=-1, keepdims=True)**3/(2*np.pi)
print('   share of the water passing the box', round(om/(2*np.pi), 4), '| divergence of the flow outside the spring, largest of 1,000 spots', f'{max(abs(sum((r(p[:1000]+I[k])-r(p[:1000]-I[k]))[:, k]/2/h for k in range(3)))):.1e}')
t0, t1 = q['x2', 2][1] if ('x2', 2) in q else 0, q['x5', 0][0]; print('   specks expected each way (72 a second)', round(72*om/(2*np.pi)*(q['x5', 0][0]-.5-q['x2', 2][0]-.9)), '(film 105, 105)')
print('4. Charges at (-2.1,0,0) and (2.1,0,0): flux out of the three boxes on screen, in units of 4 pi')
E = lambda x: (x-[-2.1, 0, 0])/np.linalg.norm(x-[-2.1, 0, 0], axis=-1, keepdims=True)**3-(x-[2.1, 0, 0])/np.linalg.norm(x-[2.1, 0, 0], axis=-1, keepdims=True)**3
for n, c in (('plus', -2.1), ('minus', 2.1), ('between', 0)): a, b = flux(E, np.array([c, 0, 0])-.62, np.array([c, 0, 0])+.62); print('  ', n, round((a-b)/4/np.pi, 4))
print('5. Magnet as two charged end discs plus its own magnetisation (the film uses current loops)')
rr = (np.arange(24)+.5)/24*.42; aa = np.arange(48)*2*np.pi/48; RR, AA = np.meshgrid(rr, aa); disc = np.c_[(RR*np.cos(AA)).ravel(), (RR*np.sin(AA)).ravel()]; dq = (RR*.42/24*2*np.pi/48).ravel()/(4*np.pi)
def Bm(x):
    x = np.asarray(x, float); o = np.zeros_like(x)
    for sg, x0 in ((1, 1.2), (-1, -1.2)): d = x[..., None, :]-np.c_[np.full(len(disc), x0), disc]; o += sg*(d*dq[:, None]/(np.linalg.norm(d, axis=-1, keepdims=True)**3+1e-12)).sum(-2)
    o[..., 0] += (abs(x[..., 0]) < 1.2)&(np.hypot(x[..., 1], x[..., 2]) < .42); return o
Z = np.load(P+'a/mag.npz'); L = [np.c_[Z[k][:, 1], Z[k][:, 0]*np.cos(a), Z[k][:, 0]*np.sin(a)] for a in np.arange(6)*np.pi/3+.26 for k in Z.files]
dev = [];
for l in L[:6]:
    m = l[5:-5:40]; t = l[6:-4:40]-l[4:-6:40]; b = Bm(m); w = np.minimum(abs(abs(m[:, 0])-1.2), 9) > .15; dev += list(np.degrees(np.arccos(np.clip((t*b).sum(1)/np.linalg.norm(t, axis=1)/np.linalg.norm(b, axis=1), -1, 1)))[w])
print('   film lines against my field: angle off, middle', round(float(np.median(dev)), 2), 'largest', round(max(dev), 1), 'degrees | lines', len(L), '| gap between start and end of a line', round(max(np.linalg.norm(l[0]-l[-1]) for l in L), 4))
for n, c in (('at the north end', (1.25, 0, 0)), ('at the south end', (-1.25, 0, 0)), ('above', (.3, 0, 1.3)), ('to the right', (2.9, -.3, .6))):
    c = np.array(c); a = b = 0
    for l in L: k = (abs(l-c) < .8).all(1); k = np.r_[k, k[0]].astype(int); g = np.diff(k); b += (g > 0).sum(); a += (g < 0).sum()
    # net flux: the box faces, with the sharp edge of the magnet body handled by a fine grid
    G = (np.arange(200)+.5)/200*1.6-.8; U, V = np.meshgrid(G, G); f = []
    for ax in range(3):
        for sg in (-1, 1): Q = np.zeros(U.shape+(3,)); u, v = [k for k in range(3) if k != ax]; Q[..., ax] = sg*.8; Q[..., u] = U; Q[..., v] = V; f.append(sum(sg*Bm(z+c)[..., ax].sum() for z in np.array_split(Q, 20))*.008**2)
    f = np.array(f); print(f'   box {n}: lines out {a}, in {b} | my flux out {f[f > 0].sum():.4f}, in {-f[f < 0].sum():.4f}')
print('6. Two maps. Flow rebuilt at 200 random spots by adding up the maps square by square, against the original')
Hz = np.load(P+'a/helm.npz'); N = 512; hh = 9/N; x = (np.arange(N)+.5)*hh-4.5; GX, GY = np.meshgrid(x, x); D, K = Hz['div'].astype(float), Hz['cur'].astype(float)
S = [(-1.9, 1.2, 5., .36), (1.7, -1.5, 4., .36), (1.5, 1.7, -5., .36), (-1.5, -1.7, -4., .36)]; O = [(-.1, .1, 6., .5), (2.7, .2, -4.5, .42), (-3., -.3, -4., .42), (.3, -2.7, 3.5, .42), (0., 2.8, -3., .42)]
def true(a, b):
    o = np.zeros(2)
    for m, L_ in ((0, S), (1, O)):
        for px, py, g, s_ in L_: d = np.array([a-px, b-py]); r2 = d@d; k = g/2/np.pi*(1-np.exp(-r2/2/s_**2))/r2; o += k*(d if m == 0 else np.array([-d[1], d[0]]))
    return o
def back(a, b): dx, dy = a-GX, b-GY; r2 = dx*dx+dy*dy+1e-9; return np.array([(D*dx-K*dy)/r2, (D*dy+K*dx)/r2]).sum((1, 2))*hh*hh/2/np.pi
pts = np.round(R.uniform(-3.6, 3.6, (200, 2))/hh)*hh   # corners between map squares, so that the nearest squares pull evenly
T, B_ = np.array([true(*z) for z in pts]), np.array([back(*z) for z in pts]); print('   largest difference', f'{100*np.linalg.norm(T-B_, axis=1).max()/np.linalg.norm(T, axis=1).max():.2f}% of the top speed')
print('   springs and drains add up to', sum(s_[2] for s_ in S), '| at the four spots the map reads', [round(float(D[int((y+4.5)/hh), int((x_+4.5)/hh)]), 1) for x_, y, _, _ in S], '| whirl map', [round(float(K[int((y+4.5)/hh), int((x_+4.5)/hh)]), 1) for x_, y, _, _ in O])
hl = Hz['hill'].astype(float); print('   hill height at the springs and drains', [round(float(hl[int((y+4.5)/hh), int((x_+4.5)/hh)]), 2) for x_, y, _, _ in S], '(springs are hills, drains are pits)')
