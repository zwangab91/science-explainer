"""Twin Paradox: The Numbers (15:12). Every sum in the film, in its own order.

Input: 4 light-years and 80% of light speed, nothing else. Each step is done the
film's way, then checked a second way with the Lorentz transformation or by
following single flashes of light. Times are the film's timestamps.
Run: python3 the_numbers.py   (no extra packages)
"""
from math import sqrt, isclose

D, V = 4.0, 0.8
bad = 0

def show(when, what, value, film, tol=0.005):
    global bad
    ok = isclose(value, film, abs_tol=tol)
    bad += not ok
    print(f"{when:>6}  {what:<62}{value:8.3f}  film {film:<7g} {'ok' if ok else 'DIFFERENT'}")

print("1. Where 5 and 3 come from")
T = D / V
H = sqrt(T**2 - D**2)
k = H / T
show("1:40", "Ben's years, one way: 4 / 0.8", T, 5)
show("2:35", "height of the clock = Ada's years: root(5^2 - 4^2)", H, 3)
show("3:02", "her clock's rate: 3 / 5", k, 0.6)
show("", "   check: root(1 - v^2)", sqrt(1 - V**2), 0.6)
show("3:25", "Ben, both ways", 2 * T, 10)
show("3:27", "Ada, both ways", 2 * H, 6)

print("\n2. Counting flashes, followed one by one on Ben's map")
def ada_x(t): return V * t if t <= T else 2 * D - V * t
def meet(s):                      # Ben's flash sent in year s: when is it at Ada?
    t = s / (1 - V)               # catches her on the way out
    return t if t <= T + 1e-9 else (2 * D + s) / (1 + V)
at_ada = [meet(s) for s in range(1, 11)]
sent = [a / k for a in range(1, 7)]         # Ben's year of each of Ada's birthdays
at_ben = [t + ada_x(t) for t in sent]
show("4:18", "years between Ben's flashes on the way out: 1 / 0.2", 1 / (1 - V), 5)
show("4:19", "his first birthday flash reaches her in Ben's year", at_ada[0], 5)
show("", "   how long that flash was on its way", at_ada[0] - 1, 4)
show("4:31", "years between her birthdays, for Ben: 5/3", 1 / k, 5 / 3)
show("4:38", "extra distance each time: 0.8 x 5/3 = 4/3", V / k, 4 / 3)
show("4:47", "so he sees one flash every", (1 + V) / k, 3)
show("5:08", "flashes she meets going home: 5 x 1.8", T * (1 + V), 9)
show("5:12", "   per year of her own", T * (1 + V) / H, 3)
show("5:26", "news of the turn reaches Ben in year", T + D, 9)
show("5:34", "years between her flashes after that: 5/3 - 4/3", (1 - V) / k, 1 / 3)
show("", "   so flashes in his last year (no reason given in the film)", 1 / ((1 - V) / k), 3)
show("5:54", "Ben's flashes counted by Ada: 1 + 9", sum(t <= 2 * T + 1e-9 for t in at_ada), 10)
show("", "   of those, by the turn", sum(t <= T + 1e-9 for t in at_ada), 1)
show("6:00", "Ada's flashes counted by Ben: 3 + 3", sum(t <= 2 * T + 1e-9 for t in at_ben), 6)
show("", "   of those, by year 9", sum(t <= 9 + 1e-9 for t in at_ben), 3)

print("\n3. Her map going out")
def out(t, x): return (t - V * x) / k, (x - V * t) / k          # (time, place)
def home(t, x):                                                 # zero at the turn
    return (t - T + V * (x - D)) / k, (x - D + V * (t - T)) / k
show("6:26", "Ben's years while hers counts 3: 3 x 0.6", H * k, 1.8)
show("6:32", "twice that", 2 * H * k, 3.6)
show("7:14", "distance the star comes: 3 x 0.8", H * V, 2.4)
show("7:20", "   as a share of 4 light-years", H * V / D, 0.6)
show("", "   check: the star's place on her map at the start", D * k, 2.4)

print("\n4. The map that never turns")
W = (V + V) / (1 + V * V)
show("8:13", "her speed on it: (0.8 + 0.8) / (1 + 0.8 x 0.8)", W, 0.9756, 5e-5)
show("8:16", "   the same rule for light: (1 + 0.8) / (1 + 0.8)", (1 + V) / (1 + V), 1)
t1, x1 = out(T, D); t2, x2 = out(2 * T, 0)
show("", "   check: from the turn and the reunion themselves", -(x2 - x1) / (t2 - t1), 0.9756, 5e-5)
w = sqrt(1 - W**2)
show("8:20", "her clock on it: root(1 - 0.9756^2)", w, 0.22)
chase = H * V / (W - V)
show("8:29", "the chase: 2.4 / (0.9756 - 0.8)", chase, 13.7, 0.05)
show("", "   with the rounded digits on screen", 2.4 / (0.9756 - 0.8), 13.7, 0.05)
show("8:33", "Ben meanwhile: 13.7 x 0.6", chase * k, 8.2)
show("8:35", "Ada meanwhile: 13.7 x 0.22", chase * w, 3)
show("8:37", "Ben in all: 1.8 + 8.2", H * k + chase * k, 10)

print("\n5. Two clocks, one flash from the middle")
d = D * k
early, late = d / 2 / (1 + V), d / 2 / (1 - V)
show("9:15", "on Ben's map the light needs, each way", D / 2, 2)
show("10:05", "start of each clock from the flash, on her map", d / 2, 1.2)
show("10:18", "to the star's clock: 1.2 / 1.8", early, 2 / 3)
show("10:27", "to Ben's clock: 1.2 / 0.2", late, 6)
show("10:34", "head start", late - early, 16 / 3)
show("10:38", "on the clock: x 0.6", (late - early) * k, 3.2)
show("10:49", "the shortcut: 0.8 x 4", V * D, 3.2)
worst = 0
for v in (0.1, 0.3, 0.5, 0.6, 0.9, 0.99):
    for dd in (1, 3, 7.5):
        kk = sqrt(1 - v * v); e = dd * kk / 2
        worst = max(worst, abs((e / (1 - v) - e / (1 + v)) * kk - v * dd))
show("10:45", "   'works for any trip': largest error over 18 trips", worst, 0, 1e-9)
show("11:06", "the star's clock as it reaches her: 3.2 + 1.8", V * D + H * k, 5)
show("11:22", "Ben's clock then: 5 - 3.2", T - V * D, 1.8)
show("", "   check: Ben's year at her 'now', Lorentz", T - V * D, H * k)

print("\n6. The turn")
show("12:03", "after it: 5 + 3.2", T + V * D, 8.2)
show("", "   check: Ben's event of year 8.2 is at time zero on her map home", home(8.2, 0)[0], 0, 1e-9)
show("12:12", "her 'now' sweeps", 2 * V * D, 6.4)

print("\n7. What she sees")
show("12:45", "Ben in the telescope at the turn: 5 - 4", T - D, 1)
o1, h1 = d / (1 + V), d / (1 - V)
show("13:31", "light on its way, map going out: 2.4 / 1.8", o1, 4 / 3)
show("13:35", "   Ben since then, and his age", 1 + o1 * k, 1.8)
show("13:47", "light on its way, map coming home: 2.4 / 0.2", h1, 12)
show("13:52", "   Ben since then, and his age", 1 + h1 * k, 8.2)
show("", "   check: Ben's event of year 1, age on map going out", out(T, D)[0] - out(1, 0)[0], 4 / 3)
show("", "   check: the same on the map coming home", home(T, D)[0] - home(1, 0)[0], 12)
show("14:16", "1.8 + 6.4 + 1.8", H * k + 2 * V * D + H * k, 10)
show("14:18", "telescope: 1 + 0 + 9", (T - D) + 0 + T * (1 + V), 10)
d3, v3 = 3.0, 0.6
show("14:55", "'Your turn', 3 light-years at 0.6: Ben", 2 * d3 / v3, 10)
show("14:55", "   Ada", 2 * d3 / v3 * sqrt(1 - v3**2), 8)

print("\n8. Ages read off the screen (one decimal)")
def seen_by_ben(t): return t * k / (1 + V) if t <= 9 else H + (t - 9) / ((1 - V) / k)
show("4:53", "Ben's year 5: Ada in his telescope", seen_by_ben(5), 1.7, 0.06)
show("5:36", "Ben 9.2: Ada, same moment on his map", 9.2 * k, 5.5, 0.06)
show("5:36", "   Ada in his telescope (9.15 to 9.25 gives 3.45 to 3.75)", seen_by_ben(9.17), 3.5, 0.06)
show("5:40", "Ben 9.8: Ada, same moment on his map", 9.8 * k, 5.9, 0.06)
show("7:52", "map that never turns, Ben 2.0: Ada", H + (2.0 / k - H) * w, 3.1, 0.06)
show("8:20", "map that never turns, Ben 2.8: Ada", H + (2.8 / k - H) * w, 3.4, 0.06)
show("14:06", "her map home, Ada 4.2: Ben", 8.2 + 1.23 * k, 8.9, 0.06)
show("14:06", "   Ben in her telescope", 1 + 1.23 * 3, 4.7, 0.06)

print("\n9. Drawing scales in the recap, 14:40 (pixels for one year, from the film's source)")
for n, y, p in (("Ben's map", 10, 46), ("the map that never turns", H + chase, 27.6), ("Ada's own two maps", 6, 70)):
    print(f"        {n:<26}{y:5.1f} years at {p:>5} pixels = {y * p:4.0f} pixels tall")

print(f"\n{'Every number agrees with the film.' if not bad else str(bad) + ' readings differ'}")
