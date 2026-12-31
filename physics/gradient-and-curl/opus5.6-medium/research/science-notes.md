# Gradient and curl film: derivations, checks and sources

Every physical claim in the film is listed here with a short derivation,
a numerical check, and a source. The numerical checks are independent of
the animation code, except where noted.

## 1. The gradient points the steepest way up

For a height f(x, y), the slope in the direction of a unit vector u is
∇f · u = \|∇f\| cos θ. It is largest when u points along ∇f, and its
value there is \|∇f\|. So one arrow gives both the steepest direction
and the steepness.

**Check.** At 200 random points on a test hill, the slope was measured
in 3,600 directions. The steepest direction matched the gradient to
within 0.05°, which is half the angular step. The steepest slope matched
\|∇f\| to 4 × 10⁻⁷.

**In the film.** Within a shot, all the field arrows share one scale, so
their lengths are proportional to the slope. The large arrow beside the
walking figure is also proportional to slope, but on its own bigger
scale. They follow the hill smoothed over about 0.3 units, roughly the
height of the walking figure, so small rocks don’t make them jitter.

## 2. A gradient never curls

Along any path, the gradient adds up to the height difference between
the ends. On a closed loop the ends are the same point, so the total is
zero. By Stokes’ theorem, zero around every small loop means zero curl
everywhere.

The reverse is the film’s last line: if the curl is not zero, the arrows
cannot be the slope of any hill.

**Check.** Over 200 random closed loops, the largest net climb was 1 ×
10⁻⁷, and the largest curl of the gradient was 2 × 10⁻⁷. Both are
numerical rounding.

**Source.** [Feynman Lectures, Vol. II, Ch.
3](https://www.feynmanlectures.caltech.edu/II_03.html): the integral of
a gradient “around any closed loop must be zero”, and “any vector field
whose curl is zero is equal to the gradient of some scalar function”.

## 3. A paddle wheel measures curl

A small wheel turns at half the curl of the flow it sits in. The film
uses an idealised river with speed u = U(1 − y²/w²): fastest in the
middle, zero at the banks. Its curl is 2Uy/w², which is zero in the
middle and grows toward the bank.

**Check.** The torque on a six-blade wheel was summed along each blade
and averaged over a turn, to find the spin at which it balances. U =
4.5, w = 3, wheel radius 0.55.

| Distance from the middle | Half the curl | Wheel spin, drag proportional to speed | Wheel spin, drag proportional to speed squared (pinned axle) |
|--------------------------|---------------|----------------------------------------|--------------------------------------------------------------|
| 0                        | 0             | 0                                      | 0                                                            |
| 1.5                      | 0.750         | 0.750                                  | 0.994                                                        |
| 2.0                      | 1.000         | 1.000                                  | 1.316                                                        |
| 2.4                      | 1.200         | 1.200                                  | 1.548                                                        |

The factor of one half is exact for gentle, linear drag. With quadratic
drag on a pinned wheel the spin is about 30% higher, but it is still
zero in the middle and still grows toward the bank.

**In the film.** The wheel turns at half the curl, at true speed
relative to the water. The axle arrow follows the right-hand rule, and
its length is proportional to the spin.

**Sources.** [MIT 18.02 notes,
V4](https://math.mit.edu/~jorloff/suppnotes/suppnotes02/v4.pdf): “the
curl at a point represents twice the angular velocity of a small paddle
wheel at that point”. [Vorticity,
Wikipedia](https://en.wikipedia.org/wiki/Vorticity) covers straight flow
with non-zero vorticity.

## 4. An ideal whirlpool carries a wheel round without turning it

An ideal whirlpool has speed v = k/r. A blade pointing along the flow is
swung one way at k/r², and a blade pointing at the centre is swung the
other way at k/r². The average is zero, so the wheel does not turn.

**Check.** Carried round at 0.516 rad/s, the wheel itself turned at 3 ×
10⁻¹⁷ rad/s with linear drag and −0.004 rad/s with quadratic drag.

**Limits.** This holds outside the core. The core of a whirlpool does
spin and does have curl. Friction makes real drains only approximately
ideal, which is why the narration says “ideal”.

**In the film.** The surface is a Rankine vortex: a dip falling off as
1/r² outside the core and a parabola inside. The depth is exaggerated.

**Source.** [Feynman Lectures, Vol. II, Ch.
40](https://www.feynmanlectures.caltech.edu/II_40.html) gives
circulation with zero curl, and the k/r² surface near a drain.

## 5. A spinning magnet makes a push that goes all the way round

Faraday’s law is ∮E · dr = −dΦ/dt, or ∇ × E = −∂B/∂t. A changing
magnetic field gives an electric field with curl, so it cannot be the
slope of anything.

The film’s magnet sits on the axis of the ring and turns about a
perpendicular axis. Treating it as a point dipole m, the flux is Φ = Φ₀
cos θ, so the voltage follows sin θ. It is greatest when the magnet lies
crosswise to the ring’s axis, which is the moment the film freezes.

**Check.** The field was computed from the dipole’s vector potential.
The voltage matched −dΦ/dt at six angles. At the frozen moment, the
field was the same at every point of the wire to 1 × 10⁻¹⁶.

**Limits.**

- At other angles the induced field varies along the wire. Charges in a
  uniform wire then rearrange until the net push is even, and that is
  what the arrows show.

- The voltage reverses twice per turn, so the current runs back and
  forth, and the charges really move only tiny distances. The film
  exaggerates this and says so on screen.

- The arrows show E, the push on a positive charge. The beads show
  conventional current and the golden marble a positive charge, so both
  follow E. Electrons are negative and drift the opposite way.

**Source.** [Richard Fitzpatrick, UT
Austin](https://farside.ph.utexas.edu/teaching/355/Surveyhtml/node99.html):
a non-zero voltage round a loop “immediately implies that E is not a
conservative field”.

## 6. Most of the world’s electricity is made this way

Coal, gas, nuclear, hydro and wind plants all turn generators. Solar
panels do not. [Ember’s Global Electricity Review
2026](https://ember-energy.org/latest-insights/global-electricity-review-2026/2025-in-review/)
puts wind and solar together at 17.3% of 2025 generation. Even if all of
that were solar, more than 80% would still come from other sources,
nearly all of them spinning generators.

## 7. The staircase

The loop is the impossible staircase of [Lionel and Roger Penrose
(1958)](https://en.wikipedia.org/wiki/Penrose_stairs). The film’s
version is a real 3D object with a gap. The step height, 3√2 tan(40°) /
18, is set so that the two ends line up from one viewing direction only.

## Corrections made during this review

- The arrows around the wire showed the push on electrons, opposite to
  E, without saying so. They now show E itself and are labelled.

- The wheels spun more than four times too fast for the flow shown.

- Some gradient arrows were capped or offset, so their lengths were not
  proportional to slope.

- The whirlpool surface did not follow the 1/r² shape.

- “Freeze any instant” became “Freeze the moment it pushes hardest”,
  because the push passes through zero twice per turn.

- The spin “is the curl” became “measures the curl”, because the curl is
  twice the spin rate.
