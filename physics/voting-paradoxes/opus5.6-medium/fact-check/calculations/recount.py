"""Recounts every vote in the film from the ballots, with code that shares nothing with the film's.
Usage: python3 recount.py PATH_TO_THIS_FOLDER"""
import sys
from itertools import product, permutations, combinations
from fractions import Fraction
D = sys.argv[1].rstrip("/") + "/"

def load(name):
    out = []
    for line in open(D + name):
        if line.startswith("#"): continue
        for item in line.strip().split(";"):
            if item: n, r = item.split(); out.append((int(n), r))
    return out
def prefers(r, x, y):            # ranked beats unranked; two unranked names count for neither
    return x in r and (y not in r or r.index(x) < r.index(y))
def duel(B, x, y): return sum(n for n, r in B if prefers(r, x, y)), sum(n for n, r in B if prefers(r, y, x))
def firsts(B, alive):
    t = {c: 0 for c in alive}; none = 0
    for n, r in B:
        top = next((c for c in r if c in alive), None)
        if top: t[top] += n
        else: none += n
    return t, none
def knockout(B, names, show=True):
    alive = list(names)
    while True:
        t, none = firsts(B, alive)
        if show: print("    ", {c: t[c] for c in alive}, "no ranked name left:", none)
        if len(alive) == 1 or (len(alive) == 2): return max(t, key=t.get)
        low = min(t.values()); gone = [c for c in alive if t[c] == low]; assert len(gone) == 1, "tie for last"
        alive.remove(gone[0])
def unbeaten(B, names): return [x for x in names if all(duel(B, x, y)[0] > duel(B, x, y)[1] for y in names if y != x)]

print("1. Three friends. P pizza, S sushi, T tacos")
F = [(1, "PST"), (1, "STP"), (1, "TPS")]
for x, y in ("PS", "ST", "TP"): print("  ", x, "over", y, duel(F, x, y), "by", [n for n, (k, r) in zip(("Ana", "Ben", "Cleo"), F) if prefers(r, x, y)])
def win(x, y): a, b = duel(F, x, y); return x if a > b else y
for a, b in ("PS", "ST", "TP"):
    c = ({"P", "S", "T"} - {a, b}).pop(); print("   first vote", a, "v", b, "->", win(a, b), "| it meets", c, "-> dinner is", win(win(a, b), c), "| the dish that waited:", c)
loops = sum(1 for p in product(permutations("PST"), repeat=3) if not unbeaten([(1, "".join(r)) for r in p], "PST"))
print("   three random voters:", loops, "of 216 combinations loop =", Fraction(loops, 216))

print("2. The 55 ballots. P pizza, B burger, S sushi, T tacos, N noodles")
V = [(18, "PTNSB"), (12, "BNTSP"), (10, "SBNTP"), (9, "TSNBP"), (4, "NBTSP"), (2, "NSTBP")]; names = "PBSTN"
print("   ballots:", sum(n for n, r in V))
t, _ = firsts(V, names); print("   rule 1, first choices:", t, "->", max(t, key=t.get))
two = sorted(t, key=t.get)[-2:]; u, _ = firsts(V, two); print("   rule 2, top two", two, u, "->", max(u, key=u.get))
print("   rule 3, knock out last place:"); print("     ->", knockout(V, names))
pts = {c: sum(n * (5 - r.index(c)) for n, r in V) for c in names}; print("   rule 4, points:", pts, "->", max(pts, key=pts.get), "| sum", sum(pts.values()), "= 55 x 15 =", 55 * 15)
print("   rule 5, one on one:", {c: duel(V, "N", c) for c in "PBST"}, "->", unbeaten(V, names))

print("3. Minneapolis Ward 2, 2021 (original tabulation)")
M = load("minneapolis-ward2-2021.txt"); print("   ballots:", sum(n for n, r in M))
t, _ = firsts(M, "YWGTKU"); print("   first choices:", t)
for x, y in ("YG", "GW", "WY"): a, b = duel(M, x, y); print("  ", x, "over", y, a, "to", b, "| margin", a - b)
print("   beats everyone:", unbeaten(M, "YWGTKU") or "nobody"); t, none = firsts(M, "YWG"); print("   favorites among the top three:", t, "ranked none of them:", none)
print("   the city's rule:"); print("     ->", knockout(M, "YWGTKU"))
print("   after the official recount of this one pair: W 4055, Y 4042, margin", 4055 - 4042)
print("   the other two margins are", duel(M, "Y", "G")[0] - duel(M, "Y", "G")[1], "and", duel(M, "G", "W")[0] - duel(M, "G", "W")[1], "; the recount moved no total in its pair by more than", max(abs(4055 - 4056), abs(4042 - 4037)))

print("4. Oakland School Director, District 4, 2022")
O = load("oakland-district4-2022.txt"); print("   ballots:", sum(n for n, r in O))
for x, y in ("HR", "RM", "MH"): a, b = duel(O, x, y); print("  ", x, "over", y, a, "to", b, "| margin", a - b)
print("   beats everyone:", unbeaten(O, "HMR") or "nobody"); print("   knock-out:"); print("     ->", knockout(O, "HMR"))
