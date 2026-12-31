# The Quantum Eraser: sources and accuracy notes

## What the film claims, and where it comes from

| In the film | Source |
|---|---|
| The table-top experiment: slits, crystal, twins, half mirrors, four detectors | Kim, Yu, Kulik, Shih & Scully, *Phys. Rev. Lett.* 84, 1 (2000), arXiv:quant-ph/9903047. The second twin's path was about 2.5 m longer, so it was measured at least 8 billionths of a second after the first twin landed. |
| Two erased detectors, two striped patterns, shifted so one fills the other's gaps | Same paper, Figs. 3 and 4 (a half-period shift). Walborn, Terra Cunha, Padua & Monken, *Phys. Rev. A* 65, 033818 (2002), arXiv:quant-ph/0106078, call them fringes and antifringes and report that their average is roughly the unstriped pattern. |
| A record is enough to remove the stripes, even if nobody reads it | Walborn et al. state this directly: it is enough that the which-path information is available. |
| La Palma to Tenerife, 144 km, random choice after the first photon was measured, too far for light to carry the news | Ma et al., *PNAS* 110, 1221 (2013), arXiv:1206.6578. In one arrangement the choice came about 450 microseconds after the first photon's measurement. Light needs about 480 microseconds to cross. |
| "Nothing has to run backwards" | Fankhauser, *Taming the Delayed Choice Quantum Eraser* (2019), arXiv:1707.07884, shows the same odds follow when the first photon's landing is taken to shape the second photon's odds. |

## What was calculated (phys.py)

- The patterns come from the two-photon quantum state, using the paper's slit width (0.3 mm), spacing (0.7 mm) and wavelength (702 nm).
- **Erasing changes nothing on the screen.** With 0%, 25%, 50% or 100% of twins erased, the whole-screen pattern is identical to within computer rounding (1 part in 10^15).
- **The two striped piles add up exactly to the two unstriped ones.**
- **Order does not matter.** 400,000 simulated pairs measured screen first, and 400,000 measured twin first, give matching results (chi-squared per degree of freedom 0.77).
- **Every labelled dot is a random draw.** The dot lands first. Its twin's result is then drawn from the odds set by where it landed. No dot moves when the labels arrive.
- **The passer-by.** For the Canary Islands timing, the order of the two measurements flips for someone flying from La Palma to Tenerife faster than about 98.7% of light speed.

## Simplifications

- In the 2000 experiment a small detector was stepped across the pattern and counted pairs. The film shows a screen that records every dot.
- The Canary Islands experiment used an interferometer with two outputs, not a screen of dots. Its stripes were a count rising and falling as one path was adjusted.
- The stripes are ideal. The real ones had less contrast, so "100%" and "0%" are the ideal odds.
- The film shows the central part of the pattern, where almost all photons land.
- Nothing on the lab table is to scale. The beams and photons are drawn bright so they can be seen. Real single photons are invisible from the side.
- Until it is measured, each twin is on both routes at once. Some close-ups follow one route to show one possible outcome.
- "Left" and "right" describe what the twin's detector says. Whether the photon "really" used one slit depends on the interpretation of quantum mechanics.
- The film says the experiment does not need backwards-in-time influence. Some researchers do explore such interpretations. This experiment does not require or rule them out.
- The islands use real elevation data, with heights stretched 2.6 times. Town lights are illustrative.
