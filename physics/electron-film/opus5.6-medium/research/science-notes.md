# You are an electron: science note

31 December 2026

The atom, double-slit and two-electron images are computed from the
Schrödinger equation, and the X-ray collision from exact kinematics. The
first-person fall toward the proton and the four items listed below are
illustration.

## Claims and how each was checked

| Time | Claim or image                                                                         | Basis                                                                    | Check                                                                                                                                                                                            |
|------|----------------------------------------------------------------------------------------|--------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 0:36 | Green light is about 5,000 times wider than an atom; a marble-sized atom makes it 50 m | 532 nm ÷ hydrogen diameter of 2 Bohr radii (0.1058 nm)                   | Ratio 5,027; a 1 cm marble gives 50 m                                                                                                                                                            |
| 0:52 | One X-ray photon knocks the electron out of its atom                                   | Compton scattering of 0.100 nm light through 90°                         | Shift 0.00243 nm, recoil 294 eV at 44.3°, against 13.6 eV binding. The outgoing cloud uses the exact momentum spread of the ground state                                                         |
| 1:17 | A squeezed wave pushes back; the atom settles at one size                              | Energy of a 1s-shaped wave of size R: E = 1/(2R²) − 1/R (atomic units)   | Minimum at R = 1 Bohr radius, −13.6 eV, the exact ground state                                                                                                                                   |
| 1:24 | The proton is in every direction at once                                               | 1,400 viewpoints drawn from the exact 1s probability                     | Radial law r²e^(−2r), sampled exactly                                                                                                                                                            |
| 1:31 | A cloud, with nothing going around                                                     | Exact 1s state: zero angular momentum and zero probability current       | Analytic                                                                                                                                                                                         |
| 1:42 | Only certain shapes                                                                    | Exact 1s, 2p, 3d and 4f hydrogen states                                  | Analytic formulas, normalization integrated numerically                                                                                                                                          |
| 1:47 | Red and green pass; 121.6 nm ultraviolet is absorbed                                   | Ground-state hydrogen has no transition in visible light                 | [NIST](https://physics.nist.gov/PhysRefData/Handbook/Tables/hydrogentable1.htm) lists Lyman-alpha at 1215 Å                                                                                      |
| 1:57 | It sloshes between two shapes                                                          | Exact 1s + 2p superposition under resonant light                         | Beat frequency 2.47 × 10¹⁵ Hz, slowed about 3 × 10¹⁵ times                                                                                                                                       |
| 2:04 | Light returns a billionth of a second or two later                                     | 2p lifetime, 1.6 ns                                                      | Standard value; not re-derived here                                                                                                                                                              |
| 2:17 | Goes through both openings, lands as a dot, draws stripes                              | Time-dependent Schrödinger equation solved in 2D                         | Fringe pattern changes by 0.2% when the time step or grid is refined                                                                                                                             |
| 2:51 | Checking the opening erases the stripes                                                | Sum of the two single-opening patterns                                   | Center drops to exactly half the two-opening peak, as theory requires                                                                                                                            |
| 3:09 | Your twin’s cloud has a hole where you are                                             | Antisymmetric two-electron wave, same spin, one electron held at the dot | Zero at the dot by construction, for any distance                                                                                                                                                |
| 3:12 | Pushing the atoms together costs energy                                                | Two-electron energy, all correlation included                            | −0.8965 hartree at 2 Bohr radii, against −0.8971 published by [Kołos and Wolniewicz](https://home.uni-leipzig.de/pwm/teaching/ep5_ws1213/literature/Kolos_Wolniewicz_1965_hydrogen_molecule.pdf) |
| 3:44 | About 2 × 10²⁸ electrons in you                                                        | 70 kg × about 0.55 electrons per nucleon                                 | 2.3 × 10²⁸                                                                                                                                                                                       |

## What is illustration

- **Sight itself.** An electron has no eyes. The film says so on screen
  at 0:31, and again that color is a translation once the zoom passes
  the wavelength of light.

- **The skin zoom.** Ridge spacing is 0.5 mm, within the measured [458 ±
  71 µm](https://pmc.ncbi.nlm.nih.gov/articles/PMC4614458). The texture
  between the cells and the atoms is schematic.

- **Light packets.** Their lengths are in true proportion to each other,
  but not to the hydrogen atom, except for the X-ray, which is.

- **The Sun’s surface and the line widths** in its spectrum.

## Where the wording simplifies

- “You are spread out until something asks” is the standard textbook
  reading of quantum mechanics. Other interpretations predict the same
  results and describe them differently.

- “To see is to be hit” covers absorption and scattering of light.
  Subtler, indirect measurements exist.

- “No two in the same state” includes spin. Two electrons with opposite
  spins can share one shape, so the hole and the energy curve are shown
  for equal spins.

- A finger stops because of this exclusion effect together with ordinary
  electric forces. The energy curve contains both. Real skin on glass is
  messier than two hydrogen atoms.

- The slowdown to the hydrogen ground state leaves out the light emitted
  on the way.

- The double slit is scaled down. Its slits are 1.8 wavelengths wide and
  6.6 wavelengths apart, far tighter than in the laboratory.

## Experiments behind the story

- **One electron at a time.** [Bach and colleagues,
  2013](https://arxiv.org/pdf/1210.6243) sent 600 eV electrons through
  two 50 nm slits at about one per second and recorded the pattern
  building up to 6,235 electrons. [Tonomura and colleagues,
  1989](https://stovneng.folk.ntnu.no/TFY4215_2022/artikler/tonomura_1989.pdf)
  showed the buildup earlier.

- **Checking the path.** [Buks and
  colleagues](https://arxiv.org/abs/quant-ph/9709022) weakened electron
  interference with a nearby which-path detector.

- **X-rays ejecting electrons.** [Kircher and colleagues,
  2020](https://www.nature.com/articles/s41567-020-0880-2) tracked the
  electron, ion and photon from Compton scattering on helium.

- **Exclusion and touch.** Pauli repulsion is what gives [atomic force
  microscopes](https://www.nature.com/articles/nnano.2009.283) their
  atomic resolution. Dyson and Lenard proved in 1967 that bulk matter
  needs the exclusion principle to be stable
  ([review](https://arxiv.org/pdf/quant-ph/0403199)).
