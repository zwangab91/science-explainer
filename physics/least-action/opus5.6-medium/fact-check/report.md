# Fact-check: Least Action

Film: `<project files>/least-action/Least Action.mp4` (3:52). Checked 2026-12-31 against the captions, frames every 2.5 s, close-ups and an independent recalculation.

## Verdict: needs one small on-screen fix (a scale bar). The narration is right.

## Real error
**3:07 to 3:16: the scale bar in the zoom on the ball's path has the wrong length**

- **Shown:** during the held close-up (about 3:10 to 3:14) the bar is labelled "10^-16 m, far smaller than a proton".
- **Why it is wrong:** at that zoom the bar is really 3.6 x 10^-17 m long. The bar never changes length while the label jumps to the nearest power of ten, so it can be wrong by up to about three times either way. A viewer who compares the bar with the line "this far away, the arrow is reversed" reads 0.9 x 10^-16 m. The correct distance is 3.3 x 10^-17 m.
- **Source:** derived here. A sideways bulge of size a adds pi^2 m a^2 / 4T to the action. Setting that equal to pi times hbar, with a 150 g ball and 1.2 s, gives a = 3.28 x 10^-17 m. The film's own constant is the same, so only the bar is off.
- **Also:** at about 3:08 the bar reads "a hair, 10^-5 m". A hair is nearer 10^-4 m.
- **Fix:** in `s_end.py`, function `thread(t)`, draw the bar at the true length of the power of ten printed beside it, so it stretches as the camera zooms. Or print the real value, "4 x 10^-17 m". Move "a hair" up one step.
- **Weight:** minor. The spoken line, "less than the width of a proton", is true either way.

## What was checked and held up
| Time | Claim or picture | Result |
|---|---|---|
| 0:13 | The bent path is the fastest | Correct. The drawn bend gives a ratio of sines of 1.333, the value for water. |
| 0:42 | Lifeguard times 14.0, 12.4 and 12.9 s | Recalculated: 13.98, 12.45 and 12.87 s. Correct. |
| 1:07 to 1:21 | Scores 2.25, 1.21 and 2.25 for a 150 g ball, 6 m, 1.2 s | Recalculated: 2.250, 1.211 and 2.250. Correct. |
| 1:33 | Feynman in the 1940s from a clue by Dirac, 1933 | Correct [1, 2]. |
| 1:45 | The arrow turns about two million times a metre | 1.8 million in air, 2.4 million in water. Correct. |
| 1:56 to 2:15 | Arrows cancel on the slopes and add at the bottom | Correct [2]. |
| 2:36 | Scrape strips off a mirror and light appears | Correct. This is how a grating works. |
| 2:49 | CD tracks 1.6 thousandths of a millimetre apart | Correct [3]. Colours leave at 16, 19 and 24 degrees, with red furthest out, as drawn. |
| 3:01 | Works with molecules of two thousand atoms | Correct [4]. |
| 3:20 | The score only has to be level | Correct. |

## Acceptable simplifications
- "Nearly every law of physics we know can be written this way" is true of the fundamental laws. Friction and similar everyday laws need more work.
- Fringe patterns are simulated. The film says so on screen.
- The arrow picture for light treats a photon like a simple clock hand, as Feynman's own popular account does.

## Could not verify
Nothing that matters to the film's claims.

## Sources opened
1. Feynman 1948, Caltech record: https://authors.library.caltech.edu/records/9h858-5hv71
2. MacKenzie, Path Integral Methods and Applications: https://arxiv.org/pdf/quant-ph/0004090
3. CD standard ECMA-130, section 11.3: https://www.ecma-international.org/wp-content/uploads/ECMA-130_2nd_edition_june_1996.pdf
4. University of Vienna on the 2,000-atom result: https://quantum.univie.ac.at/news/details-news/news/2000-molecules-exist-at-two-places-at-once/
