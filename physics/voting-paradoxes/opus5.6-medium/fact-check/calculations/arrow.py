"""Tests Arrow's theorem as the film states it. Needs: pip install python-sat
Voters hand in strict lists. The group may rank two options level. Usage: python3 arrow.py"""
from itertools import permutations, product, combinations
from pysat.solvers import Cadical153

def signs(r, pairs): return tuple(r.index(x) < r.index(y) for x, y in pairs)
WEAK = {(a, b, c) for a, b, c in product((1, 0, -1), repeat=3)      # a: A v B, b: B v C, c: A v C
        if any((lambda s: ((s[0] > s[1]) - (s[0] < s[1]), (s[1] > s[2]) - (s[1] < s[2]), (s[0] > s[2]) - (s[0] < s[2])) == (a, b, c))(h) for h in product(range(3), repeat=3))}
assert len(WEAK) == 13

print("A. Every rule for 2 voters and 3 options that looks only at the two dishes in question")
P3 = ((0, 1), (1, 2), (0, 2)); L = list(permutations(range(3)))
prof = [tuple(2 * signs(r, P3)[k] + signs(s, P3)[k] for k in range(3)) for r, s in product(L, L)]; prof = sorted(set(prof))
fun = list(product((1, 0, -1), repeat=4)); kept = []                 # index = who prefers the first dish: 0 none, 1 second voter, 2 first voter, 3 both
for f in fun:
    for g in fun:
        ok = {}
        for a, b, c in prof:
            ok.setdefault(c, []).append((f[a], g[b]))
        # choices for the third pair that keep every outcome a proper ranking
        opts = [[z for z in (1, 0, -1) if all((x, y, z) in WEAK for x, y in ok[c])] for c in range(4)]
        for h in product(*opts): kept.append((f, g, h))
print("   rules that never loop:", len(kept), "of", len(fun) ** 3)
unan = [k for k in kept if all(f[3] == 1 and f[0] == -1 for f in k)]
print("   of these, rules that also follow a unanimous group:", len(unan))
for k in unan: print("     ", "first voter decides" if all(f == (-1, -1, 1, 1) for f in k) else "second voter decides" if all(f == (-1, 1, -1, 1) for f in k) else k)

print("B. The same question for more voters and options, handed to a logic solver")
def solve(n, m, drop=None):
    pairs = list(combinations(range(m), 2)); ids = {}
    def v(x, y, S):        # True when the group puts x strictly above y, if exactly the voters in S prefer x
        return ids.setdefault((x, y, S), len(ids) + 1)
    full = (1 << n) - 1; s = Cadical153(); lists = list(permutations(range(m)))
    for x, y in pairs:
        for S in range(full + 1): s.add_clause([-v(x, y, S), -v(y, x, full ^ S)])
        if drop != "agree": s.add_clause([v(x, y, full)]); s.add_clause([v(y, x, full)])
    if drop != "dictator":
        for i in range(n):   # somebody's wish is overruled somewhere
            s.add_clause([-v(x, y, S) for x in range(m) for y in range(m) if x != y for S in range(full + 1) if S >> i & 1])
    if drop != "loops":
        done = set()
        for p in product(lists, repeat=n):
            for x, y, z in permutations(range(m), 3):
                a = sum((p[i].index(x) < p[i].index(y)) << i for i in range(n)); b = sum((p[i].index(y) < p[i].index(z)) << i for i in range(n)); c = sum((p[i].index(x) < p[i].index(z)) << i for i in range(n))
                if (x, y, z, a, b) in done and (x, y, z, a, b, c) in done: continue
                done.add((x, y, z, a, b)); done.add((x, y, z, a, b, c))
                s.add_clause([-v(x, y, a), -v(y, z, b), v(x, z, c)])                          # x over y over z gives x over z
                s.add_clause([v(y, x, full ^ a), v(z, y, full ^ b), -v(z, x, full ^ c)])      # the same for "at least level with"
    r = s.solve(); s.delete(); return r
for n, m in ((2, 3), (3, 3), (4, 3), (5, 3), (2, 4), (3, 4)):
    print(f"   {n} voters, {m} options: all four demands", "possible" if solve(n, m) else "impossible", "| dropping one:", {d: "possible" if solve(n, m, d) else "impossible" for d in ("loops", "agree", "dictator")})
print("   2 options:", {n: "possible" if solve(n, 2) else "impossible" for n in (2, 3, 4)})

print("C. The film's four rules, 3 voters and 3 options, all 216 sets of lists")
def majority(p): return tuple((lambda k: (k > 1.5) - (k < 1.5))(sum(r.index(x) < r.index(y) for r in p)) for x, y in P3)
def points(p): t = [sum(3 - r.index(c) for r in p) for c in range(3)]; return tuple((t[x] > t[y]) - (t[x] < t[y]) for x, y in P3)
def one(p): return tuple(1 if p[0].index(x) < p[0].index(y) else -1 for x, y in P3)
def fixed(p): return (1, 1, 1)
ALL = list(product(L, repeat=3))
for name, f in (("head-to-head majority", majority), ("points", points), ("one person's list", one), ("the same fixed answer", fixed)):
    R = {p: f(p) for p in ALL}; loop = sum(r not in WEAK for r in R.values())
    agree = all(R[p][k] == w for p in ALL for k, (x, y) in enumerate(P3) for w in (1, -1) if all((1 if r.index(x) < r.index(y) else -1) == w for r in p))
    seen = {}; flip = None
    for p in ALL:
        for k, pr in enumerate(P3):
            key = (k, tuple(signs(r, P3)[k] for r in p))
            if key in seen and seen[key][0] != R[p][k] and not flip: flip = (pr, seen[key], (R[p][k], p))
            seen.setdefault(key, (R[p][k], p))
    dic = [i for i in range(3) if all(R[p][k] == (1 if p[i].index(x) < p[i].index(y) else -1) for p in ALL for k, (x, y) in enumerate(P3))]
    print(f"   {name}: no loops {loop == 0} ({loop} of 216 loop) | if all agree {agree} | only those two count {flip is None} | no dictator {not dic}")
    if flip: print("      the same votes on dishes", flip[0], "give", flip[1][0], "with lists", flip[1][1], "and", flip[2][0], "with lists", flip[2][1])
