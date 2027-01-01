# Fact-check: Curved Surfaces

Film: `<project files>/curved-surfaces/Curved Surfaces.mp4` (4:47). Checked 2027-01-01 against the captions, frames taken from the film, the film's own source code and accuracy sheet, my own recalculation by other methods, and the sources listed at the end.

## Verdict: no correction needed in the film

Every spoken claim, label and number on screen holds up, including Gauss's theorem, the maps, the ant's walk and the light triangle. One thing behind the scenes is wrong: the pizza numbers in the accuracy sheet. The program that bent the slice has a flaw, so the sheet should be fixed before it goes into the public repo. The pictures themselves can stay, for the reason given below.

## Fix in the accuracy sheet: the pizza numbers

**What it says.** A slice 5 mm thick with a stiffness of 1.1 MPa hangs 12.3 cm when flat and 1.3 cm when curled. "A test strip agreed with the beam formula within 3%."

**Why it is wrong.** The film's sheet program stores bending in the folds between triangles. On the pizza's fan-shaped mesh that makes the slice 31% too stiff along its length and 32% too soft across it, and a finer mesh does not cure it. It also gets the link between the two bends backwards: a sheet bent down along its length should curl up slightly across it, and this program makes it curl the other way (it behaves like a material with a Poisson ratio of about -0.25, where 0.3 was asked for). The test strip was narrow and had a different mesh, so it could not show either flaw.

**What the same slice really does.** I solved the same slice as one smooth sheet, with no mesh. When I gave my sheet the wrong kind of bending on purpose, it reproduced what the film's program gives on a mesh of equal triangles, so the cause is clear.

| | Accuracy sheet | Correct for 5 mm, 1.1 MPa | Correct for 2.5 mm, 11 MPa |
|---|---|---|---|
| Flat, tip hangs | 12.3 cm | 13.9 cm | 12.0 cm |
| Curled, edges up 3 cm | 1.3 cm | 4.5 cm | 1.2 cm |
| Curled and pushed with 0.13 N | 5.9 cm | 10.3 cm | 5.5 cm |

**Why the film can stay.** The last column shows that the shapes on screen are right, to within half a centimeter, for a slice of the same weight with a thinner and stiffer base. The caption "Shape and stretch calculated for a 71 gram slice" names only the weight. The lesson does not change either: with any of these values, curling the crust lifts the tip by most of its droop, and the push stretches the raised edges (by about 1.5% in the 5 mm slice) while the middle is squeezed.

**Suggested text for the sheet.** "The shapes match a 71 gram slice, 23 cm long, with a base that acts like a sheet 2.5 mm thick with a stiffness of about 11 MPa. The film's mesh program was run with 5 mm and 1.1 MPa, but its bending is inaccurate; an independent calculation with those inputs gives 13.9 cm flat and 4.5 cm curled." Also remove the sentence about the test strip, and change "stretch about 1%" to "about 1 to 2%".

**Weight:** small for viewers, but it matters for anyone who reruns the code.

## What was checked and held up

| Time | Claim or picture | Result |
|---|---|---|
| 0:03 to 0:12 | Flat slice droops, curled slice comes back up | Right, and measured with paper: a small curl makes a drooping sheet "almost straight" [3] |
| 0:18 | "Found almost two hundred years ago" | Gauss's paper is from October 1827, 199 years ago [1] |
| 0:36 to 0:55 | 59° + 59° + 62° = 180° on paper; every length and corner the same on the tube | Measured on my own rolled sheet: same sides to 0.00001 cm, same corners, sum 180.0000° |
| 1:04 to 1:41 | Gauss's number is the biggest bend times the bend straight across it; above zero for a ball and egg, below zero for a chip, zero for a tube | Gauss's own definition and signs [1]. The colored arcs follow the right directions |
| 1:42 to 1:58 | Bending without stretching never changes the number, "not at any point"; he named it the remarkable theorem | Right. His article 12 says "the remarkable theorem" and "in each point remains unchanged" [1] |
| 1:44 to 1:58 | Labels -1.00, -0.48 and -0.15 stay put while the surface twists | I get -1.000, -0.485 and -0.151 at four stages, using only lengths measured on the surface. A line drawn on it keeps its length to six decimals |
| 1:59 to 2:33 | Pizza: easier to bend than to stretch, curl across means straight along, forcing the tip stretches the raised edges | Right. Researchers explain the pizza slice with the same theorem [2], and my calculation puts the stretch on the raised edges |
| 2:34 to 2:42 | Tape measure, grass, wavy roof | Same effect; the papers name the tape [2] and grass leaves [3] |
| 2:43 to 2:55 | Orange peel cannot lie flat unless it rips or stretches | Follows from the theorem |
| 2:58 to 3:03 | Mercator stretches more and more to the north and south; orange circles equal on the globe | Right. At 60° a circle is twice as wide and twice as tall, as drawn |
| 3:04 to 3:14 | Greenland looks about as big as Africa; Africa is 14 times bigger | 1.06 times Africa's area on the map. True ratio 13.8 from the outlines, 14.0 from published areas [5] |
| 3:15 to 3:25 | Sizes right means shapes wrong; no flat map keeps both | "No map can be both equal-area and conformal" [4]. The stretched circles on the second map have the right proportions and equal areas |
| 3:25 to 3:54 | Three equal straight walks with square turns bring the ant home; 270°; impossible on flat paper | Right. The same walk on paper ends one full side away from home |
| 4:03 to 4:12 | Riemann, Gauss's student, 1854; Einstein sixty years later, 1915 | Right; 61 years [6] |
| 4:12 to 4:24 | Three light beams around the Sun add up to slightly more than 180°; "less than a thousandth of a degree" | Exact calculation for the distance drawn: 2.6 arcseconds, 0.0007°. The beams bulge the right way |

## Acceptable simplifications

- "The ant would never notice" (0:54) is true for anything it measures nearby. An ant that walked all the way around a closed tube would return to its start.
- "Just like the triangle on the ball" (4:22) is right about the sum, not about the cause. Space outside the Sun curves like a saddle, and the extra angle appears only because the beams go around the Sun [7]. A triangle beside the Sun would add up to slightly less than 180°. Half of the bending also comes from curved time rather than curved space [8]. The film says "space and time" just before, so this is fine for a general audience.
- "The number has to stay close to zero" (2:06) is approximate, since dough stretches a little. The word "close" covers it. A slice that is too long or too soft still flops even when curled [2].
- The theorem needs a smooth surface. Crumpled paper with sharp creases is outside it.
- Each of the eight orange strips must also stretch a little to lie flat, so "only because it ripped" is approximate.

## Could not verify

- How stiff a real slice is. I found no measurement to compare with the chosen value. The film does not claim one.
- Nobody has measured the three angles of such a light triangle. A mission built on that triangle was proposed [9]. Single beams passing the Sun have been measured to about 0.01% [8].

## Sources opened

1. C. F. Gauss, *General Investigations of Curved Surfaces* (1827 paper and abstract, English translation), articles 8, 12 and 20: https://math.dartmouth.edu/~doyle/docs/102.2020/sources/gauss_surfaces.pdf
2. Taffetani, Box, Neveu and Vella, "Limitations of curvature-induced rigidity" (2019): https://arxiv.org/abs/1907.09414
3. Pini and others, "How two-dimensional bending can extraordinarily stiffen thin sheets", *Scientific Reports* (2016): https://pmc.ncbi.nlm.nih.gov/articles/PMC4939595
4. J. P. Snyder, *Map Projections: A Working Manual*, US Geological Survey (1987), excerpt: https://www.oc.nps.edu/oc2902w/maps/synder.pdf
5. *Scientific American*, "Africa Is Way Bigger Than You Think" (30.4 and 2.2 million square km): https://www.scientificamerican.com/article/africa-is-way-bigger-than-you-think/
6. American Physical Society, "Riemann's classic lecture on curved space": https://www.aps.org/apsnews/2013/06/riemanns-curved-space
7. Gibbons and Werner, "Applications of the Gauss-Bonnet theorem to gravitational lensing" (2008): https://arxiv.org/abs/0807.0854
8. C. M. Will, "The 1919 measurement of the deflection of light" (2014): https://arxiv.org/abs/1409.7812
9. The LATOR mission proposal: https://arxiv.org/abs/gr-qc/0311020

The calculations are in `scripts/curved-surfaces/`.
