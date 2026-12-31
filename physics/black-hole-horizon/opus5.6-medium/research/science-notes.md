# Falling into a black hole: science note

31 December 2026

Every view of the black hole in the film is traced ray by ray through
the exact Schwarzschild solution of general relativity, for an observer
who fell from rest far away. This note lists what each claim rests on,
how the pictures were checked, and what was simplified.

## What the film claims, and why it holds

| Time | Claim in the film                                               | Basis                                                                                                                                                                             |
|------|-----------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 0:09 | Nothing visible marks the moment you cross                      | [Riazuelo](https://arxiv.org/pdf/1511.06025), section VIII: “no visual hint allows to decide easily whether or not the observer has crossed the horizon”                          |
| 0:35 | A 10-sun hole tears you apart long before its edge              | Head-to-feet stretch over 2 m passes 10 g about 3,800 km out. The edge is 30 km from the center                                                                                   |
| 0:46 | A 4-million-sun hole does not                                   | The same stretch at its edge is 0.0001 g. Mass from [GRAVITY](https://www.aanda.org/articles/aa/full_html/2023/09/aa47416-23/aa47416-23.html): 4.297 ± 0.012 million suns         |
| 1:08 | The arch is gas behind the hole                                 | Follows from the traced light paths. The curve in the diagram is a computed path, not a sketch                                                                                    |
| 1:42 | Blinks arrive 2 s, 10 s, then a minute apart, then stop         | Arrival times computed for a light blinking once a second. The final gap is 57 to 62 s, depending on how the last blink lines up with the crossing                                |
| 2:05 | Space flows in like a river and reaches light speed at the edge | [Hamilton and Lisle](https://arxiv.org/abs/gr-qc/0411060). This is an exact way to write the solution, though the flowing background itself cannot be observed                    |
| 3:04 | 28 seconds from edge to center                                  | 4GM/3c³ for a fall from rest far away. This is 28.2 s for 4.3 million suns                                                                                                        |
| 3:24 | The sky squeezes into a bright ring                             | [Riazuelo](https://arxiv.org/pdf/1511.06025): “a very thin but also very bright ring of light”. [Hamilton and Polhemus](https://arxiv.org/pdf/1012.4043) find the same flattening |
| 3:35 | Only the last tenth of a second would hurt                      | The stretch over 2 m passes 10 g with 0.095 s left, for any mass. The 10 g threshold is our choice                                                                                |

## How the pictures were checked

A second program, using different coordinates and a different
integration method, traced 560 random light rays for observers from 45
GM/c² out down to 0.15 GM/c². It shares none of the film code’s
equations.

| Quantity                            | Largest disagreement                                                                   |
|-------------------------------------|----------------------------------------------------------------------------------------|
| Whether a ray shows sky or darkness | None in 560 rays                                                                       |
| Color shift of the sky              | 2 parts in a trillion                                                                  |
| Direction on the sky                | 0.001° for typical rays, 0.3° for one ray grazing the dark edge                        |
| Where a ray meets the gas           | 0.009%                                                                                 |
| Color shift of the gas              | 0.003%                                                                                 |
| Light travel time from the gas      | Usually under 0.1 GM/c³, at worst 1.2 GM/c³. This only shifts the gas texture slightly |

The size of the dark region also matches Riazuelo’s equation 61 to
0.001° at six distances. It spans 84.2° at the edge and approaches 180°
at the center.

## What is simplified

- **No spin.** Real black holes rotate, and the interior of a spinning
  one differs. The 28 seconds is for a non-spinning hole.

- **The gas disc is added for visibility.** The real gas around our
  galaxy’s black hole is a faint, hot, [puffed-up
  flow](https://arxiv.org/pdf/astro-ph/0304099), not a thin glowing
  disc. The film’s disc has the standard thin-disc temperature profile
  (Page and Thorne 1974), but its temperature, texture and transparency
  are chosen by eye.

- **The sky is Earth’s.** Star positions, brightness and colors come
  from the [HYG catalogue](https://github.com/astronexus/HYG-Database).
  The Milky Way glow is a photograph-based map treated as one color
  temperature, 5,200 K.

- **Exposure changes.** The camera brightens about 15 times when you
  look back, because that light is dimmed and reddened. Star brightness
  differences are compressed.

- **Some time is compressed.** The approach and the friend’s view are
  time-lapse, and labelled so. The opening and the final fall run in
  real time.

- **No radiation danger.** Near the end, blueshifted light would itself
  be lethal. The film ignores this.

- **The center is unknown.** Relativity predicts its own breakdown
  there, and the film says so.

## Sources

- A. Riazuelo, [Seeing relativity I](https://arxiv.org/pdf/1511.06025),
  2018

- A. Hamilton and J. Lisle, [The river model of black
  holes](https://arxiv.org/abs/gr-qc/0411060), American Journal of
  Physics 76, 2008

- A. Hamilton and G. Polhemus, [Seeing deep inside a black
  hole](https://arxiv.org/pdf/1012.4043), 2010

- GRAVITY Collaboration, [Astronomy &
  Astrophysics](https://www.aanda.org/articles/aa/full_html/2023/09/aa47416-23/aa47416-23.html),
  2023

- D. Page and K. Thorne, Astrophysical Journal 191, 1974, and J.-P.
  Luminet, [Astronomy & Astrophysics 75,
  1979](https://ui.adsabs.harvard.edu/abs/1979A&A....75..228L/abstract).
  These two were cited from memory for the disc formula. We re-derived
  the formula numerically rather than checking it against the papers
