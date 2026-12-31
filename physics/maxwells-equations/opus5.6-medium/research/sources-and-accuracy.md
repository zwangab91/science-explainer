# Maxwell's Equations: sources and accuracy

The film asks one question: what is light? Its answer: a ripple in electricity and magnetism, each stirring up the other. The clue was a speed hidden in a tabletop measurement of 1856.

## What was calculated from first principles

Every field picture is computed, not drawn by hand. The code is in the rebuild package (`src/phys.py`, `src/film.py`).

| Picture | How it was made | Check |
|---|---|---|
| Ripple from the shaken charge | Exact field of a moving charge (Liénard and Wiechert). Lines are followed by the rule that a line keeps its angle in the charge's own rest frame | Direction agrees with the exact field to 0.003° at worst |
| The same field against the equations | Derivatives of E and B taken numerically at random points in empty space | Rule 3 (Faraday) and rule 4 (with Maxwell's piece) hold to 2 parts in 100,000; electric field lines neither start nor end in empty space, to 2 in 10,000 |
| Magnet loops, whole and cut | Exact flux of two or four charged-disc faces; each loop is a contour of the flux, so all loops close | Inside the magnet the lines run south to north |
| Electric arrows, plus to minus | Exact flux lines of two opposite charges | Start on plus, end on minus |
| Ring around a wire and in the gap | Rule 4 with and without Maxwell's piece | Directions follow the right-hand rule |
| Voltage kick in the coil, rule 3 | Ring direction from the rate of change | Opposes the change (Lenz) |
| The division | √(k_e / k_m), with CODATA 2022 constants: 8.98755 × 10⁹ and 1.00000 × 10⁻⁷ | 299,792,458 m/s |

## Facts and where they come from

| In the film | Source |
|---|---|
| Two German physicists (Wilhelm Weber and Rudolf Kohlrausch, 1855 to 1856) charged a jar, measured part of its charge by electric push, and sent the rest through a coil to kick a magnet | A. K. T. Assis, [On the first electromagnetic measurement of the velocity of light by Wilhelm Weber and Rudolf Kohlrausch](https://www.ifi.unicamp.br/~assis/Weber-Kohlrausch(2003).pdf) |
| "They only needed it to see the table", and "The only use made of light in the experiment was to see the instruments" | Maxwell, *A Dynamical Theory of the Electromagnetic Field* (1865), [Part VI](https://en.wikisource.org/wiki/A_Dynamical_Theory_of_the_Electromagnetic_Field/Part_VI). His words, checked against the text |
| Weber and Kohlrausch's number as Maxwell used it: 310,740 km/s. Fizeau's measured speed of light: 314,858 km/s | Same paper, same part. Fizeau's own 1849 paper gives 70,948 leagues, about 315,300 km/s, so the film labels the figure "as Maxwell quoted it". Weber's own constant, 439,450 km/s, is √2 times larger because of his definition; 439,450 / √2 = 310,738 |
| Modern value 299,792 km/s | Exact since 1983, because the metre is now defined from it |
| Four rules | Maxwell's own list was longer (20 equations in 1865). The four used today are Oliver Heaviside's form of 1884 to 1885. [History](https://en.wikipedia.org/wiki/History_of_Maxwell%27s_equations) |
| Maxwell's added piece | Introduced in *On Physical Lines of Force* (1861 to 1862) and used in 1865. On how it should be worded: [M. Kitano, 2023](https://ar5iv.labs.arxiv.org/html/2311.15877) |
| Hertz's spark across a room, 1886 to 1888 | [University of St Andrews biography](https://mathshistory.st-andrews.ac.uk/SH/hertz_heinrich_sh.pdf); [historical study, 2020](https://doi.org/10.1007/s00407-020-00260-1) |
| Radio, Wi-Fi, colours, X-rays by number of shakes a second | FM about 100 million, Wi-Fi 2.4 to 7 billion, visible light 400 to 790 trillion, X-rays from about 30 quadrillion. X-rays only pass through skin well when they are fast enough: at 10 billion billion a second (41 keV), the value the film stops at, about 96% get through 1.5 mm of skin; at a tenth of that, almost none. [NIST table for soft tissue](https://physics.nist.gov/PhysRefData/XrayMassCoef/ComTab/tissue.html) |

## What was simplified

- **"Each stirs up the other."** The two fields are tied together at every point by rules 3 and 4. In a light wave far from its source they rise and fall together, not in turns. Both are ultimately produced by the shaken charge. The film shows this link one rule at a time.
- **Rule 1 and loops.** Electric arrows run from plus to minus when charges make them. A changing magnetic field makes electric loops with no charges, and the film says so when they appear.
- **The gap in the wire.** This is today's classroom argument. Maxwell reached the piece through a mechanical model, and in 1865 he still pictured a medium filling space. No medium is needed.
- **Shaken charge.** It reaches 56% of the speed of light so that the kinks are easy to see. In an ordinary aerial the charges drift far more slowly. The ripple is slowed enormously, and its brightness is raised with distance, because real ripples fade as they spread.
- **The two table-top numbers.** The film divides the strength of the electric push by that of the magnetic push, in modern units, and takes the square root. Weber and Kohlrausch measured one charge in both ways; the content is the same. Since 1983 the speed is fixed by definition.
- **The jar, the coil, Hertz's room and the printed page** are reconstructions, not photographs. The page is a new layout of Maxwell's sentence. The magnet's swing is exaggerated.
- **Hertz's ripples** are drawn as circles to show arrival; the real ones were invisible and stronger in some directions than others.
- **Starlight.** The star's shaking charge and the light's path are not to scale.
- **Not everything about light is here.** Light also arrives in packets (photons). The film says so at the end and points to our film *The Photoelectric Effect*.

## Checks on the finished film

- Length 4 min 13 s, 1920 x 1080, 24 frames a second. All 6,068 frames were scanned for frozen or stray frames; none found.
- The finished sound was transcribed by speech recognition; every line reads back as written. Loudness -14.4 LUFS, peak -0.5 dB.
- Stills from every shot were looked at. Arrow directions were checked against rules 3 and 4.
- An independent fact-check found one error, now corrected: the X-ray counter (3:41 to 3:44) stopped at 1 billion billion a second, too slow to pass through skin. It now runs to 10 billion billion. The Fizeau label (0:26) was also made more exact.

Narration: Kokoro (voice af_heart), a synthetic voice. Person under the stars: Microsoft Rocketbox avatar (MIT licence). Fonts: Cormorant Garamond, Inter (SIL Open Font License), DejaVu. Everything else, including music and effects, was made for this film.
