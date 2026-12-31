# The Double Slit: sources and accuracy notes

## What the film claims, and where it comes from

| In the film | Source |
|---|---|
| Single electrons land as dots, and thousands of dots form stripes | Merli, Missiroli & Pozzi, *Am. J. Phys.* 44, 306 (1976); Tonomura et al., *Am. J. Phys.* 57, 117 (1989). Both used an electron biprism, which splits the beam in two without physical slits. |
| "In one experiment, in Nebraska, about one electron a second... the next one more than fourteen thousand kilometers behind... after two hours" | Bach, Pope, Liou & Batelaan, *New J. Phys.* 15, 033018 (2013). Two real slits, each 62 nm wide and 272 nm apart, with 600 eV electrons (wavelength 50 pm). The paper gives a detection rate of about 1 per second, and a machine 1 m long. The spacing is our own calculation from those figures; see the next section. The counts 2, 7, 209, 1,004 and 6,235 in the film are the paper's own build-up frames. |
| Covering one slit changes the pattern | Same paper: a sliding mask opened one slit, the other, or both. |
| With a which-way detector the stripes go | For electrons at two slits: Frabboni, Gazzadi & Pozzi, *Appl. Phys. Lett.* 97 (2010). |
| "In 1998, physicists marked the paths of atoms so gently..." | Dürr, Nonn & Rempe, *Nature* 395, 33 (1998). Rubidium atoms on two paths in an atom interferometer, marked with microwaves. The authors report the kick was too small to explain the lost pattern. |
| "Clumps of metal. Seven thousand atoms in each." | Pedalino et al., *Nature* (2026), preprint arXiv:2507.21211. Sodium clusters about 8 nm wide, in an interferometer with three laser gratings. That is why the film says "a close cousin" of the double slit. |

## What was calculated

- **Distance to the next electron.** At 600 eV an electron moves at 14,515 km per second (with relativity included). At about one detection a second, the average gap is therefore about 14,500 km. The paper itself prints 2.3 × 10^6 m (2,300 km), which does not follow from its own rate and energy: it would need about six electrons a second. The film's first cut repeated the printed figure; this cut uses the calculated one. The gap is between *detected* electrons. Electrons that were stopped along the way are not counted, and the paper gives no rate for them. Either figure leaves the 1 m machine empty between electrons: each crosses it in about 69 billionths of a second.
- **Electron wave.** The time-dependent Schrödinger equation in two dimensions, solved on a 1024 × 1024 grid for a wave packet meeting an absorbing wall with two slits. Halving the time step changed the screen pattern by at most 0.14% of its peak.
- **Dots.** In the 3D scenes, each dot is a random draw from the calculated flow of probability through the screen. In the close-ups, dots are drawn from the ideal pattern for the Nebraska slit sizes.
- **Check on the dark bands.** They appear where the two path lengths differ by 0.50, 1.49 and 2.49 wavelengths, as expected.
- **The covered-slit test.** The same number of electrons is fired each time. 91 land in the marked band with one slit open and 11 with both open. The 11 are there because the band has a width; only its center line is fully dark.
- **Marked paths.** Without interference, the pattern is the sum of the two one-slit patterns. The "faint trace" strip uses 60% of the full stripe contrast.
- **Water.** The linear wave equation with hard walls, two slits and a steady source.

## Simplifications

- Nothing in the 3D scenes is to scale. In the Nebraska setup the stripes were only about 0.18 thousandths of a radian apart.
- The glowing sheet is a horizontal slice through the electron's wave. Its colors and brightness are chosen for visibility; no one could see it.
- The film uses ideal, full-contrast stripes. Real ones have less contrast.
- The map scene draws the 14,500 km along Earth's surface only to show its size. The electrons did not travel across the Pacific.
- When a detector finds the electron at one slit, the film shows the wave continuing from that slit alone. This is the standard rule for predicting what happens next. What it means physically is still debated, and the film says so.
- "It's a wave, and it goes through both slits" is the standard quantum description. In the Bohm (pilot-wave) interpretation the particle does take one slit while its wave takes both. It predicts the same stripes.
- The cluster's round shape and atom arrangement are illustrative.
