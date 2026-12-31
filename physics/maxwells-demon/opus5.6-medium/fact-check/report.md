# Fact-check: Maxwell's Demon

Film: `<project files>/maxwells-demon/Maxwell's Demon.mp4` (4:19). Checked 2026-12-31 against the captions, frames taken from the film, the film's source code and simulation files, my own recalculation, and the literature listed at the end.

## Verdict: no correction needed

I found no errors in the narration, the numbers, the names and dates, or the pictures. One optional caption would make the opening scenes more candid.

## Optional improvement

**0:50 to 1:08, say that the box holds only 80 molecules.** With so few, each room's temperature wanders by about 33 °C up or down on its own, with no demon at all. The open-door scene stops while both sides read between 14 and 25 °C (1:06 to 1:09), but the same simulation run, continued about 20 seconds past that point, swings to 71 °C on the left and -24 °C on the right. The notes admit that the swings are far larger than in real air, the screen does not. A caption such as "only 80 molecules; real air would settle smoothly" would cover it. The demon's own result is not a lucky swing: -83 °C against 113 °C is about three times the natural wander.

## What was checked and held up

| Time | Claim or picture | Result |
|---|---|---|
| 0:03 to 0:15 | One side heats, the other freezes, no power used | Right. I read the simulation file directly: total energy stays constant to 1 part in 10 million and the temperatures on screen follow from the molecules' speeds |
| 0:20 | Hundreds of metres every second | Right. Nitrogen at 20 °C averages 471 m/s |
| 0:32 to 0:41 | Maxwell, 1867, a tiny creature at a tiny door | Right. Letter to Tait, 11 December 1867: "a finite being who knows the paths and velocities of all the molecules" [1] |
| 0:41 to 0:50 | Fast ones let through from the left, slow ones from the right | Right. The circled molecules do go through the open door in the stated direction |
| 0:50 | Nobody gets pushed; a perfect door takes no effort | Right. Maxwell's own creature "can do no work, except to open and close a hole", with "a slide without mass" [1] |
| 0:54 | Most of the fast ones on one side, most of the slow on the other | Right. In the simulation at that point 62 to 70% of the faster half are on the right and 57 to 65% of the slower half on the left |
| 1:01 to 1:16 | The second law, and what a working demon would allow | Right. With the door left open the two sides do even out. The bulb is captioned "what a demon would let you do" |
| 1:19 to 1:35 | A one-way flap jiggles and lets as many back | Right. My own count from the file gives 16 through and 15 back at 30 seconds, the same as on screen. The flap's motion matches the gas temperature. Published simulations found the same [2] |
| 1:41 | Leo Szilard, 1929, one molecule | Right [3] |
| 1:46 to 2:06 | Wall, look, piston, weight, warm walls | Right. The piston enters the empty side, and the energy comes from the walls |
| 2:09 | One note is worth at best 0.000000000000000000003 joules | Right. kT ln 2 at 20 °C is 2.8 × 10⁻²¹ J. The zeros are counted correctly |
| 2:18 | For decades many thought the cost was in the looking | Right. Brillouin and Gabor argued this [3] |
| 2:22 | In principle, looking can cost almost nothing | Right. Bennett gave a model of a measurement with no minimum cost [3], [4] |
| 2:30 to 2:58 | Wiping puts every marble on the left; same as squeezing the molecule; costs at least what the note earned | Right. The tray first frees the marble and then squeezes it, which is the correct order. Both sides of the account are kT ln 2. Landauer 1961 and Bennett 1982 are credited correctly |
| 3:02 to 3:18 | Peeking makes another note; blank trays are the fuel | Right. A memory with little written on it "can be viewed as a thermodynamic resource" [5]. The on-screen count of blank notes matches the trays |
| 3:20 | Japan, 2010, a bead climbs a staircase using information | Right. Chuo University, Tokyo; two joined beads 0.3 micrometres across; the stairs were an electric field, as the caption says [6] |
| 3:31 | France, 2012, one glass bead held by laser light | Right. Lyon; a silica bead 2 micrometres across [7], [8] |
| 3:38 | Slower wipes come closer to the limit; bars 3.9, 1.9 and 1.2 | Right. My own separate simulation gives 3.6 ± 0.2, 1.89 ± 0.07 and 1.22 ± 0.04. The real experiment's fitted curve gives about 3.4 at 5 seconds. The caption says the bars are calculated, not measured |
| 3:42 | On average, never below the limit | Right, see the first note below |
| 3:45 | Wiping a terabyte could cost less than a flying mosquito's energy | Right. 2.2 × 10⁻⁸ J against 8 × 10⁻⁸ J for 1 mg at 0.4 m/s, both within the measured range [9]. The caption adds that real drives use vastly more |
| 3:53 to 4:15 | Forgetting costs at least as much as knowing ever earned | Right, on average over many rounds |

## Acceptable simplifications

- "On average, never below it." In the experiment's least reliable setting only about 80% of wipes worked, and the average heat was 0.59 kT for the wipes that did work and 0.26 kT for all of them, against 0.69 kT for a perfect wipe. An imperfect wipe has a lower limit, about 0.19 kT here, so the results still sit above it [8].
- "Exactly the most that note could earn" holds for a note equally likely to say left or right, at one temperature.
- Other designs share the cost differently between looking and wiping, but the total is never less.
- The rope and pulleys would need special gearing to lift a steady weight with a fading push. The film does not show it, and the rope's length changes when the piston goes in.
- Some philosophers argue that the wiping rule restates the second law and does not prove it [3]. The film only says the books balance.
- The film never says who named the demon, so nothing there can be wrong.
- "Powered by information" covers the bead alone. The camera and computer used far more energy.

## Could not verify

- Szilard's, Landauer's and Bennett's original papers. I relied on the Stanford Encyclopedia and on Bennett's later review.
- The full text of the 2012 Nature paper. I read its abstract and the authors' longer open paper.

## Sources opened

1. Maxwell's letter to Tait: https://todayinsci.com/QuotationsCategories/M_Cat/MaxwellsDemon-Quotations.htm
2. Skordos and Zurek, trapdoor simulation (abstract): https://arxiv.org/abs/cond-mat/0402665
3. Stanford Encyclopedia of Philosophy, "Information Processing and Thermodynamic Entropy": https://plato.stanford.edu/ENTRIES/information-entropy/
4. Bennett 2003, notes on Landauer's principle: https://arxiv.org/pdf/physics/0210005
5. "Maxwell's Refrigerator: An Exactly Solvable Model": https://arxiv.org/pdf/1307.2208
6. Physics World on the 2010 experiment: https://physicsworld.com/a/information-converted-to-energy/
7. Nature 2012 abstract: https://pubmed.ncbi.nlm.nih.gov/22398556/
8. Bérut and colleagues, longer paper: https://arxiv.org/pdf/1503.06537
9. Mosquito mass and speed: https://arxiv.org/pdf/1205.5260
10. Sagawa and Ueda on measuring and erasing (abstract): https://arxiv.org/abs/0809.4098
11. "The Physics of Information", on Bennett's resolution: https://arxiv.org/pdf/0708.2837
