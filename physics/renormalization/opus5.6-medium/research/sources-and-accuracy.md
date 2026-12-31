# Renormalization: sources and accuracy

Film: "Renormalization: why we can ignore atoms". Every flow, molecule and magnet on screen is computed, not drawn.

## Claims and where they come from

| In the film | Evidence |
|---|---|
| A drop holds over a billion trillion molecules | 0.05 mL of water: 0.05 g / 18.015 g/mol × 6.022e23 = 1.7e21 |
| Water needs two numbers, how heavy and how sticky | Density (1.0 kg/L) and viscosity (about 1 mPa·s at 20 °C) are the only properties of the fluid in the incompressible Navier–Stokes equation |
| Silly toy particles can flow like water | Frisch, Hasslacher and Pomeau 1986 (the "FHP" lattice gas); a review of the method is at [Wolfram's archive](https://content.wolfram.com/sites/13/2018/02/02-5-5.pdf). Feynman's remark that a fluid's behavior "depends very little on the nature of the individual particles in that fluid" is told in [Hillis's essay](https://www.isegoria.net/?p=9613) |
| The second toy world | Multi-particle collision dynamics; flow past a cylinder in it: [Lamura and Gompper](https://arxiv.org/abs/cond-mat/0110148) |
| The number of jiggles averaged and the size of what is left | Square-root law: random part of an average of N independent terms falls as 1/√N |
| Only conserved things survive | Standard basis of hydrodynamics: mass, momentum and energy cannot relax locally. Renormalization treatment: [Forster, Nelson and Stephen 1977](https://link.aps.org/doi/10.1103/PhysRevA.16.732) |
| Honey is thousands of times stickier | Typically a few to a few tens of Pa·s at room temperature, depending on water content and temperature ([measured flower honey: 14 Pa·s at 20 °C, 1.42 kg per litre](https://wiki.anton-paar.com/en/flower-honey-blended)); water is 0.001 Pa·s. The film's label "about 10,000 times" is a round, typical value |
| Kadanoff's blocks, Wilson's method, Nobel Prize 1982 | [Nobel Prize press release](https://nobelprize.org/prizes/physics/1982/press-release) |
| Stokes 1845; atoms settled about 60 years later | [Stokes biography](https://mathshistory.st-andrews.ac.uk/DSB/Stokes.pdf); [Stanford Encyclopedia: Perrin's 1908 experiments and Ostwald's change of mind](https://plato.stanford.edu/archives/fall2006/entries/atomism-modern/) |
| Smooth-water rules work down to about 1 nanometer, three water layers | [Bocquet and Charlaix review](https://arxiv.org/abs/0909.0628): water's viscosity "keeps its bulk value down to confinements of ≈ 1 nm (typically 3 water layers)" |

## Checks on the simulations

| Simulation | Check | Result |
|---|---|---|
| Fake water no. 1 (FHP-III lattice gas) | Colliding arrangements in the rule table | 76, as in the published rule |
| | Stickiness measured in the running gas | 0.129 to 0.135 (lattice units); the simple textbook estimate is 0.102, and flat fluids are expected to come out higher at larger scale |
| Fake water no. 2 (multi-particle collisions) | Stickiness from the decay of a sideways ripple, box widths 8, 32, 128 | 0.096 ± 0.001, 0.113 ± 0.001, 0.124 ± 0.001 (film: 0.10, 0.11, 0.12). Each box's overall drift is taken out first. The first cut of the film showed 0.10, 0.12 and 0.13 because that drift had been left in; an independent fact-check found this |
| The three flows past a post | Swings while the stream crosses one post width (Strouhal number) | 0.207, 0.208 and 0.189 at Reynolds numbers of about 115, 118 and 120. The third flow's swing was still growing slightly, so its number would settle a little higher (0.192 near the end) |
| Collision close-up | Total momentum and energy before and after | Equal to 1 part in 10^15 |
| Water molecules (TIP3P-FB model) | Density | 0.990 kg/L |
| Water in a narrow gap | Layers | 3 density peaks |
| Magnets (6561 × 6561 Ising model) | Energy per atom against Onsager's exact result | 1% hotter: -1.35824 (exact -1.35825). 1% cooler: -1.46943 (exact -1.47015). Critical: -1.41382 (exact -1.41421) |

The three flows are close, not identical: the toy fluids are noisy and slightly compressible.


## Simplifications to know about

- **Toy worlds are flat (two-dimensional).** In a flat fluid the stickiness keeps creeping up slowly with scale, which is what the film's three measured numbers show. In three dimensions, as in real water, it settles to one value.
- **Dots on a grid have a known flaw:** whirlpools are carried along more slowly than the dots themselves (factor 0.345 here). The standard fix, used here, is to rescale the clock. The dye in toy world 1 is drawn with that rescaled clock.
- **The stream** is a computed flat flow at a higher speed setting (Reynolds number 600) than the dye pictures (about 120). A real stream around a post this size would be more turbulent. The dents in the surface are exaggerated, as the film says.
- **Whirlpool arrows** are shown with the average drift taken away, as labelled.
- **The magnets** are the Ising model (atoms only point up or down), not iron. The starting patches were chosen so the three look alike at first; the cooler magnet is mostly gold elsewhere. For the middle magnet I kept a sample with nearly equal gold and blue.
- "Dots collide" in toy world 2 is a group shuffle: nearby dots exchange speeds in small groups, keeping their number, total push and energy.
- In the narrow gap, the walls are smooth and only drawn as gray atoms. Water molecules are drawn slightly smaller than touching spheres so they can be seen.
- Navier wrote the same equation in 1822 starting from a picture of molecules; Stokes derived it in 1845 without one.
