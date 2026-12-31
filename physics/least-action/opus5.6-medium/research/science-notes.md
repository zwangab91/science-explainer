# Least action film: sources and derivations

What the film shows, how each number was worked out, and what was
simplified. Every curve and number on screen is computed by one script,
phys.py, kept with the film’s source.

## Light in the pond

- Setup: firefly 1 m above the water, fish 1.25 m below, 3 m apart
  sideways, water’s refractive index 1.333.

- Minimizing travel time over the crossing point gives 14.57 ns. The
  straight line takes 14.82 ns. At the fastest crossing, the ratio of
  the sines of the two angles is 1.333000, which is Snell’s law.

- The arrows turn once per wavelength of travel. The film stretches the
  wavelength to 24 cm so the turning is visible, and says so on screen.
  Real green light turns about 1.8 million times a meter.

- The tip-to-tail spiral is the actual sum of 51 arrows, all given equal
  length. As a check, a finer sum (6 cm wavelength) matches the standard
  stationary phase formula: size 0.3306 in both, angle 44.9 against 45
  degrees.

## Lifeguard

- Runs at 5 m/s, swims at 2 m/s. Best route 12.4 s, straight line 14.0
  s, too far along the sand 12.9 s. The best route obeys the same sine
  law, with a ratio of 2.5.

## Ball

- 150 g ball, 6 m throw, 1.2 s in the air, no air resistance. Action is
  motion energy minus height energy, added up over the flight.

- Real arc 1.21 J s. Straight across 2.25 J s. Twice as high 2.25 J s.
  None of 2,000 random wiggled paths beat the real one.

- For uniform gravity the true path is always a real minimum (Gray and
  Taylor), so “lowest score of all” is exact here.

- A sideways bulge of 3.3 × 10⁻¹⁷ m changes the action by half of
  Planck’s constant, which reverses the arrow. A proton is about 1.7 ×
  10⁻¹⁵ m across, roughly 50 times wider. In the zoom at 3:07, the scale
  bar is drawn at the true length of the power of ten beside it. In the
  first cut the bar had a fixed length and could be wrong by up to about
  three times. This was corrected on 31 December after an independent
  fact-check.

## Mirror and CD

- The mirror’s end section adds up to almost nothing when whole (0.04).
  With the wrong-way strips removed it adds up to 0.21, against 0.46 for
  the middle. The mirror’s wavelength is stretched to 10 cm.

- The CD’s colors come from the grating equation at each pixel, with a
  track spacing of 1.6 micrometers and three lamps.

## Simplifications

- The arrows are drawn with equal length, and only one-bend routes are
  added. Wiggly routes are shown but not summed.

- The single-particle hits are simulated from standard fringe patterns,
  not measured data. The molecule experiment used a more elaborate
  interferometer than a simple pair of slits.

- Whether nature literally takes every path is a matter of
  interpretation. The film says every path counts, which is what the
  calculation requires.

- “Least” is traditional. The rule only needs the action to be level.
  For a true path it is a minimum or a saddle point, never a maximum
  (Gray and Taylor).

- “Nearly every law” means the fundamental ones: mechanics, light and
  electromagnetism, quantum theory and general relativity. Friction and
  heat flow do not fit the simple form.

## Sources

- [Feynman Lectures, volume II, chapter
  19](https://gwern.net/docs/www/www.feynmanlectures.caltech.edu/b98f736934937e084c0bc6c08749a23d838574e0.html):
  the ball’s trade-off, the flat bottom, and paths cancelling.

- [Feynman, Space-Time Approach to Non-Relativistic Quantum Mechanics,
  1948](https://authors.library.caltech.edu/records/9h858-5hv71). Listed
  from its record; not reread in full.

- [Dirac and the Path Integral](https://arxiv.org/pdf/2003.12683), on
  Dirac’s 1933 paper. Found by search; not read in full.

- [Gray and Taylor, When action is not least,
  2007](https://www.eftaylor.com/pub/Gray&TaylorAJP.pdf).

- [Grangier, Roger and Aspect,
  1986](https://courses.physics.illinois.edu/phys513/sp2019/reading/week1/GrangierSinglePhoton1986.pdf):
  interference with single photons. Found by search; not read in full.

- [Fein and others, Quantum superposition of molecules beyond 25 kDa,
  2019](https://ui.adsabs.harvard.edu/abs/2019NatPh..15.1242F): the
  molecules of about 2,000 atoms.

- Feynman’s book QED: The Strange Theory of Light and Matter is the
  origin of the stopwatch arrows and the scraped mirror. Used from
  general knowledge, not checked against the text.
