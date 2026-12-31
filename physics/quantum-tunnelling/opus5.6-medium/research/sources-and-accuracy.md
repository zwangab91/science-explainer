# Quantum Tunnelling: sources, derivations and simplifications

Every wave in the film is a numerical solution of the Schrödinger equation, not an animation drawn by hand. The code is in `source/phys/`.

## What the narration claims, and the check behind it

| Claim | Check |
|---|---|
| Pushing two protons together would take billions of degrees | The Coulomb energy at contact is 0.60 to 0.86 MeV (separation 2.4 to 1.7 fm). A mean thermal energy that high needs 4.6 to 6.6 billion K. The bar chart uses 5 billion. |
| The Sun's core is at about 15 million degrees | Calculated with 15.5 million K |
| Turned back more than a hundred proton widths apart | At the pp Gamow-peak energy, 6.0 keV, the classical turning point is 239 fm, or 142 proton diameters (0.84 fm radius). A pair with average energy (2.0 keV) stops farther out, at 719 fm. |
| By the old rules, not one pair in the Sun would touch | The Maxwell-Boltzmann chance of a pair having the needed energy is about 10^-190 or smaller. The Sun holds about 10^57 protons. |
| About ten in a hundred get through the film's wall | Time-dependent solution (split-step, 2,048 and 4,096 points): 10.0% transmitted, total probability conserved to 1 part in 10^11. Only 3 in a million of the packet's components have enough energy to clear the wall. |
| One in ten, one in a hundred, one in a thousand | Packet-averaged exact transmission. The wall is 1.26, 2.13 and 3.02 units thick, so nearly equal steps in thickness each divide the odds by ten. |
| Tennis ball: more zeros than atoms in your body | 58 g ball, 10 cm wall, 3 J short of the top: about 5 x 10^32 zeros. A body has about 7 x 10^27 atoms. |
| Two fast protons get through roughly once in ten thousand tries | Gamow factor exp(-2 pi eta) at 6.0 keV = 1.2 x 10^-4. At average energy it is 1.5 x 10^-7, which is why the narration says "fast". |
| A typical proton in the core waits billions of years | From S11(0) = 4.09 x 10^-25 MeV b, integrated over the thermal distribution: 3 to 7 billion years for core densities of 100 to 150 g/cm3 and hydrogen fractions of 0.34 to 0.70 |
| More than 10^38 fusions a second | Solar luminosity divided by 26.7 MeV per helium nucleus gives 0.9 x 10^38 helium nuclei a second, and most need two proton-proton fusions |
| An alpha particle in uranium hits the wall about a billion trillion times a second | Speed at 4.27 MeV divided by the nuclear diameter: 7 to 8 x 10^20 per second |
| ...for billions of years | WKB estimate for uranium-238: 0.2 to 4.6 billion years for reasonable radii. The measured half-life is 4.5 billion. |
| Flash memory wall is a few dozen atoms thick, and voltage thins it | Oxide of about 8 to 10 nm, field above 10 MV/cm, Fowler-Nordheim tunnelling. The film draws 7 nm, a 3.2 eV barrier and a 7 V drop. |

## A trap the film avoids
Many explainers say tunnelling alone makes the Sun burn slowly. It does not. Even after two protons tunnel together, the weak interaction must turn one into a neutron while they are in contact, and that is the slowest step. The film says so.

## Simplifications
- The height of the blue surface is the real part of the wave. The faint white line inside the wall is its magnitude.
- The proton and uranium "volcanoes" are solved with a compressed barrier so the leak is visible. True scale would show nothing. In the proton shot about 5% gets in on screen; the real figure is the one in the narration.
- In the volcano shots the surface height follows the radial wave, rescaled near the centre so it stays readable.
- The hundred detections are one random run drawn from the computed probabilities. I picked a run that lands on exactly ten; other runs vary by a few either way.
- Transmitted particles keep the energy they arrived with. Faster parts of the packet leak slightly more, so the transmitted packet's average wavenumber is 1% higher.
- Nuclei are drawn as clusters of balls, and the alpha particle as a ready-made clump. Both are standard pictures, not photographs.
- The voltage-tilted wall is an energy diagram, not the shape of the chip. Charge from stored electrons is left out. Newer flash often uses a layered wall.

## Sources
- Acharya et al., "Solar fusion III" (2024): pp S-factor, Gamow peak of about 6 keV, role of the weak interaction. https://arxiv.org/abs/2405.06470
- Gurney and Condon, "Wave Mechanics and Radioactive Disintegration", Nature 122, 439 (1928). Bibliographic citation; I did not read the full paper.
- Gamow, "Zur Quantentheorie des Atomkernes", Z. Phys. 51, 204 (1928). Bibliographic citation; I did not read the full paper.
- Alpha decay overview, including the 1928 history: https://en.wikipedia.org/wiki/Alpha_decay
- Alpha tunnelling worked example: https://hyperphysics.gsu.edu/hbase/Nuclear/alptun.html
- Flash memory thesis, Hiroshima University (oxide thickness, field, retention): https://ir.lib.hiroshima-u.ac.jp/35129/files/9225
- 3D NAND review (tunnelling as the programming mechanism): https://www.mdpi.com/2079-9292/10/24/3156
- Uranium-238 decay energy (4.27 MeV) and half-life, the proton radius, the solar luminosity and the 26.7 MeV yield are standard reference values that I did not look up again.
