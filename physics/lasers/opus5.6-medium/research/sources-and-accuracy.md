# Lasers: sources and accuracy notes

## The central claim: "photons like company"
This is a figure of speech for an exact quantum rule. If a path (one mode of light) already holds n photons, an atom that is ready to emit is n + 1 times as likely to send its photon there as into an otherwise identical empty path. Ten photons give 11 times. A million give 1,000,001 times; the film says "a million times". The rule follows from photons being identical particles of the kind called bosons. It is not a force pulling photons together.

- R. Feynman, *Lectures on Physics* III, chapter 4, section 4-4: the probability "is increased by the factor (n+1) if there are already n photons in that state". https://www.feynmanlectures.caltech.edu/III_04.html
- A. Einstein worked out in 1916, and published in 1916 and 1917, that light must also trigger emission, and that triggering and absorbing are equally strong. D. Kleppner, "Rereading Einstein on radiation", *Physics Today*. https://physicstoday.aip.org/features/rereading-einstein-on-radiation

## What was computed
| What you see | How |
|---|---|
| Light in the rod (all rod scenes) | A Monte Carlo simulation (`sim.py`): 900 atoms, one rule. A photon meeting a loaded atom makes a copy, meeting an empty atom it is swallowed, with equal strength. The counter on screen is the simulation's own count. |
| Check against theory | Average photons after one pass, starting from one: 30% loaded gives 0.17 (theory 0.28), 50% gives 1.12 (1.00), 70% gives 3.72 (3.60), 80% gives 7.80 (6.84). Averages of 60 runs, so some scatter is expected. Light grows only when more than half are loaded. |
| "Light goes in, nothing comes out" | Same rod, no atoms loaded at the start. 40 photons in, none straight through (theory expects about 1). |
| Heat never wins | Boltzmann's law for two levels. The loaded count climbs toward 100 of 200 and never passes it. |
| Two and a half seconds | 2 x 384,400 km at light speed is 2.56 s. That shot is in real time, with sizes and distance to scale. |
| Pointer against bulb | Pointer: 0.001 W of 650 nm light in a beam 1 milliradian wide. Bulb: 800 lumens, about 3 W of visible light, in all directions. Same distance: about 1,460 times brighter to the eye, about 5,300 times in watts. A sloppier pointer (1.5 milliradians) gives about 650 and 2,400. |

## The history
- 1 August 1969, Lick Observatory: ruby laser, 7 to 8 joules a pulse, sent through the 120-inch telescope, about 3.2 km (2 miles) wide at the Moon, averaging about 1.6 detected photoelectrons a shot. The receiver registered only 0.5% of the photons that entered the telescope, so roughly 300 arrived for every one or two counted. That is why the film says the telescope "caught" a photon or two (Apollo 11 report: https://tmurphy.physics.ucsd.edu/apollo/doc/Apollo-11-SP-214.pdf ). The tray is 46 cm square with 100 corner mirrors. Faller et al., *Science* 166 (1969): https://ieeemilestones.ethw.org/w/images/f/fc/Ref7-Science-Magazine-1969.pdf . A later summary also quotes widths up to 7 km: https://ethw.org/Milestones:Apollo_11_Lunar_Laser_Ranging_Experiment_(LURE),_1969
- More loaded than empty was first reached with microwaves and radio waves, not light: Purcell and Pound in a crystal (*Phys. Rev.* 81, 279, 1951), then the maser of Gordon, Zeiger and Townes (published 1954). Pumping through a third level, which ruby uses, was proposed by Bloembergen in 1956. N. Bloembergen, *Physics Today* 1993: https://aip.brightspotcdn.com/PTO.v46.i10.28_1.online.pdf ; https://history.aip.org/phn/masers-lasers.html
- Theodore Maiman, Hughes Research Laboratories, 16 May 1960: ruby rod about 1 by 1.5 cm, silvered ends, coiled flash lamp. https://en.wikipedia.org/wiki/Ruby_laser . He is widely credited with the first laser. Some Bell Labs authors argue that his first tests did not show clear laser action: https://physicstoday.aip.org/features/bell-labs-and-the-ruby-laser
- Ruby needs more than half its active atoms loaded: https://www.rp-photonics.com/ruby_lasers.html . The ledge holds for about 3 milliseconds.

## Simplifications to know about
- Atoms are drawn as glass marbles, amber when loaded and dark when empty. This is a map of energy, not what an atom looks like. In ruby the working atoms are chromium ions, and there are around 10^19 of them in a cubic centimeter.
- Photons are drawn as small wave packets. A photon in a laser really fills the whole beam.
- "A copy, in step" is the standard description for light in one mode. Strictly, a state with an exact number of photons has no definite phase; it is the growing wave that keeps its phase.
- The rod run was chosen from 260 random runs because its first doublings fall evenly. The first photon's direction down the rod was set by hand. Playback speed changes to follow the narration.
- In a real rod the light also keeps growing until it drains the loaded atoms faster than the lamp refills them.
- The Moon beam was narrow because of the laser and the 120-inch telescope together. A similar ruby laser in Texas spread by 2.4 milliradians on its own, which would cover about 920 km (570 miles) of the Moon. We found no such figure for the Lick laser itself.
- The maser picture shows the idea only. The real 1954 maser sorted loaded ammonia molecules out of a beam; it had no grid of atoms. Its wave is drawn longer than the red light, but not to scale. The running years are a clock for "decades", not events.
- The dome and the laser are based on descriptions, not on blueprints. The laser body is drawn cut open.
- The first shot's beam lingers on screen. The real flash lasted a tiny fraction of a second.
- The red dot on the Moon has a glow so that it can be seen; the true spot is a thousandth of the Moon's width.
- Beams are seen from the side because dust and air scatter a little light. On the Moon there is no air, so the drawn beam there is a guide for the eye.
- Steel-cutting lasers are usually infrared and invisible. The glow in that shot is hot metal. Light in long-distance fibers is infrared too.
- "Each photon copies another": some light in a laser is always spontaneous, so the color is extremely pure but not perfect.

## Assets
Characters: Microsoft Rocketbox avatars (MIT license). Earth and Moon images from open packages and NASA-derived maps. Narration: Kokoro, a synthetic voice. Music and sound effects were synthesized for this film.

## Corrections
- 31 December 2026, after an independent fact-check: (1) the film no longer says that nobody got more loaded atoms than empty ones until 1960, and now shows the 1950s maser first; (2) the two-mile spot on the Moon is now credited to the telescope as well as the laser; (3) "a photon or two arrived" became "the telescope caught a photon or two".
