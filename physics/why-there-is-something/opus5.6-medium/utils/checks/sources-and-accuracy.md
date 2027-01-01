# Why Is There Something? Sources and accuracy notes

Film: 4:02, 1920x1080, 30 frames a second. The question: matter and antimatter are made in equal pairs and destroy each other, so why is any matter left?

## What the film claims, and where each claim comes from

| Time | Claim | Basis |
|---|---|---|
| 0:01 | A billion sand grains in each box | 0.5 mm grains packed to 60% fill 109 litres, a cube 0.48 m wide. The boxes are drawn at that size. |
| 0:36 | Every particle has an antimatter twin with opposite charge | Standard physics (PDG). Neutral particles have twins too (or are their own twins); the pictured ones are charged. |
| 0:43 | In every experiment, matter made from energy comes with equal antimatter | No change in baryon number has ever been seen (PDG, limits on proton decay and other baryon-number-violating processes). |
| 1:19 | A billion and four quarks per billion antiquarks | Own calculation, `checks/check-numbers.py`. From the measured baryon-to-photon ratio 6.12e-10 (Planck 2018 and PDG Big Bang nucleosynthesis review), carried back with conserved entropy. The result is 3.7 to 4.6 per billion for temperatures from 160 MeV to 5 GeV. |
| 1:10 | A perfect tie would leave no stars, planets or people | Only about 1e-20 baryons per photon would escape annihilation, about 1e-11 of the real amount (Cline 2006, arXiv hep-ph/0609145, eq. 1.7). Light, neutrinos and dark matter would remain, as the caption says. |
| 1:37 | A box as tall as you holds about 1 proton or neutron and 1.7 billion particles of ancient light | 411 photons per cubic cm at 2.7255 K; 0.251 baryons per cubic metre. A 1.6 m cube (4.1 cubic metres) holds 1.03 and 1.68 billion. Universe-wide average; inside a galaxy there is far more matter. |
| 1:52 to 2:19 | No antimatter galaxies as far as we can tell | Cohen, De Rujula and Glashow 1998 (arXiv astro-ph/9707087): domains must be comparable to the visible universe, or the border glow would exceed the measured gamma-ray background. Regions beyond nearly everything we can see are not excluded, as the caption says. |
| 2:21 | Sakharov, 1967 | A. D. Sakharov, JETP Lett. 5, 24 (1967). He gave three conditions: baryon number must be able to change, C and CP symmetry must be broken, and the universe must be out of thermal balance. The film uses only the second. |
| 2:33 | Kaon, 1964 | Christenson, Cronin, Fitch and Turlay, Phys. Rev. Lett. 13, 138. |
| 2:38 to 2:56 | CERN, 2025, close to 51 : 49 | LHCb, arXiv 2503.16954, Nature 643, 1223. The decay to a proton, a kaon and two pions has a difference of (2.45 +/- 0.46 +/- 0.10)%, or 51.2 : 48.8, at 5.2 standard deviations. |
| 2:59 | Known laws fall short by billions | Standard Model CP violation is about 1e-20 on the usual dimensionless scale, against the 1e-10 needed (Cline 2006; review arXiv 2508.09989). That is about one grain in 15 billion boxes. This is an order-of-magnitude estimate and is labelled as rough. |
| 3:18 to 3:28 | Heavy cousins of the neutrino | Leptogenesis, Fukugita and Yanagida 1986. Not confirmed, and labelled so. |
| 3:29 to 3:42 | A hint in neutrinos, not proof | T2K excludes no-difference at about 95%. The joint NOvA and T2K analysis (arXiv 2510.19888, Nature 646, 818) finds evidence only if the neutrino masses are in inverted order. Dates for Hyper-Kamiokande (about 2028) and DUNE (about 2031) from the ICHEP 2026 review, arXiv 2612.18576. |

## Where the pictures simplify

- Sizes, colours and distances of particles are symbolic. Gold means matter and blue means antimatter throughout.
- Protons, electrons and quarks stand in for each other. The count of four in a billion is for quarks against antiquarks, about ten millionths of a second after the start. By the time the last wipe-out finished, quarks were bound inside protons, neutrons and their antiparticles.
- Annihilation usually makes several short-lived particles first, ending as light and neutrinos. The film shows light only.
- The photons of the ancient light come from the whole hot mixture, not one from each vanished pair. That is why there are 1.6 billion photons per proton or neutron today but about 4 extra quarks per billion pairs at the start.
- In the box of space, each speck stands for about 140,000 particles of light, and the specks move far slower than light.
- The glowing border between matter and antimatter is an illustration. Gamma rays are invisible, and no such border has been found.
- The brass balance is a metaphor for laws that favour one side. Its tilt is not to scale.
- The LHCb count is a computer replay: 80,000 random draws with the measured 2.45% difference. The real sample was about 80,700 decays, whose raw numbers also include small production and detection effects. CP violation is measured in one decay path; the total lifetimes of the particle and its twin are equal, because other paths make up the difference. The narration says "in one particular way" for this reason.
- The heavy neutrinos tilt the balance hugely more than any real theory would. The caption says so. In real theories the tilt starts among neutrinos and electrons and is then passed on to protons and neutrons.
- "About 7 in 100" and "about 3 in 100" are own calculations (`checks/check-neutrinos.py`) for the T2K beam if the hint were at full strength: 6.7% against 3.3%. With no difference they would be 5.4% and 4.5%, because the Earth's rock itself treats the two slightly differently. Finding this difference would support the heavy-neutrino idea but not prove it.
- The film explains why there is matter, not why there is a universe. It says so at 3:45.

## Reused pictures and tools

- The Earth and Super-Kamiokande shots come from this project's own film "What If You Were a Neutrino?".
- The person is from Microsoft's Rocketbox library (MIT licence). Voice: Kokoro (Apache 2.0). Photoreal shots: Blender Cycles. Music and sound were written in code for this film.
