"""Independent recalculation of the numbers in the film "Resonance".
Shares no code with the film. Needs numpy and scipy.  python3 recalculation.py > recalculation-result.txt"""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import ellipk
pi, g = np.pi, 9.81
rng = np.random.default_rng(3)

print("== 1. Swing (2.4 m ropes, 25 kg, 8 N for 0.8 s, 5% lost per swing) ==")
L, m, F, tp = 2.4, 25., 8., .8
T0 = 2*pi*np.sqrt(L/g)
def period(a):                                   # exact pendulum period, amplitude a (metres along the arc)
    return T0*2/pi*ellipk(np.sin(a/L/2)**2)
print(f"period: small {T0:.2f} s, at 1 m {period(1):.2f} s, at 1.6 m {period(1.6):.2f} s")
c = -2*np.log(.95)/T0                            # damping: amplitude falls to 95% in one period
def rhs(t, y, f): return [y[1], -g/L*np.sin(y[0]) - c*y[1] + f/(m*L)]
turn = lambda t, y, f: y[1]
turn.direction = 1                               # rear turning point: speed goes from backward to forward
def on_time(n):                                  # she is pushed each time she starts forward, found from her own motion
    y, reach = [0., 0.], []
    for k in range(n):
        s = solve_ivp(rhs, (0, tp), y, args=(F,), rtol=1e-9, atol=1e-11); top = s.y[0].max()
        s = solve_ivp(rhs, (0, 9), s.y[:, -1], args=(0.,), events=turn, rtol=1e-9, atol=1e-11, max_step=.02)
        y = s.y_events[0][0]; q = s.t <= s.t_events[0][0]
        reach.append(max(top, s.y[0][q].max())*L)
    return reach
A = on_time(120)
print("reach after push 1, 2, 3, 4, 10, 20, 60, 120:", [round(float(A[i-1]), 2) for i in (1, 2, 3, 4, 10, 20, 60, 120)], "m")
def clock(P, T=240):                             # pushes by the clock, every P seconds, always forward
    y, t, best = [0., 0.], 0., 0.
    while t < T:
        for f, d in ((F, tp), (0., P-tp)):
            s = solve_ivp(rhs, (0, d), y, args=(f,), rtol=1e-8, atol=1e-10, max_step=.03); y = s.y[:, -1]
            best = max(best, abs(s.y[0]).max()*L)
        t += P
    return best
for P in (1.9, 2.2, 2.5, 2.8, T0, 3.4, 4.0): print(f"  push every {P:.2f} s: largest reach in 4 minutes {clock(P):.2f} m")
print(f"  push every {2*T0:.2f} s (every second swing): {clock(2*T0):.2f} m  (a slower rhythm that also works)")
print(f"pushes carried when the climb ends: 1/(1-0.95) = {1/.05:.0f}")

print("\n== 2. Row of pendulums (1.02 to 0.46 Hz, Q 40, bar 5 mm each way) ==")
n = 21; f0 = np.linspace(1.02, .46, n); Ls = g/(2*pi*f0)**2; Q = 40.; X = .005
print(f"lengths {Ls[0]*100:.0f} to {Ls[-1]*100:.0f} cm; simple resonance formula gives Q x 5 mm = {Q*X*100:.0f} cm")
for name, i, k in (("first", 10, .992), ("second", 4, .985)):
    w0, w = 2*pi*f0, 2*pi*f0[i]*k
    def r(t, y):
        x, v = y[:n], y[n:]; u = X*min(1, t/1.5)*np.sin(w*t)
        return np.r_[v, -g*np.sin((x-u)/Ls) - w0/Q*v]
    s = solve_ivp(r, (0, 90), np.zeros(2*n), max_step=.03, rtol=1e-7)
    R = abs(s.y[:n, s.t > 90-2/f0[i]]).max(1)*100; o = np.argsort(R)[::-1]
    print(f"  {name} rhythm {w/2/pi:.3f} Hz: biggest is ball {o[0]+1} (meant: {i+1}) {R[o[0]]:.1f} cm, next {R[o[1]]:.1f} cm, median {np.median(R):.1f} cm")

print("\n== 3. Wine glass (Glasgow measurements: about 630 Hz, Q 3500 to 4200, rims broke from about 2 mm) ==")
f, Q, a = 630., 3500., 2e-3; w = 2*pi*f
print(f"added per push pi a/Q = {pi*a/Q*1e3:.4f} mm; pushes carried Q/pi = {Q/pi:.0f}; build-up time 2Q/w = {2*Q/w:.2f} s, 95% after {3*2*Q/w:.1f} s")
rr = .99; print(f"1% low: {Q*np.hypot(1-rr**2, rr/Q):.1f} times smaller")
for lab, E, amp in (("brandy glass 0.1 J at 2 mm each way", .1, 2e-3), ("wine glass 0.001 J at 0.125 mm each way", 1e-3, .125e-3), ("wine glass 0.001 J at 0.25 mm each way", 1e-3, .25e-3)):
    M = 2*E/(w*amp)**2; Fp = M*w**2*a/Q
    print(f"  {lab}: moving mass {M*1e3:.1f} g, push needed for 2 mm {Fp*1e3:.0f} mN = weight of {Fp/g*1e3:.1f} g")
for q in (1800, 2500): print(f"  same brandy glass with its own Q of {q}: push for 2 mm {2*.1/(a*q)*1e3:.0f} mN = weight of {2*.1/(a*q)/g*1e3:.1f} g")
p = 2e-5*10**(125/20)*2**.5; R, h = .035, .09; ka = w/343*R
# plane wave on a rigid cylinder, part with the shape cos 2 phi: |p2| = p * 4/(pi ka |H2'(ka)|)
from scipy.special import h1vp
p2 = p*4/(pi*ka*abs(h1vp(2, ka)))
Fs = p2*pi*R*h/3                                 # weighted by cos 2 phi round the rim and by (height)^2 up the wall
print(f"  from the sound: 125 dB = {p:.0f} Pa peak, ka = {ka:.2f}, squeezing part {p2:.1f} Pa, push {Fs*1e3:.0f} mN = weight of {Fs/g*1e3:.1f} g")
from scipy.optimize import brentq
for d in (1., 2.):                               # measured: the glass's own pitch falls 1 to 2 Hz as the swing nears breaking
    x = brentq(lambda x: x*np.hypot(1, 2*Q*d*x*x/f)-1, 0, 1)
    print(f"  pitch falls {d:.0f} Hz ({1200*np.log2(f/(f-d)):.0f} hundredths of a semitone): a note held exactly still reaches {x*100:.0f}% of the full swing, so it must follow the glass down")
print("  one A4 sheet of 80 g/m2 weighs 5.0 g")

print("\n== 4. London Millennium Bridge ==")
for ff, amp in ((1.0, .07), (1.0, .075), (.8, .05), (.5, .07)):
    print(f"  {amp*100:.1f} cm each way at {ff} Hz: {(2*pi*ff)**2*amp/g:.2f} g   (measured on the day: 1.86 to 2.45 m/s2 = 0.19 to 0.25 g)")
mw, H, b = 76.9, 1.17, .0157; Om = np.sqrt(g/H)  # inverted pendulum walker; foot placed by Hof's balance rule
def walker(fb, fs, Xb, T, ph, rel=0):                   # closed form within each step: no time stepping error
    wb = 2*pi*fb; d = .5/fs; y = v = 0.; s = 1; t = 0.; W = V = 0.; pts = 60; steps = []
    xb = lambda t: Xb*np.sin(wb*t+ph); vb = lambda t: Xb*wb*np.cos(wb*t+ph)
    while t < T:
        P = y + (v-rel*vb(t))/Om + s*b           # foot position over the ground; it then rides on the deck
        tt = np.linspace(0, d, pts); D = xb(t+tt)-xb(t)
        # u'' = Om^2 (u - P - D); D = Xb sin(..) - xb(t): particular solution for the sine part
        k = Om**2/(Om**2+wb**2); part = k*xb(t+tt) ; dpart = k*vb(t+tt)
        c0 = P - xb(t)
        A0, B0 = y-c0-part[0], (v-dpart[0])/Om
        yy = c0+part+A0*np.cosh(Om*tt)+B0*np.sinh(Om*tt); vv = dpart+Om*(A0*np.sinh(Om*tt)+B0*np.cosh(Om*tt))
        fo = -mw*Om**2*(yy-P-D)                  # force on the deck
        if t > 20: W += np.trapezoid(fo*vb(t+tt), tt); V += np.trapezoid(vb(t+tt)**2, tt); steps.append((s, np.trapezoid(fo, tt)/d))
        y, v = yy[-1], vv[-1]; s = -s; t += d
    return W/V, steps
_, st = walker(.5, 1., 1e-9, 24, 0); print("  still deck, mean push per step (N):", [round(q[1]) for q in st[:4]], "(they cancel)")
for ph in (0, pi/2):
    S, st = walker(.5, 1., .045, 60, ph); print(f"  deck +-4.5 cm at 0.5 Hz, two steps a second, start {ph:.1f}: pushes (N) {[round(q[1]) for q in st[:4]]}, work rate / v^2 = {S:+.0f} N s/m")
print("  mean over 60 walkers of different pace (0.8 to 1.05 Hz) and phase, small sway; plus = feeds the sway:")
for fb in (.48, .8, 1.03):
    q = list(zip(rng.uniform(.8, 1.05, 60), rng.uniform(0, 2*pi, 60)))
    S, R = ([walker(fb, fs, .01, 300, ph, rel)[0] for fs, ph in q] for rel in (0, 1))
    print(f"    deck at {fb} Hz: {np.mean(S):+.0f} N s/m each (spread {np.std(S):.0f}); if people sensed speed relative to the deck instead: {np.mean(R):+.0f}")
print("    engineers' measured average: about +300 N s/m (quoted in Eckhardt et al. 2007)")
# growth: crowd force = +k v per person, against damping; N people walking evenly spaced along the span
print("  net damping changes sign at the critical number: below it any sway dies, above it any sway grows")
z, fb = .007, .5
for N in (130, 155, 165, 186, 210):
    r = 2*pi*fb*z*(N/160-1); print(f"    {N} people: sway {'doubles in '+format(np.log(2)/r,'.0f')+' s' if r>0 else 'halves in '+format(-np.log(2)/r,'.0f')+' s'}")
print(f"  dampers: 0.5% to 20% damping = {20/.5:.0f} times quicker forgetting; 0.25 g to 0.006 g = {.25/.006:.0f} times less shaking")

print("\n== 5. Tacoma Narrows ==")
U, hh, B, ft = 18., 2.4, 12., .19              # wind, deck height, deck width, twisting rate (Song et al. 2022)
print(f"  natural vortex rhythm 0.111 U/h = {.111*U/hh:.2f} Hz, against a twist of {ft} Hz: {.111*U/hh/ft:.1f} times faster, so no simple match")
print(f"  twist feeds itself above about 4 f B = {4*ft*B:.0f} m/s; the wind was {U:.0f} m/s")
