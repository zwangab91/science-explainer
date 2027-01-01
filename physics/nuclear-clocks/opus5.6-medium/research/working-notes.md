# Working notes for "Nuclear Clocks"

What the film-maker noted for later films: the story, reusable code, and traps in the physics and the pictures.

- Made 2026-12-31 (4:31, 1080p24, free cloud pipeline), labels corrected 2027-01-01.
- Story: a crystal thinner than a match; pendulum (heat slows it); light and picky atoms = atomic clock; electrons outside are exposed; stadium and pea; nuclear step is a 629 m tower, but thorium-229 has one 18 cm stair; 26 years to find one second; crystal glows on after the laser stops; not nuclear power; check below, check above, nudge; Vienna, Beijing, then Hefei; not the best clock yet; crystal spots; why bother: solid, and two kilometer towers that differ by a step.
- How settled: Vienna (arXiv 2606.04997) and Beijing (2606.08870) are peer reviewed (Nature, October 2026); Hefei (2610.10056) in Phys. Rev. Lett. 137, 233401 (30 November 2026); the first cut wrongly called it a preprint. The sensitivity 5,900 has a 40 % error. Strain as the cause of the spot shifts is only a conjecture.
- Traps: say "tabletop laser", because an X-ray laser has reached scandium-45. Vienna's 1e-14 in a day is steadiness; different days agree only to 5e-13. Beijing's 5e-13 at one second is an in-loop estimate. Best atomic clocks: two lutetium clocks agree to 5.7e-19 (Nature, September 2026), estimated error 1.2e-19; check for newer records and publications on the day of finishing.
- Code traps: `fill()` is opaque unless its alpha is 0, and hides whatever was drawn before it. A noise pattern using atan2 leaves a seam: use the unit vector and log radius.
- Reusable: sets.py (path-traced crystal beside a match, pendulum clock case, laser table with glowing crystal, 229-ball nucleus), film.py (endless zoom into an atom, stadium to pea zoom, true-scale frequency zoom, dotted globe from Natural Earth, log bars for clock accuracy), phys.py (feedback loop with photon noise).
