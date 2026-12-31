# Radioactive Half-Life: sources and accuracy

## What the film claims, and where it comes from
| Claim in the film | Basis |
|---|---|
| Carbon-14's half-life is about 5,700 years | 5,700 ± 30 years (Nature Reviews Methods Primers, 2021, "Radiocarbon dating"). TUNL's 2015 evaluation gives 5,686 ± 40. The older "5,730" is the 1962 Cambridge value. |
| Chance of decay in any one year: about 1 in 8,000 (1 in 8,223 on screen) | ln 2 / 5,700 per year, the instantaneous rate. |
| Atoms do not age; decays come at random | Rutherford and Geiger, 1910 (10,097 alpha particles in 2,608 intervals match pure chance). Norman et al. followed manganese-56 for about 45 half-lives and saw no departure from the halving law. |
| 60 billion carbon-14 atoms in a gram of living carbon | 6.022e23 / 12.011 × 1.2e-12 = 6.0e10. The same numbers give about 13.9 decays a minute per gram. |
| Luck shifts that count by a few parts in a million | After one half-life the relative spread of the survivors is 1/√N = 4.1e-6 for N = 6.0e10. |
| The odds for carbon-14 don't noticeably change with burial, cold or fire | Carbon-14 decays by emitting an electron. The known sensitive cases need an atomic electron (beryllium-7, under 1%) or a fully stripped atom (rhenium-187). See Emery, Annu. Rev. Nucl. Sci. 22, 165 (1972), and the Physics FAQ page on decay rates. |
| 1949 test on wood of known age | Arnold and Libby, Science 110, 678 (1949), Table 1: six results plotted with their own error bars. Curve: their half-life of 5,720 years. |
| Cave drawing about 35,000 years old | Quiles et al., PNAS 2016: the first phase of drawings at Chauvet falls between about 36,600 and 34,000 years ago. |
| One carbon-14 atom in seventy left | 2^(-35,000/5,700) = 1/70.5, or 6.1 halvings. |
| 1 g of uranium-238: 2.5 billion trillion atoms, 12,000 decays a second, 4.5 billion years | 6.022e23 / 238.05 = 2.53e21 atoms; half-life 4.468 billion years; so 12,400 decays a second. |
| About half of Earth's original uranium-238 remains | 2^(-4.54/4.468) = 49%. |

## What is simulated
- Every light in the 1,024-atom crowd, the runs of 10, 100 and 10,000, the 40-line fan, the tree and the ending gets its own random decay time from the exponential law. The curves are counts of those lights, not drawn by hand.
- The ticks in the sound are taken from the same decay times.
- The 1,024-atom run uses a typical draw: 523, 256 and 129 left after one, two and three half-lives (the average is 512, 256, 128). An unusually lucky draw was passed over.
- Above 100,000 atoms the 40-line fan uses the exact large-number scaling of the spread.

## Simplifications
- An atom is not a glowing ball, and a decayed atom does not flash like this. Amber means still carbon-14, dim blue means nitrogen-14. The streak is the emitted electron; an antineutrino leaves too and is not shown.
- The coin toss stands for one half-life. A real atom faces a tiny chance at every moment.
- "Nothing inside the atom is counting down" is the standard quantum account, hence "as far as physics knows".
- The candle is sped up. The horse is our own sketch in the style of Chauvet, not a copy, and the charcoal stick is a model.
- The 70 atoms in the charcoal follow the average, not a random draw. The one-in-seventy figure counts from the atoms the wood started with; labs also correct for how much carbon-14 was in the air at the time.
- The Earth scene draws today's continents at every age, and says so on screen.
- In the ending one chosen light is kept until last.
- "Half of the uranium" means uranium-238. Uranium-235 decays faster.
- Real dating counts a sample of the atoms, so its error is far larger than the few-in-a-million luck limit. The film says so on screen.

## Links
- https://experiments.springernature.com/nature/primers/10.1038/s43586-021-00058-7
- https://nucldata.tunl.duke.edu/nucldata/GroundStatedecays/14C.shtml
- https://jhanley.biostat.mcgill.ca/Rutherford/RutherfordGeigerBateman1910.pdf
- https://escholarship.org/content/qt5568p03n/qt5568p03n.pdf?t=p0fvvd
- https://caeno.org/images/Libby_Science_1949.pdf
- https://pmc.ncbi.nlm.nih.gov/articles/PMC4855545
- https://marvin.byu.edu/beryllium7/references/DecayRate/AnnuRevNuclSci-22-165.pdf
- https://math.ucr.edu/home/baez/physics/ParticleAndNuclear/decay_rates.html
