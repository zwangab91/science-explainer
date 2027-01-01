"""Independent check of the drooping and curled pizza slice.

Not a mesh simulation. The slice is one smooth sheet: clamp shape + s(r)^2 x a polynomial
in the two flat coordinates (Ritz method), with the full large-rotation thin-plate energy
(stretching + bending + weight + push). The best shape is found with Newton's method.
Usage: python pizza_slice.py [polynomial degree, default 7]
Slice: 23 cm long, 45 degrees wide, 5 mm thick, 3.4 kg per square metre, held along the crust.
"""
import sys, numpy as np, jax, jax.numpy as jnp
jax.config.update("jax_enable_x64", True)
R, HALF, H, NU, RHO, G = .23, np.radians(22.5), .005, .3, 3.4, 9.81
RC = R * 34 / 36                       # the clamp holds the outer 1.3 cm (the crust)
DEG = int(sys.argv[1]) if len(sys.argv) > 1 else 7

def basis():
    """Gauss points on the slice, values and first and second derivatives of s^2 * monomials."""
    gr, wr = np.polynomial.legendre.leggauss(18); gt, wt = np.polynomial.legendre.leggauss(14)
    r = RC * (gr + 1) / 2; th = HALF * gt
    rr, tt = np.meshgrid(r, th, indexing="ij"); w = (np.outer(wr * RC / 2, wt * HALF) * rr).ravel()
    return rr.ravel(), tt.ravel(), w

def parts(u, z, sym):
    """s^2 times products of Chebyshev polynomials. u = distance from the tip along the middle line, z = sideways."""
    s = (1 - (u * u + z * z) / RC**2)
    out = []
    for i in range(DEG + 1):
        for j in range(0 if sym else 1, DEG + 1 - i, 2):
            out.append(s * s * cheb(i, 2 * u / RC - 1) * cheb(j, z / (RC * np.sin(HALF))))
    return jnp.stack(out)
def cheb(n, x):
    a, b = jnp.ones_like(x), x
    if n == 0: return a
    for _ in range(n - 1): a, b = b, 2 * x * b - a
    return b

rr, tt, W = basis(); U, Z = rr * np.cos(tt), rr * np.sin(tt)      # u from the tip (at 0) to the crust
def table(sym):
    f = lambda p: parts(p[0], p[1], sym); P = jnp.stack([jnp.array(U), jnp.array(Z)], 1)
    return jax.vmap(f)(P), jax.vmap(jax.jacfwd(f))(P), jax.vmap(jax.jacfwd(jax.jacfwd(f)))(P)
S, A = table(True), table(False); NS, NA = S[0].shape[1], A[0].shape[1]
def split(q): return q[:NS], q[NS:2 * NS], q[2 * NS:]             # along, up, sideways
def clampshape(K):
    def f(p): return jnp.array([p[0], (1 - jnp.cos(K * p[1])) / K, jnp.sin(K * p[1]) / K])
    P = jnp.stack([jnp.array(U), jnp.array(Z)], 1)
    return jax.vmap(f)(P), jax.vmap(jax.jacfwd(f))(P), jax.vmap(jax.jacfwd(jax.jacfwd(f)))(P)
def shape(q, K):
    a, b, c = split(q); C = clampshape(K); out = []
    for k in range(3): out.append(C[k] + jnp.stack([S[k].swapaxes(1, -1) @ a if k else S[k] @ a,
        S[k].swapaxes(1, -1) @ b if k else S[k] @ b, A[k].swapaxes(1, -1) @ c if k else A[k] @ c], 1))
    return out
PUSHC = (.035, .012)
gw = np.exp(-((U - PUSHC[0])**2 + Z**2) / PUSHC[1]**2); gw = gw * W / (gw * W).sum()
def densities(q, K, E, h=H, nb=NU, D=None):      # nb = Poisson ratio used in bending only; D = bending stiffness
    D = E * h**3 / 12 / (1 - nb**2) if D is None else D
    X, D1, D2 = shape(q, K)
    F = D1; g = jnp.einsum("nki,nkj->nij", F, F); e = (g - jnp.eye(2)) / 2
    n = jnp.cross(F[:, :, 0], F[:, :, 1]); n = n / jnp.linalg.norm(n, axis=1, keepdims=True)
    b = jnp.einsum("nkij,nk->nij", D2, n); tr = lambda m: m[:, 0, 0] + m[:, 1, 1]; sq = lambda m: (m * m).sum((1, 2))
    ws = E * h / 2 / (1 - NU**2) * ((1 - NU) * sq(e) + NU * tr(e)**2)
    wb = D / 2 * ((1 - nb) * sq(b) + nb * tr(b)**2)
    return X, e, b, ws, wb
def energy(q, K, E, load, push, h=H, nb=NU):
    X, e, b, ws, wb = densities(q, K, E, h, nb); w = jnp.array(W)
    return (w * (ws + wb + load * RHO * G * X[:, 1])).sum() + push * (jnp.array(gw) * X[:, 1]).sum()
gr, he, en = jax.jit(jax.grad(energy)), jax.jit(jax.hessian(energy)), jax.jit(energy)
def solve(q, *a):
    for it in range(80):                                       # Newton's method with a line search
        g, Hm = np.array(gr(q, *a)), np.array(he(q, *a)); w, v = np.linalg.eigh(Hm); top = w[-1]
        w = np.where(np.abs(w) < 1e-9 * top, 1e-9 * top, np.abs(w)); d = -v @ ((v.T @ g) / w); e0, t = float(en(q, *a)), 1.
        if -(g @ d) < 1e-12: return q + d, it                 # expected gain below a billionth of the energies involved
        while not float(en(q + t * d, *a)) < e0 + 1e-4 * t * float(g @ d) and t > 1e-5: t /= 2
        q = q + t * d
    print("  not converged, expected gain", -(g @ d)); return q, it
def tip(q, K):
    f = jax.jit(lambda p: parts(p[0], p[1], True)); return float(f(jnp.array([0., 0.])) @ split(q)[1])
def run(K, E, push=0., h=H, nb=NU, steps=8):
    """Load the slice with its weight in steps, then add the push in steps. K = curl at the crust, per metre."""
    q = jnp.zeros(2 * NS + NA)
    for l in np.linspace(0, 1, steps + 1)[1:]: q, it = solve(q, K, E, l, 0., h, nb)
    q0 = q
    for l in np.linspace(0, 1, 5)[1:] if push else []: q, it = solve(q, K, E, 1., push * l, h, nb)
    return q0, q
def report(name, q, K, E):
    X, e, b, ws, wb = map(np.array, densities(q, K, E)); ev = np.linalg.eigvalsh(e)
    print("%-36s tip %6.2f cm   largest stretch %.2f %%   stretching energy %.2f mJ, bending %.2f mJ" %
          (name, tip(q, K) * 100, ev[:, 1].max() * 100, (W * ws).sum() * 1e3, (W * wb).sum() * 1e3)); return X, e, b
def elastica(E):
    """The flat slice as a simple tapered beam of large bend (width grows with distance from the tip)."""
    from scipy.integrate import solve_bvp
    # a = slope angle, M per unit of (2 HALF): M' = V cos a, V' = rho g s ; E H^3/12 s a' = -M
    EI = E * H**3 / 12
    f = lambda s, y: np.array([-y[1] / (EI * np.maximum(s, 1e-9)), RHO * G * s * s / 2 * np.cos(y[0]), np.sin(y[0])])
    s = np.linspace(1e-6, RC, 400); y = np.zeros((3, 400)); y[1] = RHO * G * s**3 / 6; y[0] = (RC - s) * 2
    sol = solve_bvp(f, lambda a, b: np.array([a[1], b[0], b[2]]), s, y, max_nodes=100000, tol=1e-8)
    return sol.sol(1e-6)[2] if sol.success else float("nan")
if __name__ == "__main__":
    print("polynomial degree", DEG, "unknowns", 2 * NS + NA)
    print("slice mass %.1f g" % (RHO * R * R * HALF * 1e3), " edges lifted by the curl at the crust: %.2f cm" % ((1 - np.cos(8 * R * HALF)) / 8 * 100))
    E = 1.1e6
    q0, _ = run(.01, E); report("flat slice, 1.1 MPa", q0, .01, E)
    q1, q2 = run(8., E, push=.13); report("curled 8 per metre", q1, 8., E); X, e, b = report("curled and pushed down with 0.13 N", q2, 8., E)
    X0, e0, b0 = map(np.array, densities(q1, 8., E)[:3])
    # where is the extra stretch: compare the edges of the slice with its middle line
    u = U; edge = np.abs(tt) > HALF * .8; mid = np.abs(tt) < HALF * .25; band = (u > .10) & (u < .19)
    for n_, ee in (("before the push", e0), ("with the push", e)):
        print("  strain along the slice, 10 to 19 cm from the tip, %s: edges %+.2f %%, middle %+.2f %%" % (n_, ee[edge & band, 0, 0].mean() * 100, ee[mid & band, 0, 0].mean() * 100))
    print("== Flat slice against the tapered beam formula (the plate should be a little stiffer, because the clamp is curved)")
    for E in (1.1e6, 17.6e6): print("  %.1f MPa: this model %.2f cm, beam %.2f cm" % (E / 1e6, tip(run(.01, E)[0], .01) * 100, elastica(E) * 100))
    print("== Same slice, but bending with a Poisson ratio of -1/3, which is how a mesh of equal triangles with hinges behaves (film_mesh_test.py)")
    E = 1.1e6; a, b = run(8., E, .13, nb=-1 / 3); print("  flat %.1f cm, curled %.1f cm, curled and pushed %.1f cm" % (tip(run(.01, E, nb=-1 / 3)[0], .01) * 100, tip(a, 8.) * 100, tip(b, 8.) * 100))
    print("== Which slice of the same weight has the shapes seen in the film (flat -12.3, curled -1.3, pushed -5.9)?")
    for h in (.005, .004, .003, .0025):
        E = 1.42e6 * (.005 / h)**3; a, b = run(8., E, .13, h=h); print("  base %.1f mm thick, stiffness %4.1f MPa: flat %.1f, curled %.1f, pushed %.1f cm" % (h * 1e3, E / 1e6, tip(run(.01, E, h=h)[0], .01) * 100, tip(a, 8.) * 100, tip(b, 8.) * 100))
    print("== More curl holds the 5 mm, 1.1 MPa slice higher")
    for K in (5., 8., 11., 14.): print("  edges lifted %.1f cm: tip %.1f cm" % ((1 - np.cos(K * R * HALF)) / K * 100, tip(run(K, 1.1e6)[0], K) * 100))
