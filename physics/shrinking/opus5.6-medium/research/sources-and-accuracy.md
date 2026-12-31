# What If I Kept Shrinking? Sources and accuracy

## What is to scale
Every frame is drawn at a known width in metres, so the ladder, the scale bar and the objects agree. One rung is a factor of ten, starting from 10 cm. The dots for quarks (and for the nucleus while it is under a few pixels) are drawn larger than life so they can be seen. The film says so on screen at both places and on the end card. The electron haze is also dimmed near the nucleus so the dot shows up; the real cloud is densest there.

## Numbers in the narration (computed in source/physics.py)
| Said in the film | Value | Basis |
|---|---|---|
| Ridges about 0.5 mm apart | 0.48 mm in the model | typical adult fingerprint spacing |
| Surface cells flat, empty, dead | about 30 µm wide, 1 µm or less thick, no organelles | [corneocyte review](https://birmingham.elsevierpure.com/files/107333705/Review_Corneocytes_AE_Accepted_Version.pdf) |
| Visible light about half a micrometre | 0.4 to 0.7 µm; microscope blur about 0.25 µm | diffraction limit; the blur in the film is this size, capped once nothing is left to see |
| Two metres of DNA per cell | 2.1 m | 6.2 billion base pairs, 0.34 nm each |
| DNA on its protein spool | real atom positions | PDB 1KX5, Davey et al. (2002) |
| Electron cloud | calculated | sum of atomic densities, Clementi-Raimondi exponents; checked to give the right electron count |
| Nucleus over 99.9% of the mass | 99.97% for carbon-12 | electron and atomic masses |
| Nucleus tens of thousands of times narrower | 24,000 to 53,000 | carbon-12 charge radius 2.47 fm against covalent or van der Waals radius |
| Quark masses about 1% of the proton | 0.96% | PDG quark masses; [lattice QCD mass breakdown](https://arxiv.org/abs/1808.08677) |
| A quark one thousandth as wide as a proton would have been noticed | measured limit is about 1/2000 of the proton radius | [ZEUS 2016](https://arxiv.org/abs/1604.01280), 95% confidence |
| Planck length, 34 rungs down | 1.6 × 10⁻³⁵ m, rung 33.8 | CODATA constants |
| One particle with a full tank of gasoline | 2.0 billion joules, about 57 litres | ħc divided by the Planck length |
| Looking harder makes a black hole | a theoretical argument, not tested | [Hossenfelder review](https://link.springer.com/article/10.12942/lrr-2013-2) |

## Simplifications
- "About eighteen rungs" is rounded. ZEUS's direct size limit is rung 17.4. LHC collisions probe near rung 19, and [LHC searches](https://ccwww.kek.jp/pdg/2024/reviews/rpp2024-rev-searches-quark-lep-compositeness.pdf) for quark parts reach further, but only within particular models.
- "Three quarks" means the valence quarks. A proton also holds gluons and short-lived quark pairs, shown as the glowing field. The quarks' paths and the field's shape are illustrations.
- Nucleons are drawn as balls 0.84 fm in radius. Real ones have soft edges, and their arrangement in the nucleus is a quantum blur, not a fixed cluster.
- Colours below the light limit are invented, as the film says.
- Special microscopes can beat the 0.25 µm blur with visible light. "Ordinary seeing" is about looking directly.
- The shaft down through the skin, and the gaps opened in front of the camera inside the cell, are cutaways. Neighbouring spools are placed at random at about the real average density.
- Hydrogens are missing from the measured structure. They were added on the DNA's carbon atoms at standard distances.
- The black hole's bending of the background is calculated from general relativity for a non-spinning hole. At this scale nobody knows whether that picture holds.
