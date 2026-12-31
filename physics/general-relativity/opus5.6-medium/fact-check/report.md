# Fact-check: General Relativity

Film: `<project files>/general-relativity/General-Relativity.mp4` (3:58). Checked 2026-12-31 against the captions, frames from the film, the film's own drawing code, my own calculations and the sources below.

## Verdict: passes. No real error found.

## What was checked and held up
| Time | Claim or picture | Result |
|---|---|---|
| 0:30 | A phone on a table reads 9.8 upward | Correct. Android's documentation gives +9.81 [1]. |
| 0:38 | A falling phone reads zero | Correct, "close to 0 when in free fall" [1]. |
| 0:57 | Room on Earth and room in a rocket look the same | Correct for a small room over a short time, and the film labels it so. |
| 1:20 | "The happiest thought of his life" | Correct [2, 3]. |
| 1:44 | Two planes flying due north meet at the pole | Correct. Both follow great circles. |
| 2:08 | Clocks near the ground tick slower, measured one foot apart | Correct. NIST measured it at 33 cm; the higher clock ran faster [4]. |
| 2:17 to 2:49 | The map of height against time that bends | Rederived. It is an exact way to draw constant gravity: free fall comes out as a straight line. The real bend has a radius of c²/g, about 0.97 light-year, so the drawing is hugely exaggerated. |
| 2:56 | 1919 eclipse, stars slightly out of place | Correct. Light at the Sun's edge bends 1.75 arcseconds (I get 1.751). The star field is real, and the label "enlarged 200 times" matches the code. |
| 3:07 | GPS clocks fast by nearly 39 millionths of a second a day | Correct. I get 45.8 - 7.2 = 38.6. |
| 3:13 | Clocks set slightly slow before launch | Correct. The GPS specification gives an offset of -4.4647e-10 [5]. |
| 3:27 | Black hole picture | The brighter side is the side turning toward us. Correct. |

## Acceptable simplifications
- 1:10. When the rocket stops, the apple floats. A real apple resting on the floor would need a tiny push to lift off.
- 2:27. "Near the ground, time is stretched." For the film's small room the map really shows a flat piece of spacetime seen by someone who is being pushed. The curvature proper only shows over larger distances. Standard for this kind of explanation.
- 2:53. "If Einstein was right, even light should bend." Newton's laws also predict a bend, half as large. The film does not say Newton predicts none, so this is an omission, not an error. The 1919 film covers it properly.
- 0:38. A real falling phone reads slightly more than zero because of air. The film labels this.

## Could not verify
- Nothing important. The 2010 clock result was checked in NIST's own news release, not in the journal paper.

## Sources opened
1. Android sensor documentation: https://source.android.com/docs/core/interaction/sensors/sensor-types
2. "Einstein's Apple" (quotes the 1922 Kyoto lecture and the "happiest thought"): https://arxiv.org/abs/gr-qc/0703149
3. Berkeley Lab page on the "happiest thought": https://aether.lbl.gov/www/classes/p10/gr/Thehappiestthoughtofmylife.html
4. NIST, clocks 33 cm apart: https://www.nist.gov/news-events/news/2010/09/nist-pair-aluminum-atomic-clocks-reveal-einsteins-relativity-personal
5. GPS interface specification IS-GPS-200 (2026 change notice): https://www.gps.gov/sites/default/files/2026-05/PCN_IS-200N-RFC544_20260507.pdf
6. Will, "The 1919 measurement of the deflection of light": https://arxiv.org/abs/1409.7812
