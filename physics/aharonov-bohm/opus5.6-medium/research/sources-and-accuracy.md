# The Aharonov–Bohm Effect: sources and accuracy notes

## What the film claims, and where it comes from

| In the film | Source |
|---|---|
| An enclosed magnetic field shifts electron stripes even though the electrons pass only where the field is zero | Aharonov & Bohm, "Significance of Electromagnetic Potentials in the Quantum Theory", *Phys. Rev.* 115, 485 (1959) |
| "Two others had published the idea ten years earlier, and hardly anyone noticed" | Ehrenberg & Siday, "The Refractive Index in Electron Optics and the Principles of Dynamics", *Proc. Phys. Soc. B* 62, 8 (1949). For the lack of reaction: B. J. Hiley, arXiv:1304.4736. Hiley also reports a possible still earlier hint by Walter Franz in 1939. |
| "Experiments soon found the shift. But doubters had a fair point. Real magnets leak." | Chambers, *Phys. Rev. Lett.* 5, 3 (1960), with a magnetized iron whisker; Möllenstedt & Bayh (1962), with tiny coils. The leakage objections and replies are summarized in the 1986 paper below. |
| The sealed ring: magnet, superconductor, copper; stripes in the hole halfway between the stripes outside | Tonomura et al., *Phys. Rev. Lett.* 56, 792 (1986). Permalloy film 20 nm thick, niobium 250 nm thick, copper 50 to 200 nm, 150 kV electrons, 4.5 K. Leakage flux was estimated at far less than h/20e. The 6 micrometer diameter is from Hitachi's page on the experiment. |
| "Physicists still argue about that" | Potential as real: Aharonov & Bohm (1959). Action at a distance: Aharonov, Cohen & Rohrlich, *Phys. Rev. A* 93, 042110 (2016). Local accounts through the source or the quantum field: Vaidman, *Phys. Rev. A* 86, 040101 (2012); Marletto & Vedral, *Phys. Rev. Lett.* 125, 040401 (2020); Saldanha, arXiv:1910.10650. |
| No push along the way | Caprez, Barwick & Batelaan, *Phys. Rev. Lett.* 99, 210401 (2007), found no time delay for electrons passing a (large) coil, which rules out the force explanations that predict one. |

## What was calculated

- **Electron wave.** The Schrödinger equation in two dimensions, solved on a 1024 × 976 grid for a wave passing two openings and a shielded, impenetrable coil. The coil's flux enters only through the potential outside it. The wave is exactly zero inside the shield.
- **The slide.** Raising the enclosed flux from zero to one flux quantum (h/e) moves a stripe steadily by one full spacing, onto its neighbor's old position. The pattern then repeats exactly, as theory requires.
- **The patch stays put.** Over the whole sweep the center of the patch moves by at most 0.014 units, on a patch about 2 units wide (root-mean-square) with stripes 0.69 apart. A run at 0.7 flux quanta agreed with the mirror image of the run at 0.3, as symmetry requires, to 0.7% of the peak.
- **Dots** are random draws from the calculated pattern.
- **Clock hands.** Each hand's extra turn is the calculated phase along its path: a quarter turn ahead on one side and a quarter turn behind on the other, for half a flux quantum.
- **Compasses.** The field of a finite coil, from the exact current-loop formula and checked against a direct Biot–Savart sum. Needles settle along the coil's field plus a weak Earth field. The violet lines are contours of the calculated flux.
- **Paper cone.** Every stage of the rolling is a true cone cut from the same flat sheet. The arrows are carried without turning. After a 90° wedge is removed they meet 90° apart.
- **Ring.** Wave fronts beyond the ring are propagated from a two-dimensional slice through the ring.

## Simplifications

- Nothing in the lab scenes is to scale. The electron's wavelength is drawn enormously too large, and no one could see the wave. Its colors are for visibility.
- The stripes return to the same pattern; the wave itself is not identical at every point, but nothing measurable differs.
- How much each arrow turns on its own path depends on a mathematical choice (the gauge). Only the disagreement when they meet can be measured. The film shows the usual symmetric choice.
- The paper cone is an analogy. It shares the key feature: nothing happens along the way, but a full loop leaves a mismatch. The electron does not move on a cone.
- An electron can be described as one wave taking both ways round. The two arrows are two parts of one electron's wave, not two electrons.
- The compass coil is lengthened until its outside field is far weaker than Earth's. A real coil always leaks a little, which is why the 1986 ring matters.
- In the 1986 experiment the superconductor lets the trapped flux take only whole multiples of h/2e, so the shift is either none or exactly half a stripe. The film shows a ring with the half-stripe shift. Other rings, with an even multiple, showed none until warmed above the superconductor's transition. The pattern was recorded with electron holography, and the stripes are drawn schematically. The ring's proportions are illustrative, not measured.
- "Nothing pushes it" refers to the magnet's field on the electron's path. The electron does scatter from the wall and the shield, as it would with the magnet off.
