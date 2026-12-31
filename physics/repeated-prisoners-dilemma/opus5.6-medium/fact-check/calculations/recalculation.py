"""The rest of the film's numbers, worked out again without the film's code.
usage: python3 -I recalculation.py DATA.json     (DATA.json = the film's data/data.json; needs numpy)"""
import sys, json, numpy as np
D = json.load(open(sys.argv[1])); N = D['N']; pay = {('c', 'c'): 3, ('c', 'd'): 0, ('d', 'c'): 5, ('d', 'd'): 1}
print('1. Seven days: cheat on day one', 5+6*1, '| both cooperate', 7*3)
def pair(n):   # points of Tit for Tat (0) and always cheat (1) against each other over n meetings, played out move by move
    P = np.zeros((2, 2), int)
    for a in (0, 1):
        for b in (0, 1):
            la = lb = 'c'
            for _ in range(n): x, y = ('d' if a else lb), ('d' if b else la); P[a, b] += pay[x, y]; la, lb = x, y
    return P
def step(g, P):   # each player meets its 8 neighbours, then takes the rule of the best scorer among itself and them (edges wrap)
    n = len(g); near = [(i, j) for i in (-1, 0, 1) for j in (-1, 0, 1)]; s = np.zeros((n, n), int)
    for i, j in near:
        if i or j: s += P[g, np.roll(g, (i, j), (0, 1))]
    A = np.stack([np.roll(s, d, (0, 1)) for d in near]); B = np.stack([np.roll(g, d, (0, 1)) for d in near]); top = A.max(0)
    gold, blue = np.where(B == 0, A, -1).max(0), np.where(B == 1, A, -1).max(0); return np.where(gold > blue, 0, np.where(blue > gold, 1, g))   # a tie: keep your own rule
G = [np.array([[int(c) for c in g[i*N:(i+1)*N]] for i in range(N)]) for g in D['grid']]
print('2. Field: start', int((G[0] == 0).sum()), 'gold of', N*N, '| film steps', len(G)-1)
for n in (1, 10):
    g = G[0]; c = [int((g == 0).sum())]; same = True; P = pair(n)
    for k in range(40):
        g = step(g, P); c.append(int((g == 0).sum())); same &= n == 1 or k+1 >= len(G) or (g == G[k+1]).all()
        if c[-1] in (0, N*N): break
    print(f'   meet {n}: gold after each step {c}', '| same as the film, light for light: '+str(same) if n == 10 else '')
P = pair(10); print('   ten meetings: lone gold', 8*P[0, 1], 'against its blue neighbour', P[1, 0]+7*P[1, 1], '| gold in a pair', P[0, 0]+7*P[0, 1], 'against a blue beside both', 2*P[1, 0]+6*P[1, 1])
PP = {m: pair(m) for m in (1, 2, 3, 10)}; R = np.random.default_rng(5); print('   other random starts, 100 each: share of gold at the start, meetings, how many end with no gold / all gold')
for f in (.03, .1, .3, .5):
    for n in (1, 2, 3, 10):
        e = [0, 0]
        for _ in range(100):
            g = (R.random((N, N)) > f).astype(int)
            for _ in range(60):
                h = step(g, PP[n])
                if (h == g).all(): break
                g = h
            e[0] += (g == 1).all(); e[1] += (g == 0).all()
        print(f'     {f:4.0%} {n:3d}  {e[0]:3d} / {e[1]:3d}')
print('3. Mistakes: exact long-run points a round for two equal players who copy, forgive a cheat with chance q, and slip with chance e')
def noisy(q, e):
    S = [(a, b) for a in 'cd' for b in 'cd']; M = np.zeros((4, 4))
    for i, (a, b) in enumerate(S):
        pa = 1. if b == 'c' else q; pb = 1. if a == 'c' else q; pa = pa*(1-e)+(1-pa)*e; pb = pb*(1-e)+(1-pb)*e
        for j, (x, y) in enumerate(S): M[i, j] = (pa if x == 'c' else 1-pa)*(pb if y == 'c' else 1-pb)
    v = np.linalg.matrix_power(M, 200000)[0]; return sum(v[i]*pay[s] for i, s in enumerate(S))
for q in (0, .1, 1/3, .5): print(f'   forgive {q:.2f}, slip 1%: {noisy(q, .01):.3f}')
print('   most generous rate that cheats cannot exploit (Nowak and Sigmund): min(1-(5-3)/(3-0), (3-1)/(5-1)) =', round(min(1-2/3, 2/4), 3))
q = 1/3; print('   moves until a feud ends when each due punishment is dropped with chance 1/3: average', round(1/q, 1), '| over within 5 moves', round(1-(1-q)**5, 2), ', within 10', round(1-(1-q)**10, 3))
M = np.array(D['M']); o = D['o']; i = o.index(40); W = (M > M.T+1e-9).sum(1)
print('4. Contest data in the film: Tit for Tat average', round(M[61].mean(), 3), 'beats', W[61], '| k71: average', round(M[40].mean(), 3), 'place', i+1, 'beats', W[40], '| next most', sorted(W)[-2])
