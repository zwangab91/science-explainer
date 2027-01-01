# Turbulence: sources and accuracy

Film: "Turbulence: why is stirred milk still unsolved?" Every flow in it (milk, dye, rings, bright threads) is computed, not an artist's drawing and not footage. The three spirals in the Kolmogorov scene are a diagram.

## Claims and where they come from

| In the film | Evidence |
|---|---|
| Feynman: very old, and not solved | [Feynman Lectures, vol. I, chapter 3](https://www.feynmanlectures.caltech.edu/I_03.html): the analysis of "circulating or turbulent fluids", which nobody can do "from first principles and the properties of water" |
| Reynolds let dye into water in a glass pipe, 1883 | O. Reynolds, Phil. Trans. R. Soc. 174, 935 (1883), the work the paper in the next row starts from |
| In a pipe the balance tips near a Reynolds number of 2,000 | [Avila et al., Science 2011](https://homepages.warwick.ac.uk/staff/D.Barkley/Research/Papers/Science2011Avila.pdf): 2,040 ± 10. Below it disturbances eventually die; above it they can spread. A very smooth, undisturbed pipe can stay calm far above this, which is why the film says a wobble *can* grow |
| Two rings crash and break into smaller and smaller swirls | Experiments and simulations by [McKeown, Ostilla-Mónico, Pumir, Brenner and Rubinstein](https://arxiv.org/abs/1908.01804) (Science Advances 2020) |
| "Big whirls have little whirls…" | L. F. Richardson, Weather Prediction by Numerical Process (1922), p. 66; see [Lynch](https://maths.ucd.ie/~plynch/Dream/Book/CHAP02.pdf) |
| The rule: Navier–Stokes equation, 1822 to 1845 | Navier 1822, Stokes 1845 |
| About a billion points for a stirred glass | Kolmogorov's estimate: points ≈ Re^(9/4). 7 cm across, 15 cm/s, water: Re = 10,500, giving 1.1 billion. An order-of-magnitude figure |
| About 10^16 points for an airliner | [Spalart 2000](https://cfd.spbstu.ru/agarbaruk/doc/2000_Spalart_Strategies%20for%20turbulence%20modelling%20and%20simulations.pdf), table 1 (airliner or car). A rough, widely quoted estimate |
| Biggest turbulence simulation so far: 35 trillion points | [Oak Ridge National Laboratory, 2026](https://www.ornl.gov/news/frontier-simulations-test-turbulence-theories-record-35-trillion-grid-points). 10^16 / 3.5×10^13 = 286, "about three hundred times too small". It is the record for direct simulations of turbulence, not for all flow simulations: a [2025 simulation of rocket exhaust](https://arxiv.org/abs/2505.07392) used 200 trillion points |
| Averaging leaves one unknown too many | The closure problem: averaging the equation leaves the average push of the swirls (Reynolds stress); its own equation holds a still higher average, and so on. Three steps are drawn; the chain does not end |
| Kolmogorov 1941: 8 times smaller, half as fast | Speed difference across a distance r grows as r^(1/3), and 8^(1/3) = 2. It applies between the largest and the smallest swirls only |
| It holds in tides, wind and the lab | [Grant, Stewart and Moilliet 1962](https://www.cambridge.org/core/journals/journal-of-fluid-mechanics/article/turbulence-spectra-from-a-tidal-channel/AFFA9E09796500E668F411DCA7C26E07) (tidal channel); overview in [McComb](https://arxiv.org/abs/2403.13962) |
| Rare violent bursts break the simple rule | "Intermittency": [Yeung, Sreenivasan and Pope 2018](https://tcg.mae.cornell.edu/pubs/Yeung_SP_PRF_18.pdf); the 2026 Oak Ridge result finds the corrections stronger than commonly assumed |
| Million-dollar prize; several AI-built proofs claimed in 2026 | Status checked 1 January 2027. Announced proofs: OpenAI, 8 September 2026 (with a smooth outside push); Alpöge and Buckmaster, 20 November 2026 (no push; [paper and data](https://github.com/tristanbuckmaster/navier-stokes), numerical data since published; see [Tao](https://terrytao.wordpress.com/2026/11/20/unforced-euler-singularity-unforced-navier-stokes-singularity-and-the-generalized-riemann-hypothesis/)); OpenAI, released 31 December 2026 (no push, said to survive small changes of the starting flow; [list](https://github.com/openai/math), [report](https://officechai.com/ai/openai-ends-2026-with-claims-on-navier-stokes-blowup-cosmic-censorship-and-the-grand-riemann-hypothesis/)). Lei and Ren (Fudan University) have also posted their own proofs for the case with a push: a [simplified proof](https://arxiv.org/abs/2611.41379) of the September result and a [stronger version](https://arxiv.org/abs/2612.23519). None of these has passed peer review, and no prize has been awarded ([review of the first two](https://arxiv.org/abs/2612.09131), [Clay Institute](https://www.claymath.org/millennium/navier-stokes-equation/)). "Flows designed to break" fits all of them. **The dated caption can go out of date: check it before publishing.** |
| Milk would need years to spread through still tea | Time ≈ distance² / 2D. Milk is white because of its protein clusters (casein micelles) and fat droplets. The clusters spread at D ≈ 2.2×10^-12 m²/s in water at 20 °C ([measured, 2026](https://pubs.rsc.org/en/content/articlehtml/2026/cp/d5cp04216j); the Stokes-Einstein formula for a radius of 100 nm gives 2.1×10^-12). Over half the glass (3.5 cm) that is about 9 years, or about 4 years in tea kept at 60 °C. Fat droplets are slower still. Dissolved milk sugar and salts (D about 5×10^-10 to 1.5×10^-9) need about 5 to 14 days over 3.5 cm and 4 to 13 weeks over the full depth. "Perfectly still" also means no warming or cooling currents and no sinking |

## How the pictures were computed

One program (`lbm.cpp`) solves the motion of water in three dimensions by the lattice Boltzmann method, a standard way of solving the Navier–Stokes equation. Dye and milk are millions of tracer points carried by the flow.

| Flow | Settings |
|---|---|
| Milk poured into tea | Glass 70 mm wide, tea 87.5 mm deep, stream about 5 mm wide at 35 cm/s, water's real viscosity, milk 3% heavier than the tea. Grid step 0.44 mm |
| Second pour | The same, with the stream moved 0.22 mm |
| Stirring | A round steel rod 6 mm thick going round 1.4 times a second on a 17 mm circle, starting from the end of the first pour |
| Reynolds's pipe | Reynolds numbers 500 and 4,500 (9 times the speed), pipe 9 widths long, both with the same round bump on the wall near the start, standing 0.3 of the pipe's width high. A smaller bump (0.13) made waves that had not yet broken up at the end of the computed pipe |
| Crashing rings | Ring strength divided by viscosity: 3,000; small random dents on both rings |
| Turbulence box | Random large swirls left to break up on their own |

Checks on the solver, using the standard test for turbulence programs (a pattern of swirls that breaks down by itself, the Taylor-Green vortex at Reynolds number 1,600). The reference answer, from 512³-point calculations, is that friction peaks at about 0.0129 near time 9.

| Run | Peak friction | Time of the peak |
|---|---|---|
| 64³ points, exactly as used in the film | 0.0113 | 9.0 |
| 64³ points, without the small-swirl correction | 0.0121 | 9.0 |
| 128³ points, without the small-swirl correction | 0.0118 | 9.0 |

So the timing is right and the strength comes out about 6 to 12% low, as expected on grids this coarse. The film shows shapes and events from these flows. It does not quote any number from them.

## Simplifications to know about

- **The grid is coarser than the finest swirls** in the glass, the fast pipe and the late rings. Motion smaller than the grid is drained away by a standard correction (Smagorinsky, constant 0.1). The film makes this very point: catching every swirl in a stirred glass takes about a billion points, and ours has 5 million.
- The tea level does not rise during the pour, the surface is flat, and there is no splash. The stream above the surface and the small ripples are drawn, not computed.
- Milk is treated as a heavier liquid that does not spread by itself. Light in the tea and milk is a simplified model of real scattering.
- The rod is moved by the program; the stirring in the last scene is shown at half speed, the pour 4 times slower and then 12 times slower.
- "The average" is the average of both pours, nearby moments and all directions round the glass, then smoothed by about 3 mm. It is a stand-in for the average of very many pours.
- In the Kolmogorov scene the three spirals are a diagram. Their sizes (1, 1/8, 1/64) and rim speeds (1, 1/2, 1/4) are drawn to scale.
- The bright threads in the turbulence box show where the water spins fastest, compared with the average spin at that moment. "The most violent spots" uses a higher cut-off.
- Engineers' "best guess" stands for turbulence models. They can stop the chain at the first or second unknown; the film stops it at the third only to show the idea.
- "Every wobble dies" when slow: true for a pipe below a Reynolds number of about 2,000. Some wobbles grow for a while first.
