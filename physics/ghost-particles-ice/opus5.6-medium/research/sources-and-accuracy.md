# Ghost Particles in Antarctic Ice: sources and accuracy

Film: 4:21, 1080p, 30 frames a second. Question: how do you catch a particle that almost nothing can stop, and why would you want to? The film explains IceCube, the detector behind the 2026 Nobel Prize in Physics.

## What the film claims, and where it comes from

| Time | Claim | Basis |
|---|---|---|
| 0:02, 0:12 | A telescope buried in the ice, nearly a mile down, over five thousand sensors | 5,160 sensors on 86 cables, 1,450 to 2,450 m deep (0.9 to 1.5 miles). [IceCube facts](https://icecube.wisc.edu/about-us/facts/); instrument paper [arXiv 1612.05093](https://arxiv.org/abs/1612.05093) |
| 0:29 | Particles arrive with over a million times the energy of our biggest machine, and the source of the strongest is unknown | The highest cosmic rays carry about 1e20 eV. The collider at CERN gives a proton 6.8e12 eV. Ratio about 15 million |
| 0:40 | Magnetic fields bend them, so they do not point home | Cosmic rays are charged. Review in the [Nobel scientific background](https://www.nobelprize.org/uploads/2026/10/advanced-physicsprize2026.pdf) |
| 0:53 | Where those particles smash into something, they make neutrinos | Collisions make pions, which decay to neutrinos. Same source |
| 1:07 | About a billion tons are needed | A cubic kilometer of ice is 0.92 billion metric tons. Halzen's and others' estimates for sources at expected brightness, Nobel background |
| 1:18 | In 1988 Francis Halzen saw that the Earth had already made it | The proposal to use Antarctic ice was presented in 1988 **with John Learned**. History: [arXiv 2611.00239](https://arxiv.org/abs/2611.00239) and the Nobel background |
| 1:22 | High ice is full of bubbles. Deep down they vanish into the ice, and it is one of the clearest solids | Bubbles turn into air hydrate crystals and are gone below about 1,350 m. "The most transparent solid known" for blue and near-ultraviolet light: Ackermann and others, J. Geophys. Res. 111, D13203 (2006) |
| 1:37 | 86 holes, melted with hot water, a mile and a half deep, 60 sensors each | 2,450 to 2,500 m, 60 cm wide, water at 88 °C. arXiv 1612.05093 |
| 1:47 | The tallest building would fit inside | Burj Khalifa 828 m. The instrumented depth is 1,000 m |
| 2:01 | A muon outruns light in ice | In ice, light is slowed: refractive index about 1.31, and 1.36 for a pulse. The muon travels at almost exactly the speed of light in empty space |
| 2:09 | Ice slows light by about a quarter. A cone of blue light | Pulse speed 0.737 of the speed of light, so 26% slower. Cherenkov angle 40.2 degrees from the muon's path, calculated here |
| 2:22 | The order of the flashes gives the direction | In our simulation, the arrival times give the direction back to within 0.8 degrees. IceCube reaches a few tenths of a degree for its best tracks |
| 2:33 | Almost three thousand muons a second | About 2.7 thousand a second trigger the detector. arXiv 1612.05093 |
| 2:43 | No muon gets through the planet | Even the most energetic muons stop within some tens of kilometers of rock. Our ratio: about 850,000 muons from above for each neutrino kept |
| 2:51 | About one neutrino in a thousand comes from deep space | IceCube catches about 100,000 a year, and about 100 of them can be told to be from deep space. IceCube facts and Nobel background |
| 3:00 | Two flashes, over a hundred times the energy of a proton in the biggest collider | 1.04 and 1.14 PeV against 6.8 TeV: 153 and 168 times. Recorded in August 2011 and January 2012 (the dates on screen), and spotted in the data in 2012. [arXiv 1304.5356](https://arxiv.org/abs/1304.5356) |
| 3:15 | 26 more. Our own air explains about 11 of all 28 | 10.6 expected, uncertainty +5.0 and -3.6. A chance of about 1 in 30,000 (4 sigma) in 2013, and 5.7 sigma with a third year in 2014. [arXiv 1311.5238](https://arxiv.org/abs/1311.5238), [arXiv 1405.5303](https://arxiv.org/abs/1405.5303) |
| 3:24 | Thirteen years, about 100 extra neutrinos from the direction of a galaxy 47 million light-years away | NGC 1068: 102 extra events in 13.1 years. [arXiv 2510.13403](https://arxiv.org/abs/2510.13403). Distance 14.4 million parsecs, used in the first paper, [arXiv 2211.09972](https://arxiv.org/abs/2211.09972). Other estimates run from about 33 to 54 million light-years |
| 3:37 | A feeding black hole behind thick gas and dust | NGC 1068 is a well-studied hidden (type 2) active galaxy. Same papers |
| 3:46 | Odds of luck about 1 in 30,000. Strong evidence, not proof | 4.0 sigma after counting all 110 likely sources IceCube checked from a list, 1 in 31,574. This is not the odds for a blind search: when the whole northern sky is scanned, the strongest spot is the same galaxy, but counting every place in the sky it is worth only 1.4 sigma, about 1 in 12 (same paper, sections 4.1 and 4.2). Physicists usually ask for 5 sigma, 1 in 3.5 million |
| 3:52 | Nobel Prize in Physics 2026 | Announced 6 October 2026, Francis Halzen alone, "for decisive contributions to the IceCube Neutrino Observatory" and the discovery of high-energy neutrinos from space. [Nobel scientific background](https://www.nobelprize.org/uploads/2026/10/advanced-physicsprize2026.pdf), [popular account](https://www.nobelprize.org/prizes/physics/2026/popular-information/), [Fermilab](https://news.fnal.gov/2026/10/nobel-prize-in-physics-awarded-to-francis-halzen-for-groundbreaking-neutrino-research/), [CERN Courier](https://cerncourier.com/a/francis-halzen-wins-the-nobel-prize/) |

## What was calculated for the film

- **Every flash in the detector** (`phys/light.py`). Blue light is followed photon by photon from the particle's path through ice that scatters and absorbs it, to the 5,160 sensors at their real positions. The colors show the calculated arrival times. The upward muon has 40 TeV and is seen by 744 sensors. Bert (1.04 PeV) and Ernie (1.14 PeV) reach about 1,200 each.
- **The sky map** (`phys/sky.py`). Random dots at the published density, plus 102 extra around NGC 1068 with the spread of IceCube's aim. The glow is a statistical test on those dots. It is a simulation and says so on screen. Out of several random skies, one was chosen whose strength (5.0 sigma locally) matches the published result.

## Simplifications

**Physics**
- NGC 1068 lies close to IceCube's horizon. Its neutrinos arrive nearly sideways, through ice and rock, and do not cross the middle of the planet. The closing picture of a neutrino crossing the whole Earth stands for neutrinos in general.
- Bert and Ernie came from above, not through the Earth. They were told apart from muons because their light began inside the detector, which the film says.
- "None of the muons can get through a planet" also holds the other way for neutrinos of very high energy: above about 40 TeV, the Earth starts to stop some of them too.
- "A neutrino hits the heart of an atom" shows the kind of collision that makes a muon. Other collisions make a round flash like Bert's and Ernie's.
- The ice is modelled with depth-dependent dust, but without its slight tilt and direction dependence.
- "Eleven" is an average. Nobody can say which of the 28 were made in our air, and a caption says so.
- The film stops at NGC 1068. IceCube has also seen neutrinos from the plane of our own Milky Way and evidence for a galaxy called TXS 0506+056.

**Pictures**
- Neutrinos are invisible. Streaks and colors are drawn so they can be followed.
- Sensors are drawn far larger than life, and larger still when they catch more light. Bubbles are enlarged. In the drilling scene the sensors sit closer together than the real 17 m.
- The flash scene is slowed about 4 million times and says so. In the first part of that scene the arriving neutrino is slower than the light that follows, so it can be seen.
- The places of Bert and Ernie inside the detector, and the path of the example muon, are ours.
- In the cut-open Earth, the layers have true sizes. The air, IceCube and the distance muons travel are drawn larger, and a caption says so.
- The galaxy is a model, not a photograph, and the picture of its core is an illustration. Both are captioned.
- The building at the Pole is modelled on the IceCube Laboratory. The aurora and snow are drawn.

## Corrected after the independent fact-check (31 December 2026)
- 3:47: the small line under "1 in 30,000" now reads "counting all 110 likely sources they checked". Before, it said "counting every place they looked", which described the wrong search.
- 3:24: the sky map is now labelled as simulated from its first dots. Before, the caption came five seconds later.
- 3:00: the dates of the two bright flashes now read "Recorded August 2011" and "Recorded January 2012", because the voice gives 2012, the year they were noticed in the data.

## Credits
Sensor positions: IceCube geometry file from the open-source Prometheus project (Harvard-Neutrino, LGPL 2.1). Earth textures: three-globe. Voice: Kokoro (open source). Rendering: three.js. Music and sound effects: synthesized for this film.
