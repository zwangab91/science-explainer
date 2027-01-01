# The Glueball: numbers in the film, recomputed from the published inputs. Standard library only.
hbar = 6.582119569e-22   # MeV s
c = 2.99792458e8         # m/s
mp = 938.27208943        # proton, MeV
d_p = 2 * 0.841          # proton width from its charge radius, fm
P = lambda MeV: MeV / mp

print("1. Weights in protons")
for name, m in [("X(2370), combined fit 2359", 2359), ("  low end 2345", 2345), ("  high end 2372", 2372),
                ("X(2370), 2024 fit 2395", 2395), ("predictions, low end 2300", 2300), ("predictions, high end 3000", 3000),
                ("eta_c 2984", 2984), ("lightest glueball kind, 1500", 1500), ("lightest glueball kind, 1700", 1700)]:
    print(f"   {name:32s} {P(m):.2f}")

print("2. Life of X(2370) against light crossing a proton (width 1.68 fm)")
for G in (141, 170, 214):
    t = hbar / G
    print(f"   width {G} MeV: {t:.2e} s, light goes {t*c*1e15:.2f} fm = {t*c*1e15/d_p:.2f} of a proton")

print("3. Sigma and anti-Sigma together")
for n, m in (("plus", 1189.37), ("zero", 1192.642), ("minus", 1197.449)):
    print(f"   {n:6s} {2*m:.0f} MeV = {P(2*m):.2f} protons, {2*m-2359:+.0f} MeV from X(2370)")

print("4. Clue 1, per million J/psi (BESIII Table II)")
print("   light + phi  : eta(1405) 3.57, X(1835) 3.37, X(2370) under 0.11  -> at least", round(3.37/0.11), "to", round(3.57/0.11), "times weaker")
print("   light + omega: eta(1405) 3.54, X(1835) under 0.11, X(2370) under 0.04 -> X(1835) does not shine this way either")

print("5. Clue 2")
print(f"   K*(892)K below 0.081 of K K pi: under 1 in {1/0.081:.1f}")
print("   dots per lane, film 3.25 : 3.2 : 1.94 : 0.39; BESIII Table I 3.25, 3.2, 1.94, 0.39 (x 1e-4)")

print("6. Pseudoscalar glueball, published grid calculations (GeV)")
for who, m, e in (("no quarks, Morningstar and Peardon 1999", 2.59, .136), ("no quarks, Chen et al. 2006", 2.56, .125),
                  ("no quarks, Meyer (thesis)", 2.25, .117), ("no quarks, Athenodorou and Teper 2020", 2.599, .039), ("no quarks, Gui et al. 2019", 2.395, .014),
                  ("two heavy quarks, Sun et al. 2018", 2.573, .055), ("two heavy quarks, lighter", 2.585, .065),
                  ("quarks at their real masses, Chen et al. 2021", 2.8, .2)):
    print(f"   {who:48s} {m:.2f} +- {e:.2f}  top {m+e:.2f}   = {P(1000*m):.2f} protons")

print("7. Film's own gluon field")
a = 0.0931
print(f"   24 points x {a} fm = {24*a:.2f} fm = {24*a/d_p:.2f} proton widths")
t0 = 2.90 + (0.3 - 0.2849) / ((0.2849 - 0.2755) / 0.10)
print(f"   t2E reaches 0.3 at t = {t0:.2f}")

print("8. Dying ripples: time to fall to half")
for n in (1, 2.5):
    print(f"   {n} protons: {hbar/(n*mp)*0.693:.2e} s")
