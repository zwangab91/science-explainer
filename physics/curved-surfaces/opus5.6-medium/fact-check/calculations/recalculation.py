"""Recalculates the numbers and pictures in the film "Curved Surfaces" from first principles.
Usage: python recalculation.py countries50m.geojson   (Natural Earth country outlines, 1:50 million)
"""
import sys, json, numpy as np, mpmath as mp
deg = np.degrees
print("== 1. Triangle on paper (59, 59, 62 degrees) and on the tube")
a = np.radians([59, 59, 62.]); base = 15.; A = np.array([0, 0.]); B = np.array([base, 0.])
c = base * np.sin(a[1]) / np.sin(a[2]); C = c * np.array([np.cos(a[0]), np.sin(a[0])])
def tube(p, r=4.2): return np.stack([r * np.sin(p[..., 1] / r), r * (1 - np.cos(p[..., 1] / r)), p[..., 0]], -1)
def corner(P, Q, S, f, h=1e-5):
    u = f(P + h * (Q - P)) - f(P - h * (Q - P)); v = f(P + h * (S - P)) - f(P - h * (S - P)); return deg(np.arccos(u @ v / np.linalg.norm(u) / np.linalg.norm(v)))
L = lambda P, Q, f: np.linalg.norm(np.diff(f(P + np.linspace(0, 1, 200001)[:, None] * (Q - P)), axis=0), axis=1).sum()
for n, f in (("flat", lambda p: np.concatenate([p, 0 * p[..., :1]], -1)), ("tube", tube)):
    an = [corner(A, B, C, f), corner(B, C, A, f), corner(C, A, B, f)]; print("  %s: corners %.3f %.3f %.3f sum %.4f, sides %.5f %.5f %.5f cm" % (n, *an, sum(an), L(A, B, f), L(B, C, f), L(C, A, f)))

print("== 2. The bending surface (waist surface to spiral ramp): Gauss's number from lengths alone")
def sheet(u, v, t):  # the classical family of isometric surfaces joining a catenoid and a helicoid
    return np.stack([np.cos(t) * np.cosh(v) * np.cos(u) + np.sin(t) * np.sinh(v) * np.sin(u), np.cos(t) * np.cosh(v) * np.sin(u) - np.sin(t) * np.sinh(v) * np.cos(u), np.cos(t) * v + np.sin(t) * u], -1)
def defect(v0, t, h=.004):   # angle missing round one point of a small triangulated patch / its share of area
    k = np.arange(6); ring = sheet(.7 + h * np.cos(k * np.pi / 3), v0 + h * np.sin(k * np.pi / 3), t) ; o = sheet(np.array(.7), np.array(v0), t); e = ring - o; l = np.linalg.norm(e, axis=1); tot = ar = 0
    for i in range(6): j = (i + 1) % 6; co = e[i] @ e[j] / l[i] / l[j]; tot += np.arccos(co); ar += np.linalg.norm(np.cross(e[i], e[j])) / 2
    return (2 * np.pi - tot) / (ar / 3)
for v0, lab in ((0, -1.00), (.62, -.48), (-1.05, -.15)): print("  label %.2f: exact -1/cosh^4 = %.3f; from a small patch, at four stages of bending:" % (lab, -1 / np.cosh(v0)**4), " ".join("%.3f" % defect(v0, t) for t in (0, .5, 1., np.pi / 2)))
p, q = (.1, -.9), (1.7, 1.1); s = np.linspace(0, 1, 100001); pa = (p[0] + s * (q[0] - p[0]), p[1] + s * (q[1] - p[1]))
print("  length of one line drawn on it at those stages:", " ".join("%.6f" % np.linalg.norm(np.diff(sheet(*pa, t), axis=0), axis=1).sum() for t in (0, .5, 1., np.pi / 2)))

print("== 3. Maps")
from pyproj import Geod; from shapely.geometry import shape; import shapely
G = Geod(ellps="WGS84"); fe = json.load(open(sys.argv[1]))["features"]; pr = lambda f, k: f["properties"].get(k, f["properties"].get(k.lower()))
area = lambda g: abs(G.geometry_area_perimeter(g)[0]) / 1e12
gl = [shape(f["geometry"]) for f in fe if pr(f, "NAME") == "Greenland"]; af = [shape(f["geometry"]) for f in fe if pr(f, "CONTINENT") == "Africa"]
gA, aA = sum(map(area, gl)), sum(map(area, af)); merc = lambda p: np.stack([np.radians(p[:, 0]), np.log(np.tan(np.pi / 4 + np.radians(np.clip(p[:, 1], -85, 85)) / 2))], 1)
gM, aM = (sum(shapely.transform(g, merc).area for g in z) for z in (gl, af))
print("  Greenland %.3f, Africa %.2f million square km: Africa is %.1f times bigger. On the Mercator map Greenland covers %.2f of Africa's area" % (gA, aA, aA / gA, gM / aM))
print("  with the published 2.166 and 30.37 million square km: %.1f" % (30.37 / 2.166))
for la in (0, 30, 60):
    c = np.cos(np.radians(la)); print("  circle at %2d degrees: Mercator wide x%.2f tall x%.2f; equal-area (45 degree) map wide x%.2f tall x%.2f, area x%.3f" % (la, 1 / c, 1 / c, .5**.5 / c, c / .5**.5, 1.))

print("== 4. The ant's walk: three quarter circles with right-angle turns")
def walk(turns, legs):
    P, d = np.array([0, 0, 1.]), np.array([1., 0, 0])
    for w, t in zip(legs, turns): P, d = P * np.cos(w) + d * np.sin(w), d * np.cos(w) - P * np.sin(w); d = d * np.cos(t) + np.cross(P, d) * np.sin(t)
    return P, d
P, d = walk([np.pi / 2] * 3, [np.pi / 2] * 3); print("  ball: ends %.1e from the start; facing the first direction again: %s; corners 90+90+90 = 270; triangle covers 1/8 of the ball, excess = area/radius^2 = %.1f degrees" % (np.linalg.norm(P - [0, 0, 1]), np.allclose(d, [1, 0, 0]), deg(4 * np.pi / 8)))
print("  flat paper: three equal legs with two right-angle turns end one leg length from home (square with a missing side)")

print("== 5. Three light beams round the Sun (exact paths in the Schwarzschild field)")
mp.mp.dps = 40; GM, cl, Rs = mp.mpf("1.32712440018e20"), mp.mpf(299792458), mp.mpf("6.957e8"); rs = 2 * GM / cl**2; f = lambda r: 1 - rs / r
def excess(rmin):     # equilateral, corners where beams meet, closest distance rmin, half-angle swept 60 degrees
    b = rmin / mp.sqrt(f(rmin)); u0 = 1 / rmin
    def swept(rc):    # angle from the closest point out to rc, with u = 1/r = u0 (1 - x^2)
        def F(x): u = u0 * (1 - x * x); return 2 * u0 / mp.sqrt(u0 * ((u0 + u) - rs * (u0**2 + u0 * u + u**2)))
        return mp.quad(F, [0, mp.sqrt(1 - rmin / rc)])
    rc = mp.findroot(lambda r: swept(r) - mp.pi / 3, (2 * rmin, 2.001 * rmin)); psi = mp.asin(b * mp.sqrt(f(rc)) / rc)
    return rc, 6 * psi - mp.pi
for k in (1, 1.75):
    rc, ex = excess(k * Rs); w = 3 * (4 * GM / (cl**2 * k * Rs)) * mp.cos(mp.pi / 6); print("  closest distance %.2f Sun radii (corners at %.2f): sum - 180 = %.3f arcsec = %.5f degrees; weak-field formula %.3f arcsec" % (k, rc / Rs, mp.degrees(ex) * 3600, mp.degrees(ex), mp.degrees(w) * 3600))
print("  one beam grazing the Sun, full deflection: %.3f arcsec" % (mp.degrees(4 * GM / (cl**2 * Rs)) * 3600))
# a triangle that does not go round the Sun (weak field: each beam's direction change, straight-line integral of the pull)
def turn(P, Q):       # change of direction toward the Sun side, signed, for straight path P to Q; factor 2 = space + time
    P, Q = np.array(P, float), np.array(Q, float); l = np.linalg.norm(Q - P); t = (Q - P) / l; n = np.array([-t[1], t[0]]); s = np.linspace(0, l, 400001); X = P + s[:, None] * t; r = np.linalg.norm(X, axis=1); g = -(X @ n) / r**3
    # angles between chord and ray at both ends add up to the total turn
    return np.trapezoid(g, s) * 2 * float(GM / cl**2) / float(Rs)
def tri(V): return sum(turn(V[i], V[(i + 1) % 3]) for i in range(3))      # counter-clockwise; positive turn = bulge outward
E = [(3.5 * np.cos(x), 3.5 * np.sin(x)) for x in np.radians([90, 210, 330])]; print("  same method, triangle round the Sun: %+.3f arcsec" % (deg(tri(E)) * 3600))
V = [(1.5 + 0, -1.5), (4.5, 0), (1.5, 1.5)]; print("  a triangle beside the Sun (Sun outside it): %+.3f arcsec, so less than 180 degrees" % (deg(tri(V)) * 3600))
