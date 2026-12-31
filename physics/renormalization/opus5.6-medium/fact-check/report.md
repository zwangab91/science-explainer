# Fact-check: Renormalization

Film: `<project files>/renormalization/Renormalization.mp4` (4:13). Checked 2026-12-31 against the captions, frames taken from the film, the film's own source code, separate simulations written for this check, and the sources listed at the end.

## Verdict: the narration is right. Two small numbers on screen are slightly too high.

The story, the history, the three flows and the magnets all hold up. The only thing to change is the stickiness table at 2:41 to 2:46, where 0.12 should be 0.11 and 0.13 should be 0.12.

## Real error

**2:41 to 2:46, "stickiness, measured in the simulation"**

- **Said:** "Zoom out. Work out the new numbers. Zoom out again."
- **Shown:** close up 0.10, zoomed out ×4 0.12, zoomed out ×16 0.13.
- **Why it is wrong:** the numbers come from watching a sideways ripple fade in small boxes of fake water. In the film's test each box was free to drift as a whole, because the random starting speeds do not add up to exactly zero. The drift smears the ripple when many boxes are averaged, so the fluid looks a little stickier than it is. I wrote my own version of the test. With the drift left in, I get the film's numbers back. With the drift taken out, all three drop by about 0.006:

| | Film | My test, drift left in | My test, drift taken out |
|---|---|---|---|
| close up | 0.10 | 0.101 | 0.096 |
| zoomed out ×4 | 0.12 | 0.117 | 0.112 |
| zoomed out ×16 | 0.13 | 0.130 ± 0.003 | 0.122 ± 0.002 |

  A second method, which follows the ripples the fluid makes by itself, gives 0.099 and 0.109 for the first two. The third was too noisy that way to be useful.
- **Source:** own calculation. The film's method is in `src/srd3.cpp` (mode `shear`).
- **Fix:** change the labels to 0.10, 0.11 and 0.12. The table in the sources sheet needs the same change.
- **Weight:** light. The point of the scene, that the number changes as you zoom out and then changes again, stays true.

## What was checked and held up

| Time | Claim or picture | Result |
|---|---|---|
| 0:07 | A drop holds over a billion trillion molecules | Right. A small drop (0.05 mL) holds 1.7 billion trillion. |
| 0:26 | Water needs two numbers: how heavy, how sticky | Right for a flow like this one. 1 kg per litre and 1 mPa·s are correct. |
| 0:41 to 0:52 | Rules of the fake water; 4.6 million grid points | Right. The rule table keeps the number of dots and their total push, and the grid has 4,608,768 points. |
| 0:58 to 1:07 | Arrows averaged over 16, 256 and 4,096 grid points | Right. They are plain averages of a single moment, with no hidden smoothing. |
| 1:19 to 1:47 | Three different worlds give the same whirlpools, "to nearly the same rhythm" (0.21, 0.21, 0.19) | Right. My own small solver of the water equation gives 0.19 for the same layout. The clock correction for the grid is the standard one, and the film says so on screen. |
| 1:58 to 2:05 | Average 100: ten times smaller; a million: a thousand times smaller | Right. |
| 2:08 to 2:19 | Collisions can only pass the push on; what is left is how much stuff and where it is going (and energy) | Right. The total arrow stays the same in every frame. |
| 2:27 to 2:36 | Honey: thousands of times stickier, 1.4 kg per litre, "about 10,000 times more", no whirlpools | Right. Measured honey is 14 Pa·s at 20 °C and 10.7 at 22 °C, and weighs 1.42 kg per litre. At the same speed the flow is far too slow and sticky for whirlpools. |
| 2:45 to 2:52 | Kadanoff 1966, Wilson 1971, Nobel Prize 1982; the name comes from 1940s electron theory | Right. |
| 2:55 to 3:21 | Three magnets one percent apart; votes of nine; the warm one turns to noise, the cool one to a single answer, the middle one keeps its look | Right. The patches in the warm and cool magnets are about 57 and 18 atoms across in theory, so blocks 81 atoms wide should wash them out, as shown. The film's energies match the exact solution. |
| 3:22 to 3:29 | Most differences fade, a few grow | Right. This is the core of the method. |
| 3:33 to 3:45 | Stokes 1845; about sixty more years until atoms were accepted; "He didn't need them" | Right. It is 63 years to Perrin's 1908 experiments. Stokes deliberately avoided relying on molecules. |
| 3:49 to 3:57 | The trick fails in a gap about three molecules wide, about 1 nanometer | Right. The review the film cites says water keeps its normal stickiness down to about 1 nanometer, or three layers. |

## Acceptable simplifications

- **0:43, "each dot hops one step".** In this version of the model some dots also rest on their grid point for a tick.
- **0:26, "just two numbers".** The ripples on the surface also depend on gravity and surface tension.
- **1:41 to 1:51.** All three flows are flat (two-dimensional). The film says so on screen.
- **3:33, Stokes.** Navier had written the same equation in 1822, and he did start from molecules. The label at 1:41 names both.
- **3:38, "the last serious doubters".** The chemist Wilhelm Ostwald gave in after Perrin's experiments. The physicist Ernst Mach is usually said never to have been fully convinced.
- **2:57, the magnets.** The atoms only point up or down. The caption names the model.

## Could not verify

- Nothing that affects the film. The link in the sources sheet for honey does not give a plain stickiness value; source 4 below does and would be a better reference.

## Sources opened

1. [Bocquet and Charlaix, Nanofluidics, from bulk to interfaces](https://arxiv.org/pdf/0909.0628)
2. [Lamura and Gompper, flow around a cylinder with multi-particle collisions](https://arxiv.org/abs/cond-mat/0110148)
3. [Dubrulle 1988, Reynolds number of lattice gases](https://content.wolfram.com/sites/13/2018/02/02-5-5.pdf)
4. [Anton Paar: measured viscosity and density of flower honey](https://wiki.anton-paar.com/en/flower-honey-blended)
5. [Nobel Prize in Physics 1982, press release](https://nobelprize.org/prizes/physics/1982/press-release)
6. [In memory of Leo P. Kadanoff](https://arxiv.org/pdf/1609.02719)
7. [History of the renormalization group, San José State University](https://sjsu.edu/faculty/watkins/RGhist.htm)
8. [Dictionary of Scientific Biography: Stokes](https://mathshistory.st-andrews.ac.uk/DSB/Stokes.pdf)
9. [Stanford Encyclopedia of Philosophy: modern atomism](https://plato.stanford.edu/archives/fall2006/entries/atomism-modern/)
