# Numbers behind the fact-check of "Random Walks and the Bell Curve". Exact counts, no random draws.
# Usage: python3 check_random_walks.py [morley.csv]   (R's public "morley" data set, columns Expt, Run, Speed)
import csv, sys
from math import comb, sqrt, erfc, lgamma, log, exp, pi
import numpy as np

def ways(faces, n):                       # number of ways to reach each total, exact integers
    c = {0: 1}
    for _ in range(n):
        d = {}
        for t, w in c.items():
            for f in faces: d[t + f] = d.get(t + f, 0) + w
        c = d
    return c
def between(n, a, b):                     # chance of a to b heads in n fair tosses
    k = np.arange(a, b + 1)
    return sum(exp(lgamma(n + 1) - lgamma(i + 1) - lgamma(n - i + 1) - n * log(2)) for i in map(int, k))

print('ten rows: middle', comb(10, 5), ' edge', comb(10, 10), ' all', 2**10, ' middle three', comb(10, 4) + comb(10, 5) + comb(10, 6))
two, ten = ways(range(1, 7), 2), ways(range(1, 7), 10)
print('two dice: 7 in', two[7], 'ways, 12 in', two[12], '| ten dice: 60 in', ten[60], 'way, 35 in', format(ten[35], ','))
c3 = ways((1, 1, 1, 2, 6, 6), 3); print('crooked die, three rolls, ways out of 216:', dict(sorted(c3.items())))
print('100 tosses, 40 to 60 heads: %.1f%%' % (100 * between(100, 40, 60)))
print('a million tosses, 49.9 to 50.1%%: %.1f%%' % (100 * between(10**6, 499000, 501000)))
n = 10**6; p = 20 / 38; edge = 2 * p - 1; sd = sqrt(1 - edge**2)
print('casino, a million $1 bets on red: $%.0f, one spread $%.0f' % (n * edge, sd * sqrt(n)))
q = 1 - (31 / 32)**12; print('one of 12 players doubles five times running: %.0f%%' % (100 * q))

print('\nwealth: one centimetre = $215,900 (US median family, 2025 survey)')
for name, w in (('Forbes copy, 30 Dec 2026', 945.4e9), ('Bloomberg, 31 Dec 2026', 943.2e9), ('lowest list seen', 905e9)):
    print('  %-26s %.1f km' % (name, w / 215900 / 100 / 1000))
print('  "over forty kilometres" holds above $%.0f billion' % (40 * 1000 * 100 * 215900 / 1e9))

mean, lo, hi = 175.3, 162.8, 187.4        # US men 20+, CDC Series 3 No. 46, Table 11: mean, 5th and 95th percentile (cm)
s = (hi - lo) / (2 * 1.6448536); z = (272 - mean) / s
print('\ntallest person: 2.72 m / 1.753 m = %.2f times average' % (272 / mean))
print('  spread of US men %.2f cm, so 2.72 m is %.1f spreads above average; bell-curve chance about 1 in 10^%.0f' % (s, z, -log(.5 * erfc(z / sqrt(2)), 10)))
a, b = 0., 10.                            # height that one man in four billion would exceed
for _ in range(80):
    m = (a + b) / 2
    if .5 * erfc(m / sqrt(2)) > 1 / 4e9: a = m
    else: b = m
print('  tallest of four billion men on that bell curve: %.1f spreads, about %.2f m' % (a, (mean + a * s) / 100))

if len(sys.argv) > 1:
    v = np.array([float(r['Speed']) for r in csv.DictReader(open(sys.argv[1]))]) + 299000
    air = 299792.458 - 80 - 12 + 34       # vacuum value moved back onto the scale of the raw table with Michelson's own corrections
    print('\nMichelson: %d values, mean %.1f, spread %.1f km/s; true value on that scale %.1f; too high by %.0f' % (len(v), v.mean(), v.std(ddof=1), air, v.mean() - air))
