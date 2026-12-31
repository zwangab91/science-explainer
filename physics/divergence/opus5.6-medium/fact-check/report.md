# Fact-check: Divergence

Film: `<project files>/divergence/Divergence.mp4` (3:59). Checked 2026-12-31 against the captions, frames taken from the film, the film's own source code and data, my own recalculation by other methods, and the sources listed at the end.

## Verdict: no correction needed

I found no error in the narration, the numbers, the labels, the arrows or the physics. The hard parts are right: spreading arrows with zero divergence, a warming gas with divergence but no spring, and a magnet whose lines all come back through its inside. There is one optional improvement.

## Optional improvement

**3:38 to 3:43 and 3:47 to 3:51, two captions that carry a needed condition are faint.**
- The voice says "There was nothing else to know" (3:41). That is true only for a smooth flow that dies away far off, because a flow inside a container also needs to be known at its walls [3]. The caption says so, but it is small, grey, at the very bottom, and glowing specks cross it.
- The voice says "Divergence is what comes out of a tiny box, minus what goes in" (3:47). The caption adds "for a tiny box, divided by its size", which is the part that makes it a true definition [2]. It is small and grey on murky water.
- Suggested change: white text, about 34 to 36 px, with a soft dark patch behind it, as the film already does for the word "divergence" at 1:22.
- Weight: small. Nothing is wrong. The words are there, but many viewers on a phone will miss them.

## What was checked and held up

| Time | Claim or picture | Result |
|---|---|---|
| 0:01 to 0:15 | Swirling water, one hidden drain | The film's flow has zero divergence at 2,000 random spots away from the drain (largest value 0.0000001, which is rounding) |
| 0:24 to 0:38 | First box: about as many specks out as in (45 in, 48 out at 0:38) | My flow calculation expects 45 each way by the end; the film's run ends at 48 and 49. Random specks explain the difference |
| 0:41 to 0:51 | Drain box: 49 in, 13 out at 0:51 | My calculation expects 60 and 18 by the end; the film's run ends at 54 and 16. Within normal chance |
| 0:54 to 1:12 | "Missing" reads 0.0, then 5.0 liters a second in every smaller box | I summed the flow through the walls of all 11 boxes with a different method: 0.0, then 5.0 ten times. The amber (out) and blue (in) arrows point the right way in the frames I looked at |
| 1:14 to 1:25 | Zeros everywhere, a minus at the drain; "divided by the size of the box" | Right, and the textbook definition [2] |
| 1:25 to 1:33 | More out than in, a spring; more in than out, a drain; even, zero | Right [1] |
| 1:34 to 1:45 | Heated air: 96% left at 74 °C, 92% at 88 °C, 89% at 102 °C, 87% at 110 °C | I get 96.0, 92.2, 88.8 and 87.0%, starting from 60 °C. Heated air expanding and some escaping is right [6, 7] |
| 1:45 to 2:15 | Spreading water, zero divergence; big side slow, small side fast; 98 in, 96 out at 2:13 | The outer wall is exactly 4 times larger and the water there exactly 4 times slower. I expect about 102 specks each way; the film's run ends at 105 and 105. A textbook proves the zero for this kind of field [2] |
| 2:15 to 2:26 | Twice as far: 4 times the area, a quarter of the speed | Right, for half spheres above the bed too |
| 2:27 to 2:38 | Electric push four times weaker at twice the distance; "Nothing flows" | Right [2]. Arrow lengths follow it |
| 2:39 to 2:47 | Plus is a spring, minus is a drain, zero between | Flow of field through the three boxes: plus one, minus one, zero |
| 2:47 to 3:03 | Magnet: 36 lines out and 36 in, then 6 and 6, then 3 and 3 | I rebuilt the field from two charged end discs instead of the film's current loops. The film's lines follow my field to within 0.1 degree, outside and inside the bar. The counts are right, and all 36 lines that enter the first box do so inside the magnet, as the voice says |
| 3:01 | "Nobody has ever found a magnetic spring" | Right as of October 2026: a few odd events since 1973, none confirmed [4, 5] |
| 3:05 to 3:14 | Gradient, curl and divergence side by side | Right; the paddle wheel's arrow agrees with the way the water turns it |
| 3:15 to 3:43 | Two maps are enough to rebuild the flow | I rebuilt it myself by adding up the two maps square by square. At 200 random spots the result is within 0.01% of the top speed. Springs sit on hills and drains in pits, as drawn |

## Acceptable simplifications

- The pond is shown at 4 times real speed, and the spring is sped up too. Both are said on screen.
- The pond's level would sink slowly. At 5 liters a second, a pond 20 m across loses about 1 mm a minute, so nothing would be visible.
- "So the drain is in the other half" (1:00) assumes there is only one drain, which is how the film sets it up.
- The balloon is heated evenly and stays full. Real balloons also leak hot air through the top and the fabric [6].
- The two-map scene is flat. In three dimensions the "where it spins" map needs an arrow at each spot, not only a colour.
- "Any flow, as messy as you like" (3:17) needs the condition in the caption at 3:38 (see the optional improvement).

## Could not verify

- The speck runs themselves are not in the saved source package, so I compared the counts with the expected averages and did not replay them speck by speck.
- 60 °C and 110 °C are the maker's own round figures. The balloon handbook gives no temperatures [6]; another source names about 120 °C [7], so 110 °C is reasonable.

## Sources opened

1. OpenStax, *Calculus Volume 3*, section 6.5, Divergence and Curl: https://openstax.org/books/calculus-volume-3/pages/6-5-divergence-and-curl
2. OpenStax, *Calculus Volume 3*, section 6.8, The Divergence Theorem (divergence as "net rate of outward flux per unit volume"; Example 6.80, zero divergence of the inverse-square field away from the charge): https://openstax.org/books/calculus-volume-3/pages/6-8-the-divergence-theorem
3. R. Fitzpatrick, University of Texas, lecture on Helmholtz's theorem (a field that is zero at infinity is fixed by its divergence and curl): https://farside.ph.utexas.edu/teaching/em/lectures/node37.html
4. Particle Data Group, *Magnetic Monopoles*, 2024 ("no confirmed observations of exotic particles possessing magnetic charge"): https://ccwww.kek.jp/pdg/2024/reviews/rpp2024-rev-mag-monopole-searches.pdf
5. V. A. Mitsou, *Magnetic monopoles: from Dirac to the Large Hadron Collider*, version of 11 October 2026 ("in spite of extensive searches they are yet to be found"): https://arxiv.org/pdf/2605.02869
6. FAA, *Balloon Flying Handbook*, chapter 2: https://www.faa.gov/regulations_policies/handbooks_manuals/aviation/Balloon_Flying_Handbook_FAA-H-8083-11B/bfh_chapter_2.pdf
7. C. Woodford, *How hot-air balloons work*: https://www.explainthatstuff.com/how-hot-air-balloons-work.html

The calculations are in `scripts/divergence/`.
