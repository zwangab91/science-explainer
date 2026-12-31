# Rutherford's Gold Foil: sources and accuracy notes

## Primary sources
- H. Geiger & E. Marsden, "On a Diffuse Reflection of the α-Particles", Proc. R. Soc. A 82, 495 (1909). About 1 in 8,000 α-particles reflected, measured with a **platinum** plate. Gold gave nearly the same count in their table (67 against 63 per minute). https://www.chemteam.info/Chem-History/GM-1909.html
- H. Geiger, "The Scattering of the α-Particles by Matter", Proc. R. Soc. A 83, 492 (1910). https://chemteam.info/Chem-History/Geiger-1910.html
- E. Rutherford, "The Scattering of α and β Particles by Matter and the Structure of the Atom", Phil. Mag. 21, 669 (1911). About 1 in 20,000 turned through an average of 90° in gold foil 0.00004 cm thick. https://web.chemteam.info/Chem-History/Rutherford-1911/Rutherford-1911.html
- H. Geiger & E. Marsden, "The Laws of Deflexion of α Particles through Large Angles", Phil. Mag. 25, 604 (1913). The 11 gold values plotted in the film (15° to 150°). These are relative numbers, which the authors corrected and put on a common scale, not raw tallies; over 100,000 flashes counted. https://www.desy.de/~hoffmann/Physik/GeigerMarsden-1913
- History (Marsden's assignment, the 1936 "15-inch shell" remark): https://www.publish.csiro.au/CH/fulltext/CH25070 and https://en.wikipedia.org/wiki/Gold_foil_experiment

## Calculated for the film (physics.py)
| Shown | Calculation |
|---|---|
| α speed, nearly 20,000 km/s | 7.687 MeV (radium C′): 19,224 km/s |
| Head-on closest approach to gold, D | 1.44 MeV·fm × 2 × 79 / 7.687 MeV = 29.6 fm |
| Soft atom bends the path about 0.01° at most | integrated path through a uniform ball of charge +79e, radius 144 pm: 0.012° (electrons left out) |
| Ball must shrink about 3,000 times | a ball turns a head-on particle back only if its radius is below 1.5 D = 44 fm; 144 pm / 44 fm = 3,243 |
| Foil about 1,700 layers | 0.4 µm / 0.2355 nm |
| 1 in 34 million per atom, 5,800 times narrower | 20,000 × 1,700; square root |
| Gold nucleus 20,000 times narrower than the atom | 144 pm / 6.98 fm = 20,600 |
| Marble in a stadium | 260 m / 20,600 = 12.6 mm |
| Mass outside the nucleus | 79 electrons = 0.022% |
| α is 7,300 times heavier than an electron | 4.0015 u / 0.00054858 u = 7,294 |
| Zeros scene | Gaussian pile-up with 0.87° mean angle: chance of over 90° is about 10^-3650 |

Particle paths in the squeeze scene are integrated numerically for each frame. Paths around the nucleus are exact Coulomb hyperbolas, with the nucleus drawn to scale once zoomed in. The ping-pong scene is an elastic collision simulation at the real mass ratio.

## Simplifications, and points a specialist may raise
- The often-quoted "100,000 times smaller" fits light atoms such as hydrogen. For gold the ratio is about 20,000, so the film uses that.
- 1 in 34 million follows Rutherford's rounded 1911 figure. The modern formula for 7.69 MeV gives about 1 in 60,000 for that foil, or 1 in 100 million per atom (10,000 times narrower). "Tens of millions" and "thousands of times" describe the 1911 inference. It measures how close a particle must come to be turned back, which is an upper limit on the size of the nucleus.
- The ratio of measured values to formula varies by up to about 24% around the average over a 4,000-fold range. The curve has one fitted scale factor.
- Rutherford's 1911 paper did not fix the sign of the central charge and did not use the word "nucleus"; that came in 1912. The film says he "came to call it" the nucleus.
- The "plum pudding" name is later shorthand. Thomson had the electrons moving in rings.
- Apparatus is simplified. The swinging microscope is closest to the 1913 set-up; the 1909 back-scatter test used a fixed tube source, a plate and a screen shielded by lead.
- Flash timing is sped up. Particles are drawn as glowing dots only to be visible.
- Electrons are drawn as points of light; in reality they are spread-out quantum clouds. The nucleus of 197 balls is the usual schematic picture.
- Quark scene: SLAC-MIT deep inelastic scattering, from 1967. Illustration, not to scale.
