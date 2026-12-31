# Maxwell's Demon: sources and accuracy notes

Film: about 4 min 19 s, 1080p, 24 frames a second. Every moving molecule, flap and bead comes from a simulation, listed below.

## The argument, in one paragraph
A creature that lets fast molecules one way and slow ones the other makes a temperature difference without doing work. A door that works by itself cannot do it, because the door warms up and jiggles too. The smallest version is Szilard's one-molecule engine: knowing "left or right" lets you turn at most kT ln 2 of heat from the room into work. The knowledge has to be stored, and resetting that store to blank costs at least kT ln 2 per note on average. So the full cycle never comes out ahead.

## Numbers
| On screen or spoken | Working |
|---|---|
| 0.000000000000000000003 joules per note | kT ln 2 at 20 °C = 1.380649e-23 × 293.15 × 0.6931 = 2.8e-21 J, rounded to 3e-21 |
| Wiping 1 terabyte, at the limit: 0.00000002 J | 8e12 bits × 2.8e-21 J = 2.2e-8 J. A theoretical floor; real drives use vastly more, as the caption says |
| One mosquito's energy of motion: 0.00000008 J | ½ m v² for 1 mg at 0.4 m/s = 8e-8 J. Measured *Aedes* males were 0.75 to 1.1 mg and flew at up to 0.4 m/s in the test chamber (arXiv 1205.5260) |
| "Hundreds of meters every second" | Nitrogen at room temperature averages about 470 m/s |
| Wiped in 5, 25 and 100 seconds: 3.9, 1.9 and 1.2 times the limit | My own simulation (sim/land.py) of a 2 µm bead in water in a two-well trap. NOT the Lyon measurements, and the caption says so |

## Simulations
- **Box of air** (sim/gas.cpp): 80 hard discs in two rooms, elastic collisions, total energy constant to 1 part in 10^14. Each half starts at exactly 20 °C. The door opens only when a wanted molecule is about to arrive and no unwanted one would slip in with it; it still makes a few mistakes. The thermometers are worked out from the molecules' speeds. With only 80 molecules the swings are far larger than in real air. The best-looking of 60 to 80 random starts were chosen.
- **How well it sorts**: when the voice says most of the fast ones are on the right and most of the slow ones on the left, about 68% of the faster half are on the right and about 62% of the slower half are on the left. The rooms read -83 °C and 113 °C.
- **Door left open**: the sorting run shown just before, continued with the door fixed open. Both sides come back to near 20 °C. The last shot of the film shows a different run after it has evened out to 20 °C on both sides. The door is drawn shut there, and the moment was chosen so that no molecule touches the doorway.
- **One-way flap** (same program): a hinged flap three times as heavy as a molecule, lightly sprung shut, hit by the molecules. Eight long runs (600 s, over 270 crossings each way in each) gave a mean of 45.2 of 90 molecules on the left, and the flap's energy of motion matched the gas temperature to within a few percent. Energy drifts by under 2% in those runs. The film shows a shorter run with 80 molecules, chosen because the flap seems to work at first.
- **One-molecule engine** (web/shots.js): one ball in a box with walls that send it back at a random thermal speed. The weight's height follows the ideal work, log(volume). Getting that ideal in practice needs a slow push against a load that is matched to the falling pressure; the pulley's gearing for this is not shown. Which side the ball is on for the eight rounds was fixed in advance.
- **Bead on stairs, and bead in laser light** (web/real.js): Brownian motion solved step by step.

## Simplifications
- Drawing: molecules are drawn enormous, flat, and slowed down. Color shows speed: blue slow, red fast.
- "Looking can cost almost nothing" follows Bennett: measurement can in principle be done reversibly. Sagawa and Ueda showed the bill can be split differently between measuring and erasing in other designs, but the total for measuring plus erasing is never less than what the information earned.
- "The least it can cost is exactly the most it could earn" is for a note that is equally likely to say left or right, at one temperature, on average over many rounds. Single rounds can fall below the limit by luck.
- Wiping a note whose content is already known, by using another copy, can be free. That is the "peek" objection, and the film answers it: the copy is then the note that has to be wiped.
- Some philosophers of physics (Earman and Norton) argue that Landauer's principle restates the second law rather than proving it. Bennett's 2003 paper discusses this. The film says the demon's books balance; it does not claim an independent proof of the second law.
- Maxwell did not call the creature a demon; that name was William Thomson's (Lord Kelvin). The film does not say who named it.
- Japan 2010: the bead was a pair of joined beads about 0.3 µm across that turned around a fixed point. An electric field gave its rotation a staircase-shaped energy. The team turned about 28% of the ideal value into energy. "Powered by information" covers the bead only; the camera and computer used far more.
- Lyon 2012: about 5% of wipes failed or more, depending on settings, and the limit was compared with that taken into account.

## Sources
- J. C. Maxwell to P. G. Tait, 11 December 1867, in *Scientific Letters and Papers*, vol. 2, pp. 331-332: https://todayinsci.com/QuotationsCategories/M_Cat/MaxwellsDemon-Quotations.htm
- L. Szilard, *Zeitschrift für Physik* 53, 840 (1929); R. Landauer, *IBM Journal* 5, 183 (1961); C. H. Bennett, *Int. J. Theor. Phys.* 21, 905 (1982). Read through Bennett's own review, not the originals: C. H. Bennett, "Notes on Landauer's principle" (2003), https://arxiv.org/abs/physics/0210005
- P. A. Skordos and W. H. Zurek, trapdoor simulation: https://arxiv.org/abs/cond-mat/0402665
- T. Sagawa and M. Ueda, cost of measuring and erasing: https://arxiv.org/abs/0809.4098
- S. Toyabe et al., *Nature Physics* 6, 988 (2010): https://www.nature.com/articles/nphys1821 and https://physicsworld.com/a/information-converted-to-energy/
- A. Bérut et al., *Nature* 483, 187 (2012): https://pubmed.ncbi.nlm.nih.gov/22398556/ and the longer paper https://arxiv.org/abs/1503.06537
- Mosquito flight: https://arxiv.org/abs/1205.5260

Narration: Kokoro (open source). Music and sound: synthesized for this film.
