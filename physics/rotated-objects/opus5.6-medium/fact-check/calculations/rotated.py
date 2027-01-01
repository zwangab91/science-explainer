"""Fact-check of "Why Fast Objects Look Rotated". Everything from two rules: light travels at 1, and a moving
length shrinks to root(1 - v^2). Lengths in meters, light speed 1. Run: python3 rotated.py (needs numpy)."""
import numpy as np
V = .8; c = 299792458.0
sq = lambda v: np.sqrt(1 - v*v)
def seen(p, v, D, t0=0., squash=True, delay=True):
    """Direction (x/depth, y/depth) in which a camera at the origin sees points p of an object that moves along x.
    p: rest-frame points (x, y, z), z = depth beyond the object's centre, D = distance. The photo is taken when light
    arrives that left the centre at x = 0 and closest approach, shifted by t0."""
    p = np.atleast_2d(p).astype(float); g = sq(v) if squash else 1.
    X, Y, Z = p[:, 0]*g, p[:, 1], D + p[:, 2]
    if not delay: return np.c_[(X + v*t0)/Z, Y/Z]
    T = D + t0                                     # arrival time; emission at te: T - te = |r(te)|, r = (X + v te, Y, Z)
    a = 1 - v*v; b = T + v*X; q = T*T - X*X - Y*Y - Z*Z
    te = (b - np.sqrt(b*b - a*q))/a
    return np.c_[(X + v*te)/Z, Y/Z]
corner = lambda x, z: [x, 0, z]
def widths(v, D, **k):
    P = seen([corner(-.5, .5), corner(-.5, -.5), corner(.5, -.5)], v, D, **k)[:, 0]*D
    return P[1]-P[0], P[2]-P[1]
def turned(A, D):
    R = lambda x, z: [x*np.cos(A) - z*np.sin(A), 0, x*np.sin(A) + z*np.cos(A)]
    q = [R(-.5, .5), R(-.5, -.5), R(.5, -.5)]; P = [w[0]/(D+w[2])*D for w in q]; return P[1]-P[0], P[2]-P[1]

print("1. Tail and near side in the photo, from far away (1000 km)")
for v in (.5, .8, .9, .99, .999):
    a, b = widths(v, 1e6); print("   v = %.3f: tail %.3f, near side %.3f, squares add to %.4f, turn %.1f degrees" % (v, a, b, a*a+b*b, np.degrees(np.arctan2(a, b))))
print("   no squash, v = 0.8: tail %.2f, near side %.2f (no turned cube can do that)" % widths(.8, 1e6, squash=False))
print("   an ordinary cube turned 53.13 degrees: %.3f, %.3f" % turned(np.arcsin(.8), 1e6))
print("   from the film's 42 m: fast %.3f, %.3f" % widths(.8, 42.))

print("2. Delay: 1 m takes %.2f billionths of a second, in which the die moves %.2f m" % (1e9/c, V))

print("3. Can light from the tail get past the die? Slowest escape, straight at the camera from the far corner:")
print("   after 1 m of travel the tail plane has moved 0.8 m ahead, so nothing is in the way: %s" % (V*1 > 0))
print("   The front face sends light to the camera only if it moves forward faster than the die: cos(angle) > v,")
print("   that is within %.1f degrees of the line of flight. Side-on (90 degrees) it is hidden." % np.degrees(np.arccos(V)))

print("   Check with the corners: does the front face turn toward the camera? D = 42 m, die seen at angle A from its line of flight")
def front(A, v=V, D=42.):
    # Arrival time chosen so that the light leaves the centre when the die is at angle A, still coming closer.
    x = -D/np.tan(np.radians(A)); R = np.hypot(x, D); t0 = (x/v + R) - D
    P = seen([[.5, -.5, -.5], [.5, .5, -.5], [.5, .5, .5], [.5, -.5, .5]], v, D, t0); x, y = P.T
    return .5*np.sum(x*np.roll(y, -1) - np.roll(x, -1)*y) > 0    # same winding as the near side when it is visible
ref = front(20., 1e-6)                                            # a slow die coming closer shows its front
for A in (20, 30, 36, 38, 45, 60, 89): print("      A = %2d degrees: front %s (slow die: %s)" % (A, "seen" if front(A) == ref else "hidden", "seen" if front(A, 1e-6) == ref else "hidden"))

print("4. The ball's outline: the rim of the photo lies on one circular cone if n.d is the same for every rim direction d")
def outline(v, D):
    # A surface point p is on the rim where the ray to the camera grazes the ball. In the ball's own frame the camera is a
    # point too, so the rim is the ordinary circle seen from there; carry it into the ground frame and look with seen().
    g = 1/sq(v)                                    # event of the photo, t = D after the centre passed x = 0
    c2 = np.array([-g*v*D, 0, -D]); L = np.linalg.norm(c2); u = c2/L  # camera's place in the ball's frame at that event
    a = np.cross(u, [0, 1, 0]); a /= np.linalg.norm(a); b = np.cross(a, u); q = np.linspace(0, 2*np.pi, 400, endpoint=False)
    rim = .25/L*u + .5*np.sqrt(1 - .25/L**2)*(np.outer(np.cos(q), a) + np.outer(np.sin(q), b))
    s = seen(rim, v, D); d = np.c_[s, np.ones(len(s))]; d /= np.linalg.norm(d, axis=1)[:, None]
    n = np.linalg.lstsq(d, np.ones(len(d)), rcond=None)[0]; r = np.arccos(d@(n/np.linalg.norm(n))); return np.degrees(r.min()), np.degrees(r.max())
for v, D in ((.8, 42.), (.999, 42.), (.8, 1.2), (.999, 1.2)): print("   v = %.3f from %4.1f m: smallest and largest radius of the outline %.5f and %.5f degrees" % ((v, D) + outline(v, D)))

print("5. Energy of 1 kg at 0.8: %.2e J = %.1f million tons of TNT" % ((1/sq(V)-1)*c*c, (1/sq(V)-1)*c*c/4.184e15))
print("6. Vienna: 300 ps gate = %.1f cm of depth, 400 ps steps = %.1f cm, cube moves %.1f cm a step, light at 30 pictures a second %.1f m/s" % (300e-12*c/2*100, 400e-12*c/2*100, .8*400e-12*c/2*100, 30*400e-12*c/2))
print("   slow-down in the first pass: 0.8 of light speed shown as 5 m a second = %.0f million times" % (V*c/5/1e6))
print("7. Color if seen side-on at 0.8: light arrives at %.2f of its frequency" % sq(V))
print("8. Vertical edges up close, 2.3 m, die 1 m: bend of the tail's far edge %.1f cm, near edge %.1f cm" % tuple(100*abs(np.diff(seen([[-.5, 0, z], [-.5, .5, z]], V, 2.3)[:, 0])[0])*(2.3+z) for z in (.5, -.5)))
