# General relativity film: science note

Dec 31, 2026

This note covers every scientific claim in the film: where it comes
from, how it was derived or checked, and what the pictures exaggerate.
The numbers come from a script, verify.py, that starts from the
Schwarzschild metric (the exact solution for spacetime outside a round,
non-spinning mass).

## What the check changed

- **GPS.** The first draft said phone maps would soon be wrong without
  the relativity correction. That popular claim does not hold up as
  stated. The offset is almost the same for every satellite, so a
  receiver mostly absorbs it into its own clock error. The film now says
  only that the clocks are set slow before launch so that they keep time
  with clocks on the ground.

- **Falling.** “Curved time” became “warped time”. In a small region the
  effect is a tilt between clocks at different heights. True curvature
  appears when you compare regions, as in the scene that asks why the
  Earth does not blow up like a balloon.

- **1919 eclipse.** Invented background stars were replaced by the real
  star field around the Sun on 29 May 1919.

- **Light path past the Sun.** A hand-drawn curve was replaced by a
  computed light path.

- **Black hole.** The inner edge of the disk, its orbital speed and its
  brightness now follow the equations.

- **GPS view.** The Earth is now the size it would appear from a GPS
  orbit, about 28 degrees across.

## Claims, derivations and sources

| Claim in the film                                              | Derivation or check                                                                                                                                                                                                                        | Source                                                                                                                                                                         |
|----------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| A resting phone reads 9.8 upward, and a falling one reads zero | An accelerometer measures departure from free fall. Holding still at the Earth’s surface takes an outward acceleration of GM/r² ÷ √(1 − r_s/r) = 9.82 m/s² (spherical Earth). A freely falling object has none. Air resistance is ignored. | Computed                                                                                                                                                                       |
| The two rooms look the same from the inside                    | The equivalence principle. It holds for a small room over a short time: across 3 m the Earth’s pull differs by only 0.000009 m/s². Different materials fall alike to about 1 part in 10¹⁵.                                                 | [MICROSCOPE final result](https://arxiv.org/abs/2209.15487v1)                                                                                                                  |
| “The happiest thought of his life”                             | Einstein’s 1920 description of his 1907 idea                                                                                                                                                                                               | [Quotation page, LBL](https://aether.lbl.gov/www/classes/p10/gr/Thehappiestthoughtofmylife.html)                                                                               |
| The ground pushes up everywhere, yet the Earth keeps its size  | In the Schwarzschild metric, points at fixed radius all accelerate outward while the area of the sphere stays constant. Flat spacetime does not allow that.                                                                                | Computed                                                                                                                                                                       |
| Two planes flying straight north meet at the pole              | Meridians are great circles, the straightest lines on a sphere. Their separation shrinks as the cosine of latitude, which is what the animation uses.                                                                                      | Geometry                                                                                                                                                                       |
| Lower clocks tick slower, measured one foot apart              | Predicted rate change gΔh/c² = 3.6 × 10⁻¹⁷ for 33 cm. Measured: (4.1 ± 1.6) × 10⁻¹⁷.                                                                                                                                                       | [Chou et al. 2010, NIST](https://tf.nist.gov/general/pdf/2447.pdf)                                                                                                             |
| The falling apple goes straight on the bent map                | See the next section                                                                                                                                                                                                                       | [Riemannian manifolds dual to static spacetimes](https://arxiv.org/pdf/2004.10505)                                                                                             |
| Starlight bends past the Sun                                   | Integrating the exact light path at the Sun’s edge gives 1.751 arcseconds. In 1919: 1.98 ± 0.18 with one telescope and 1.60 ± 0.31 with the other. Modern radio measurements agree with the theory to about 0.02%.                         | [Max Planck Society](https://www.mpg.de/9244824/solar-eclipse-1919), [Will 2014](https://arxiv.org/pdf/1409.7871)                                                              |
| GPS clocks run fast by nearly 39 millionths of a second a day  | Height adds 45.8 and orbital speed removes 7.2, for a net 38.6 microseconds a day. The matching factory setting is 10.22999999543 MHz instead of 10.23 MHz.                                                                                | [Ashby, Living Reviews](https://pmc.ncbi.nlm.nih.gov/articles/PMC5253894), [GPS World on what the error would do](https://www.gpsworld.com/inside-the-box-gps-and-relativity/) |
| Not even light gets out of a black hole                        | Every light ray in the shot is traced through the Schwarzschild metric. The tracer captures rays inside 2.596 Schwarzschild radii, against the exact 2.598.                                                                                | Computed                                                                                                                                                                       |

## Why the bent map is right

The map is the film’s central picture, so it needed the strictest check.
For any unchanging gravitational field, the metric is dτ² = f dt² −
dl²/c². Here τ is an object’s own time, t is the time of a distant clock
and f depends on height. Rearranged, this reads dt² = (dτ² + dl²/c²)/f.

The second form is an ordinary surface, with own time across and height
up. Its straightest lines are exactly the paths of free fall. That is a
published result, and verify.py confirms it numerically in a strong
field, where the two methods agree to all eight decimals printed.

Near the ground f is smaller, so each tick covers more of the map. That
is the stretched bottom edge. A line of constant height then bends with
radius c²/g, which is 0.97 light-years on Earth. A straight line drawn
from the branch meets a floor 3 m lower after 0.78 seconds, the same as
Newton’s answer.

The film draws the map as a flat fan, which is the uniform-gravity
approximation. It is excellent over the height of a tree.

## The 1919 stars

[The original 1920 paper by Dyson, Eddington and
Davidson](https://archive.org/stream/philtrans06337895/06337895_djvu.txt)
is the reference here.

The Sun’s position on the day was computed with Astropy, and star
positions come from the HYG catalogue. The ringed stars are the seven
behind the main Sobral result. They were identified by position, and the
shifts computed for all seven match the “calculated” column in a scan of
the 1920 paper to within 0.07 arcseconds in each direction. Some digits
in that scan are garbled. The computed shift for κ² Tauri is 0.88
arcseconds, [the figure quoted from the original
analysis](http://www.newtonphysics.on.ca/einstein/appendix2.html).

## What is exaggerated or simplified

- The apple falls, the falling phone and the falling room are slowed
  down.

- The difference between the two clocks and the bend of the map are
  hugely enlarged, and both are labelled.

- The star shifts are enlarged 200 times, and labelled.

- The light path uses a far heavier Sun so that the bend is visible, and
  is labelled as not to scale.

- The blue grid around the Earth is an illustration, not a calculation,
  and the Earth and Moon are not to scale.

- The gas pattern in the black hole’s disk and its colours are artistic.
  The light paths, orbital speed, and brightness shift between the two
  sides are calculated.

- The black hole is assumed not to spin.

- The room apples float up slightly after release. That is a small nudge
  added for visibility.
