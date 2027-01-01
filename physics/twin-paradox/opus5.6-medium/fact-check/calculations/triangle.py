"""Fact-check of the Twin Paradox, 12:17 cut: the new scene at 1:13 to 2:17 (why the times fit Pythagoras).
Years and light-years, so light moves at 1. Run: python3 triangle.py (no extra packages)."""
from math import sqrt, hypot
V, D = .8, 4.
g = 1/sqrt(1 - V*V)
def ship(t, x, y):                                  # a place and moment for Ben, carried over to Ada's ship
    return g*(t - V*x), g*(x - V*t), y

print("1. The film's order of steps, each from the one before")
T = D/V; slant = T; h = sqrt(slant**2 - D**2); tau = h
print("   Ben's time %.0f years, light's path %.0f, ship's path %.0f, height %.0f light-years, Ada's time %.0f years, ratio %.0f%%" % (T, slant, D, h, tau, 100*tau/T))
print("2. Separate check: carry the flash's start and end over to the ship (Lorentz transformation)")
a, b = ship(0, 0, 0), ship(T, D, h)
print("   start: time %.0f, sideways %.0f, up %.0f; end: time %.1f, sideways %.1f, up %.1f. So straight up, 3 light-years, 3 years" % (a + tuple(abs(round(q, 9)) for q in b)))
s = ship(T, D, 0); print("   Ada reaches the star at her time %.1f, the same moment as the flash reaches the top: one crossing, as said" % s[0])
print("3. A small clock: many ticks instead of one")
for n in (1, 1000, 10**6):
    step = T/n; up = h/n; print("   %7d crossings: slants add up to %.6f, heights to %.6f, ship %.6f; each triangle has the same shape: height / slant %.3f" % (n, n*hypot(step*V, up), n*up, n*step*V, up/hypot(step*V, up)))
print("4. Two equal upright poles passing: suppose motion changed heights by a factor f.")
print("   Ben finds hers f times his, she finds his f times hers. Their tips meet at one place, so both are true at once:")
print("   f x f = 1, so f = 1. Neither shorter nor longer. (Along the motion the two ends are compared at two places, and")
print("   the twins disagree about what is 'at the same time', so there is no such conflict.)")
print("5. Drawn to scale? (640-pixel-wide frame) base 187 to 344, height 141 to 260, mirrors 43 wide on the ship, 26 for Ben")
px = (344-187)/4; print("   height %.2f light-years, slant %.2f, mirror squeezed to %.2f (should be %.2f)" % ((260-141)/px, hypot(157, 119)/px, 26/43, 1/g))
