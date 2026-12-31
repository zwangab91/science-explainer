# Divergence: sources and accuracy

Film: 3 min 59 s, 1920 x 1080. Question: what completes gradient and curl?

## What the film claims, and why it is true

**Counting at the walls finds the drain (0:17 to 1:13).** Water is treated as incompressible, so for any box holding only water, outflow through the walls minus inflow is zero. If the box holds a drain that removes Q, the walls show a shortfall of exactly Q, whatever the swirls do. The film's flow is built that way, not animated by hand:
- The swirling background is the curl of a vector potential, so its divergence is zero identically. It has no vertical speed at the bed or the surface.
- The drain is the exact flow into a small hole in a flat floor: speed Q/(2πr²) toward it, with Q = 5 liters a second.
- Check in `field.py`: the largest divergence anywhere away from the drain is 1.4e-7 (rounding). The half without the drain gives 0.0 L/s, the half with it 5.0 L/s missing. Each later halving in the film shows the computed number.

**Definition (1:14 to 1:25).** div v = limit of (net outflow through a tiny closed box) / (volume of the box). The voice says "what comes out, take away what goes in"; the screen adds "divided by the size of the box".

**Air in a balloon (1:34 to 1:45).** For a gas the balance is ∂ρ/∂t + ∇·(ρv) = 0. If the density is uniform and falling, ∇·v = -(1/ρ) dρ/dt, which is positive everywhere with no source. Warming from 60 to 110 °C at constant pressure leaves 333.15/383.15 = 87% of the air inside; the picture lets out exactly that share. Idealized: uniform warming, constant pressure, an envelope that stays full, sideways motion ignored. The front is cut away to show the inside.

**A spring's spreading water has zero divergence outside the spring (1:45 to 2:15).** For v = Q r̂/(2πr²) above a floor, ∇·v = (1/r²) d(r² v)/dr = 0 for r > 0. The box in the film is a wedge between two spheres, radii in ratio 1 to 2: the outer wall is 4 times bigger, the speed there 4 times lower, and the side walls are crossed by nothing. The specks follow the exact paths r³ = r0³ + 3Qt/2π. The count in the film is 105 in, 105 out.

**Shells (2:15 to 2:27).** The same flow Q crosses every shell, area 2πr² (a half sphere above the bed), so speed goes as 1/r².

**Charges (2:27 to 2:47).** Coulomb's field has the same form, so ∇·E = ρ/ε0: zero wherever there is no charge, positive on a plus charge, negative on a minus charge. Arrow lengths in the single-charge shot are proportional to 1/r². The two-charge lines are traced through the summed Coulomb fields. "Nothing flows" is said aloud, because an electric field is not a moving fluid.

**Magnet (2:47 to 3:04).** ∇·B = 0. The bar is computed as a stack of current loops, which is what a uniformly magnetized bar is equivalent to, and its lines close through the inside. Check in `magnet.py`, flux through a can around one pole: top 0.0828, side 0.3349, through the magnet -0.4177, total 0.000000. "Nobody has ever found a magnetic spring" is the state of the searches: theory allows magnetic monopoles, none has been confirmed.

**Two maps rebuild the flow (3:15 to 3:44).** Helmholtz's theorem: a smooth field that dies away far off is fixed by its divergence and curl. The film does this for real: a flow with 4 springs and drains and 5 whirls is measured, the flow is discarded, and it is rebuilt from the two maps alone. Check in `helm.py`: the rebuilt flow is within 0.02% of the top speed everywhere. The "hill" part is the downhill direction of a potential, which is the gradient; the whirl part comes from the curl.

## Conditions the voice does not say

- "Every arrow is back" and "nothing else to know" need the flow to be smooth and to die away far off (written on screen from 3:38). In a closed container, what happens at the walls is also needed.
- The boxes count the lake's water. Water already inside the drain pipe is not counted.
- The pond is shown at 4 times real speed (stated on screen at the first count). The spring shot is also sped up.
- The first box's exact flow balance is zero at any spot. The specks are random samples, so their counts differ by a few. The spot was chosen where the running counts stay within 4 of each other. The final counts are what the simulation gave.
- "The curl shows where a flow spins": curl is local spin, of a tiny paddle wheel, not travel around a circle.
- The mountain and paddle-wheel pictures at 3:05 come from our film "Gradient and Curl".

## Sources

Opened and read for this film:
- OpenStax, *Calculus Volume 3*, 6.5 Divergence and Curl: https://openstax.org/books/calculus-volume-3/pages/6-5-divergence-and-curl (divergence as "outflowing-ness"; more out than in, more in than out; ∇·B = 0)
- OpenStax, *Calculus Volume 3*, 6.8 The Divergence Theorem: https://openstax.org/books/calculus-volume-3/pages/6-8-the-divergence-theorem (flux out of a small box approaches divergence times volume)
- R. Fitzpatrick, University of Texas, lecture on Helmholtz's theorem: https://farside.ph.utexas.edu/teaching/em/lectures/node37.html (a field that goes to zero at infinity is fixed by its divergence and curl)
- Particle Data Group, *Magnetic Monopoles* review, 2024: https://ccwww.kek.jp/pdg/2024/reviews/rpp2024-rev-mag-monopole-searches.pdf ("no confirmed observations of exotic particles possessing magnetic charge")
- V. A. Mitsou, *Magnetic monopoles: from Dirac to the Large Hadron Collider*, 2026: https://arxiv.org/pdf/2605.02869 ("yet to be found")
- FAA *Balloon Flying Handbook*, FAA-H-8083-11B, chapter 2: https://www.faa.gov/regulations_policies/handbooks_manuals/aviation/Balloon_Flying_Handbook_FAA-H-8083-11B/bfh_chapter_2.pdf (heated air expands and becomes less dense). It gives no temperatures; 60 and 110 °C are our round figures.

Further reading, found but not opened:
- H. Bhatia and others, *The Helmholtz-Hodge Decomposition: A Survey*, IEEE TVCG 19 (2013): https://sdm.lbl.gov/sdav/images/publications/Bha2013a/Bhatia_TVCG2013.pdf

The derivations above are first-principles calculations and are run by the scripts named.
