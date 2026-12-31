"""Recalculates the numbers in the film "Ghost Particles in Antarctic Ice".
Inputs are published values, named in each line. Python standard library only."""
from math import erfc, sqrt, acos, degrees, log10, pi

def one_sided(sigma):
    return 0.5 * erfc(sigma / sqrt(2))

print("== NGC 1068: odds of a fluke (IceCube, arXiv 2510.13403) ==")
for name, s, neglog in [("list of 110 chosen objects", 4.0, 4.5), ("scan of the whole northern sky", 1.4, 1.1)]:
    p = one_sided(s)
    print(f"{name}: {s} sigma -> p = {p:.2e}, 1 in {1/p:,.0f}; table value 10^-{neglog} -> 1 in {10**neglog:,.0f}")
p_local = 10**-6.6
print(f"single spot, no correction: 10^-6.6 -> 1 in {1/p_local:,.0f}; times 110 objects -> 1 in {1/(110*p_local):,.0f}")

print("\n== Energies ==")
beam = 6.8e12  # eV, one LHC proton
print(f"highest cosmic rays 1e20 eV / LHC proton = {1e20/beam:.2e}")
for n, e in [("Bert", 1.041e15), ("Ernie", 1.141e15)]:
    print(f"{n}: {e/beam:.0f} times an LHC proton")

print("\n== Ice ==")
rho = 0.917  # t/m3
for side in (1, 100, 1000):
    print(f"cube of side {side} m: {rho*side**3:.3g} t")
print(f"sensors: 86 x 60 = {86*60}")
for m in (1350, 1450, 2450, 2500):
    print(f"{m} m = {m/1609.344:.2f} mile")
print(f"Burj Khalifa 828 m inside 1,000 m of instrumented depth: {828 < 2450-1450}")

print("\n== Light and muon in ice ==")
n_phase, n_group = 1.31, 1.356
print(f"light slower by {100*(1-1/n_group):.0f}% (pulse), {100*(1-1/n_phase):.0f}% (wave crests)")
theta = degrees(acos(1/n_phase))
print(f"light leaves at {theta:.1f} deg to the track; half-angle of the light cone {90-theta:.1f} deg")
print(f"slow motion, 265 ns of real time per second of film: {1/265e-9:.2e} times slower")
print(f"muon crosses 1,000 m in {1000/2.998e8*1e6:.1f} microseconds")

print("\n== Counts ==")
mu_rate = 2700        # events/s, median (JINST 12 P03012)
nu_day = 275          # atmospheric neutrinos per day (IceCube facts page)
mu_day = mu_rate*86400
print(f"muons per day {mu_day:.2e}; per atmospheric neutrino {mu_day/nu_day:,.0f}")
print(f"atmospheric neutrinos per year {nu_day*365.25:,.0f}; per neutrino from space (about 100 a year) {nu_day*365.25/100:,.0f}")
print(f"2010 to 2012 search: 26 + 2 = {26+2} events, background 6.0 + 4.6 = {6.0+4.6:.1f}")

print("\n== Distance and Earth ==")
print(f"14.4 Mpc = {14.4*3.2616:.0f} million light-years")
print(f"core {3480/6371:.2f} and inner core {1220/6371:.2f} of the Earth's radius")
