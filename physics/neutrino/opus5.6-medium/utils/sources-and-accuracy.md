# What If You Were a Neutrino? Sources and accuracy

Every number below was calculated in `src/phys/physics.py` from published inputs. As a check, the same code predicts the rates the Borexino detector should see: 136 events a day per 100 tons for the Sun's main (pp) neutrinos, measured 134 ± 10, and 49.1 for beryllium-7, measured 48.3 ± 1.1.

| Said in the film | How it was obtained |
|---|---|
| About 60 billion a second through a thumb tip | Total solar flux 6.5 × 10^10 per cm² per second (standard solar model B16-GS98), over 1 cm² facing the Sun |
| Two seconds out of the Sun; eight minutes to Earth | Radius and distance divided by the speed of light: 2.32 s, 8 min 19 s |
| The light's energy takes about 30 million years to get out | The energy leaks out over the Sun's Kelvin-Helmholtz time, about 3 × 10^7 years (Stix 2003); a separate estimate gives 2.6 × 10^7 (arXiv:1906.01932). It is slow because nearly all of that energy is stored as heat in the gas, not as light. The familiar 170,000 years (Mitalas and Sills 1992, 0.9 mm average steps) is for the zigzag path of light alone |
| Under a thousandth of a second on your own clock | Mass below 0.45 eV (KATRIN 2025) and the average pp energy of 0.27 MeV give at most 0.85 thousandths of a second. The true value is probably far smaller |
| An electron stops in under a millimeter | Total path of about 0.25 mm in rock at the same energy. On-screen tracks come from a scattering simulation (average depth 0.14 mm) |
| Weak force range hundreds of times smaller than a proton | About 0.0025 fm (set by the W particle's mass) against a proton 1.68 fm wide: 685 times. The dot on screen is to scale |
| Whole Earth in under a twentieth of a second | 12,742 km at light speed: 0.0425 s |
| About 3 in 60 billion get nudged | Collisions with whole nuclei and with electrons, added up along Earth's diameter using the PREM density model: 1 in 20 billion |
| Lead wall about as far as the nearest star | Half of the pp neutrinos would be deflected in about 5 light-years of lead; 4.5 at the average squared energy. Nearest star: 4.25 |
| A few knocks a week in a sleeping person | About 4 a week for 70 kg: 1 on an electron (matches Borexino's measured rate) and 3 on nuclei |
| Super-Kamiokande sees about 20 a day | 65,443 solar events in 2,970 days: 22 a day |

## Where this differs from what you may have read
- **"One neutrino hits you in your lifetime."** The film says a few times a week. The lifetime figure is far below the rate of gentle bumps: bumps on electrons alone come to about one a week in a 70 kg body, scaled from what Borexino measured, and bumps on whole nuclei add about three more by calculation.
- **"A light-year of lead."** The film says about 4 to 5 light-years. The reason is energy. Most of the Sun's neutrinos are weak, about 0.27 MeV on average, and the chance of a bump on a nucleus grows with the square of the energy. In this calculation, half would be deflected by about a third of a light-year of lead at 1 MeV, against 4 to 5 light-years for the Sun's typical neutrinos. So a light-year is a fair round number for somewhat more energetic neutrinos. Bumps on whole nuclei make the wall thinner, not thicker: counting electrons alone, it would be hundreds of light-years.
- Bumps on whole nuclei were first seen in 2017, and dark matter detectors have since seen solar neutrinos doing it (4.5 sigma in LZ, near 3 sigma in XENONnT and PandaX-4T). At the lowest solar energies this is still a calculation, not a measurement.

## Simplifications
- Neutrinos are invisible. Streaks, glows and colors are drawn so you can follow them. The view from inside the Earth is an illustration of "nothing touches you", not a picture anyone could see.
- "Never touch anything again" and "nothing can push on you" are near-certainties, not absolutes.
- A hit is a matter of quantum probability. "Lucky hit" is a picture of how small that chance is.
- The film leaves out that neutrinos change type as they travel; that is a separate topic on the list.
- The detector ring uses the real tank size and tube spacing, with about 78 lit tubes, slowed and brightened. The faint sheet of light between flash and wall would not be visible.
- The picture of the Sun is a simulation of 24,000 detections with Super-Kamiokande's published angular precision and no background. The real image looks similar and is just as blurred: the Sun itself is the tiny circle.
- The rock, atoms and lead wall are not to scale with one another; the half-millimeter bar and Earth's layers are.
- The landscape is Mount Washington, from real elevation data.

## Sources
- Vinyoles et al. 2017, solar models: arXiv:1611.09867; flux table also in arXiv:2202.12421
- Borexino pp-chain results: Nature 562, 505 (2018); arXiv:1810.12967
- Super-Kamiokande IV solar results: arXiv:2312.12907
- Neutrino-nucleus scattering formula: arXiv:2203.07361. Solar detections: arXiv:2407.10892, arXiv:2408.02877, arXiv:2603.00554
- KATRIN neutrino mass limit: Science 388, 180 (2025), PubMed 40208982
- Mitalas and Sills 1992, ApJ 401, 759
- Stix 2003, Solar Physics 212, 3 (doi 10.1023/A:1022952621810); arXiv:1906.01932
- Gadolinium in Super-Kamiokande's water since 2020: arXiv:2403.07796
- Super-Kamiokande's neutrino image of the Sun: NASA APOD, 5 June 1998
- From general reference, not re-checked for this film: PREM Earth model (Dziewonski and Anderson 1981) and the Katz-Penfold electron range formula

## Corrected on 31 December 2026 after an independent fact-check

- The first cut said the light's energy takes about a hundred thousand years to leave the Sun. It is about thirty million. Voice, screen text and captions were changed.
- The first cut called Super-Kamiokande's water "pure". It has contained dissolved gadolinium since 2020, so the word was dropped.
