# Curved Surfaces: sources and accuracy

Question: why does folding a pizza slice keep it stiff? Length 4:47, 1080p, 24 frames a second.

## What the film says, and where it comes from

| Claim | Basis |
|---|---|
| A slice curled at the crust stays up because it resists stretching more than bending | Taffetani, Box, Neveu, Vella, "Limitations of curvature-induced rigidity", EPL 2019, https://arxiv.org/abs/1907.09414 (names the pizza slice and Gauss's theorem). Also "How two-dimensional bending can extraordinarily stiffen thin sheets", Sci. Rep. 2016, https://pmc.ncbi.nlm.nih.gov/articles/PMC4939595 |
| Gauss's number is the product of the two main bends, and cannot change without stretching. He called the result remarkable | Gauss, "Disquisitiones generales circa superficies curvas", presented 8 October 1827, article 12, https://www.gutenberg.org/ebooks/36856 |
| Triangle corners add up to more than 180° on a ball | Same work, article 20 |
| Africa is 14 times bigger than Greenland | Calculated from the Natural Earth outlines used in the film: 29.99 and 2.155 million km², ratio 13.9. On the Mercator map the ratio is 0.95 |
| Riemann (1854) carried the idea to space, Einstein (1915) used it for gravity | American Physical Society, https://www.aps.org/apsnews/2013/06/riemanns-curved-space |
| Light passing the Sun bends, so three beams make a triangle with more than 180° | Bending 4GM/(c²b), confirmed since 1919. A mission built on this triangle was proposed (LATOR, https://arxiv.org/abs/gr-qc/0311020) |

## What was calculated, not drawn by eye

- **The pizza.** The shapes match a 71 gram slice, 23 cm long and 45° wide, with a base that acts like a sheet 2.5 mm thick with a stiffness of about 11 MPa. Flat, the tip settles 12.3 cm down. With the crust curled so its edges rise about 3 cm, it settles 1.3 cm down. Pushed with 0.13 N, it goes to 5.9 cm. The droop, the lift, the push and the red stretch colours all come from a simulated elastic sheet of 703 points. See "A flaw in the pizza simulation" below.
- **The paper tube.** Rolled without changing any length. Triangle side 14.534 cm flat and rolled.
- **The twisting surface.** The catenoid to helicoid family. Checked numerically: lengths change by less than 0.01%, and Gauss's number at each point by less than 0.0004. The values shown are in units where the waist is −1.
- **The maps.** Exact Mercator and Gall-Peters formulas. Greenland is moved as a rigid piece on the globe and redrawn at each latitude.
- **The ball walk.** Three quarter circles of 90°, with three 90° corners.

## A flaw in the pizza simulation

Found by the independent fact-check, then confirmed by the maker with a separate test. The film's program was run with a base 5 mm thick and a stiffness of 1.1 MPa, but its bending is inaccurate. It stores bending in the folds between triangles, and on this fan-shaped mesh that makes the slice 31% too stiff along its length, 32% too soft across it, and about three times too stiff against twisting. It also links the two bends the wrong way.

A smooth-sheet calculation with no mesh, written by the fact-checker and run again for this table, gives the tip's drop:

| | In the film | Correct for 5 mm, 1.1 MPa | Correct for 2.5 mm, 11 MPa |
|---|---|---|---|
| Flat | 12.3 cm | 13.9 cm | 12.3 cm |
| Curled | 1.3 cm | 4.5 cm | 1.3 cm |
| Curled and pushed with 0.13 N | 5.9 cm | 10.4 cm | about 5.8 cm |

So the shapes on screen are right for the thinner, stiffer slice of the same weight, which is why the pictures were kept. The largest stretch is less well matched: the film's program gives 1.2% curled and 2.0% pushed, and the correct values for the thinner slice are about 0.7% and 1.2%. Red shows where the slice stretches, and no amount is given on screen.

## Simplifications

- The slice's stiffness was chosen to give a typical floppy slice, not measured. Real slices vary, and a very soft or long one still flops at the tip.
- "The number has to stay close to zero" is approximate, because dough does stretch a little (about 1 to 2% here).
- With too much force a curled slice buckles. The push shown is about 0.13 N, below full collapse.
- The tape measure, grass and roof are illustrations, not calculated. The tape's droop is drawn.
- The orange is cut into eight strips. Each is bent flat while keeping its length and width, which is itself only approximate.
- The Gauss's-number labels describe the bends in words. The egg, ball, crisp and tube are ideal shapes.
- Light bending near the Sun is drawn hugely exaggerated and the caption says so. For beams at the distance drawn (1.75 Sun radii) the true extra is 2.6 arcseconds, 0.0007°. Nobody has built this exact triangle. The bending of single beams is what has been measured.
- Everyday gravity comes mostly from curved time, not curved space. The film says "space and time" and leaves the rest to the general relativity film.
- The ant is far larger than life compared with the ball.
