# The Equivalence Principle: sources and accuracy notes

Every number below is recomputed by `source/verify.py`; its output is at the end of this note.

## The idea
Bodies of any material fall alike, so inside a small closed room a steady acceleration cannot be told from gravity, and free fall cannot be told from no gravity. Einstein extended this from falling objects to all of physics, including light and clocks.
- Schucking and Surowitz, "Einstein's Apple: His First Principle of Equivalence": https://arxiv.org/abs/gr-qc/0703149

## Scene by scene

**Balloon in the car.** The car speeds up at 3.5 m/s². In the car, the effective gravity is g − a: it points down and backward by atan(a/g) = 19.6°. The charm lines up with it. The air's pressure rises along it, so buoyancy pushes the balloon the opposite way: up and forward by the same 19.6°. The motion on screen is integrated from the forces (buoyancy, weight, string, air drag, and the air the balloon has to push aside).
- Demonstration described at https://physicsqanda.sites.amherst.edu/Helans.htm

**Same car on a hill.** The hill is inclined by exactly 19.6°. One honest difference: in the accelerating car everything also weighs about 6% more than on the hill (√(g²+a²)/g = 1.062). That is why the narration says "you'd have a hard time saying", not "you could never tell".

**Flight simulator.** Tilting the cabin to stand in for a sustained push is standard practice, called tilt coordination. Real simulators tilt slowly, and often by less than the full angle.
- Groen and colleagues, take-off run study, 2002: https://publications.tno.nl/publication/34640785/FBXeyK/groen-2002-spatial.pdf

**Falling lift.** Air resistance and the lift's own braking are left out. The flame is an illustration based on experiments: candle flames in weightlessness turn blue, small and dome-shaped. The change is shown faster than on the Space Shuttle, where it took about 8 to 10 seconds.
- NASA candle flame experiments, Shuttle and Mir: https://ntrs.nasa.gov/citations/20000005087

**Space station.** At 420 km, gravity is (6371/6791)² = 88% of its value on the ground. The Earth and orbit are drawn to scale; the station is enlarged.

**The titanium and platinum test.** MICROSCOPE, a French-led satellite (2016 to 2018), compared a titanium alloy cylinder with a platinum alloy one. Relative difference in fall: (−1.5 ± 2.3 statistical ± 1.5 systematic) × 10⁻¹⁵, consistent with zero. "Within about a centimetre" is what that limit allows for a real fall. If two metals were released together at the Earth's distance and fell straight to the Sun, the trip would take 64.6 days and they would arrive at 616 km/s. The Sun's pull grows about 46,000 times on the way, so a tiny head start grows too. At two standard deviations (5.5 × 10⁻¹⁵) the gap at the Sun's surface is 9.5 mm; at 7 × 10⁻¹⁵ it is 12 mm. An exact formula and a step-by-step calculation agree (`source/fall.py`). The first cut of this film said a millimetre, which wrongly treated the pull as constant. The race to the Sun is a picture of the precision, not the experiment.
- Touboul et al., Physical Review Letters 129, 121102 (2022): https://arxiv.org/abs/2209.15487
- Mission and test masses: https://arxiv.org/abs/2209.15488

**Light bends.** While light crosses a 3 m room, the drop is ½g(3 m/c)² = 4.9 × 10⁻¹⁶ m, about 0.3 of a proton's width. The bend on screen is exaggerated and labelled. The rocket argument alone gives half of the bending measured near the Sun. The other half comes from curved space, and the full value is 1.75 arcseconds. The film says only that gravity bends light and that it is measurable at the Sun.

**Clocks.** The flashes are traced exactly in special relativity for a rigidly accelerating rocket, with the effect exaggerated (gh/c² = 0.25) and labelled. The measured case is Pound and Rebka at Harvard, 1960: 22.5 m, a one-way shift of 2.5 × 10⁻¹⁵. Head versus feet for a standing adult: about 2 × 10⁻¹⁶.
- https://www.physics.harvard.edu/sites/projects.iq.harvard.edu/files/physics/files/2021-pound-rebka.pdf

**The catch.** In a room about 1,900 km wide, two apples fall toward the Earth's centre, so their paths converge. This is computed from true radial fall; the apples are enlarged. It is the reason the principle is exact only in a small room for a short time.

## Checked output
```
car: a=3.5 m/s^2 leans charm and balloon 19.64 deg; same as a 36% hill; total weight in the car 1.062 g, on the hill 1 g (6% apart)
  force on balloon beyond its string points 19.64 deg FORWARD of vertical, 10.7 g-force of lift
  balloon lean (deg, forward) at 0.4,0.8,1.0,2,4,12 s: [ 4.3 19.  24.1 17.3 19.  19.6]
station at 400 km: gravity 88.5% of ground
station at 420 km: gravity 88.0% of ground
MICROSCOPE: eta=-1.5e-15+-2.75e-15
fall to the Sun: 64.6 days, arrives at 616 km/s
  eta=2.75e-15: gap 4.7 mm (exact), 4.7 mm (step by step)
  eta=5.5e-15: gap 9.5 mm (exact), 9.5 mm (step by step)
  eta=7e-15: gap 12.0 mm (exact), 12.0 mm (step by step)
light across 3 m room: drop 4.91e-16 m; proton diameter 1.68e-15 m; ratio 0.29
Sun-grazing bend 1.75 arcsec (half of it, 0.88, from this argument alone)
22.5 m tower: one-way g h/c^2 = 2.46e-15; up-down difference 4.91e-15
head vs feet, 1.7 m: 1.86e-16 = 468 ns over 80 years
film clocks: exact accelerating-frame ratio 1/(1+gh/c^2) = 0.8
  ray-traced arrival spacing / sent spacing: [0.8 0.8 0.8 0.8 0.8 0.8 0.8 0.8]
tide: apples 1/r convergence: separation shrinks to 0.73 ; box width 1911.3 km
```
