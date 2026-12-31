# Brownian Motion: sources, numbers and simplifications

Film length 3:59. The question: how did pollen prove that atoms exist?

## What each claim rests on

| In the film | Basis |
|---|---|
| 1827, pollen, specks from inside the grain; glass, granite and a chip of the Sphinx also dance | Robert Brown, "A brief account of microscopical observations" (1828). Pearle and colleagues, "What Brown saw and you can too" (arXiv 1008.0039), repeated it: the grains are about 0.1 mm and the dancing specks come from inside burst grains. |
| The whole pollen grain is too big to dance | Calculated: a 0.1 mm ball moves about 0.0001 mm in a second. |
| Specks "about a thousandth of a millimetre" | Pearle and colleagues; typical size used for all calculations here (1 micrometre, water at 20 °C). |
| Struck "billions of billions of times, every second" | Own estimate from the kinetic flux of water molecules (n·v/4 times the surface): 1.5 × 10¹⁹ a second. In a liquid a "hit" is not sharply defined, so only the power of ten matters. |
| One hit moves the speck "about the width of two protons" | Momentum of one molecule bouncing off, times the time the speck takes to stop (6 × 10⁻⁸ s): 2.9 × 10⁻¹⁵ m, or 1.7 proton widths (0.000 003 nm). |
| You in a bath: "about 0.000 000 01 mm a second" | Heat motion of a 70 kg body: speed √(kT/m) = 8 × 10⁻¹² m/s along one direction, 1.3 × 10⁻¹¹ m/s in all three. Einstein's square-root rule does not apply here, because a body this heavy keeps its drift for hours (m / 6π · viscosity · radius). Corrected after the independent fact-check; the first cut used the square-root rule and was about 200 times too large. |
| Four times as long, twice as far | Einstein, Annalen der Physik 17, 549 (1905): mean square distance grows in step with time. |
| A speck's share of the motion equals a molecule's | Equipartition of energy. Checked in our own simulation: the heavy speck's average energy came out within 3% of a molecule's. |
| "Count the molecules" | Einstein's relation: D = RT / (N · 6π · viscosity · radius). Everything except N can be measured. |
| Perrin and students, tree resin (gamboge), a mark every 30 seconds, "breaks into thirty more" | Perrin, Annales de Chimie et de Physique 18, 5 (1909). His picture used 0.52 micrometre radius balls and 16 squares to 50 micrometres; ours uses the same. |
| "About seven hundred thousand billion billion", today 600,000 | Perrin 1909: 71.5 × 10²² from the jumps, 70.5 × 10²² from heights. Today: 60.2 × 10²². The spoonful is 18 g of water, one mole. |
| Other experiments agreed | Table in Perrin's Nobel lecture (1926), drawn as he listed it. He gives 64 for the jumps there, a later and better value than the 1909 figure. |
| Ostwald gave in | Preface to his Grundriss der allgemeinen Chemie, 4th edition (1909). The film paraphrases it and does not quote it. |

## What is simulated

- **Water at the speck's surface**: 1,739 water molecules (TIP4P/2005 model, 20 °C) against a disordered solid wall, slowed a trillion times. The picture repeats this sample to fill the frame. The wall stands for a generic solid, not a particular resin.
- **Ball among small balls**: a simplified liquid of 9,600 round particles around one heavy ball, with every counted hit taken from the simulation. The particles are drawn far too large compared with a real speck, and the film says so.
- **Specks, spreading cloud and Perrin's path**: random walks with the size of jump that Einstein's formula gives for each ball.
- **"Same total warmth" panels**: the middle and right pictures are simulations of one speck with few and with many molecules. The left one, perfectly smooth water, is an illustration of the limit.
- **Crowd**: each person's push is a random number, and the ball's path and the orange arrow are calculated from the sum of the pushes. The people near the ball walk along with it, and a weak pull keeps it from leaving the frame.

## Simplifications to know about

- Molecules have no colour, and water between them is empty space. Gold flashes mark hits.
- The crowd is an analogy. People choose when to push; molecules do not. The mathematics of the leftover push is the same.
- Both the number of hits and their strength vary, so the ball does not always move away from the side with more hits. For that reason the count and the arrow are shown one after the other.
- "Not alive" and "never stop" hold as long as the water stays liquid and the specks stay suspended.
- Brown was not the first to see small things jiggle. He was the first to test carefully that it is not life.
- Brownian motion was the most direct of several lines of evidence. The film shows the others in its chart.

## Reuse

Voice: Kokoro (af_heart). Music and effects: synthesized for this film. People: Microsoft Rocketbox avatars (MIT licence). All other pictures were made for this film.
