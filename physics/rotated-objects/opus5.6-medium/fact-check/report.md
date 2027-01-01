# Fact-check: Why Fast Objects Look Rotated

**Film:** `why-fast-objects-look-rotated/Why Fast Objects Look Rotated.mp4` (4:28). Checked 1 January 2027 by a fresh Claude that did not make the film.

## Verdict

**The physics is right. The credit for the Vienna pictures needs completing before the film goes public.** The licence does allow this use. I found no wrong number or wrong picture. One sentence is too strong (1:39), and two captions on the real pictures could say what the viewer is looking at.

## Licence and credit of the Vienna pictures

**Allowed: yes.** The paper is Hornof et al., "A snapshot of relativistic motion: visualizing the Terrell-Penrose effect", Communications Physics 8, 161 (2025), [doi.org/10.1038/s42005-025-02003-6](https://doi.org/10.1038/s42005-025-02003-6).

- Its own open access statement says Creative Commons Attribution 4.0 (CC BY 4.0). That permits "use, sharing, adaptation, distribution and reproduction in any medium or format". It covers the paper's images unless a credit line says otherwise, and none of the figures used has one. I read this in the [published PDF hosted by INSPIRE](https://inspirehep.net/files/b2df5e91a3f942eac0236bf45c06cf6e).
- [OpenAlex](https://api.openalex.org/works/doi:10.1038/s42005-025-02003-6) lists both the journal version and the [arXiv version](https://arxiv.org/abs/2409.04296v1), from which the film took its copies, as CC BY.
- CC BY has no ban on commercial use, so a public video with advertising is allowed too.
- The film uses only the paper's figures. The university's own video about the experiment is not under this licence, and the film does not use it.

**Credit: not complete yet.** The [licence, section 3(a)](https://creativecommons.org/licenses/by/4.0/legalcode), asks for four things:

| The licence asks for | In the film |
|---|---|
| The authors | Yes: "Hornof et al." with journal, volume, page and year, at 3:46 and 3:54 |
| The name of the licence, with its text or a link to it | Name yes, link no |
| A link to the work, where practicable | No |
| A note if the work was changed | No. The photo of the tube cube (3:53) is cropped out of a three-part figure. The two glowing pictures are whole |

The licence lets these be given "in any reasonable manner", so a link to a page that holds the details can be enough. Rights under the licence end if its terms are not met (section 6), though they come back if the gap is closed within 30 days of finding it.

**Fix, both parts:**

1. On the end card (4:24), or in place of the line at 3:54: "Pictures: Hornof et al., Communications Physics 8, 161 (2025), doi.org/10.1038/s42005-025-02003-6. CC BY 4.0, creativecommons.org/licenses/by/4.0. Photo cropped."
2. In the description wherever the film is published, and in the film's notes in the public repository: "Real pictures at 3:45 to 3:58: D. Hornof, V. Helm, E. de Dios Rodriguez, T. Juffmann, P. Haslinger and P. Schattschneider, 'A snapshot of relativistic motion: visualizing the Terrell-Penrose effect', Communications Physics 8, 161 (2025), https://doi.org/10.1038/s42005-025-02003-6, licensed under CC BY 4.0, https://creativecommons.org/licenses/by/4.0/. The photo of the cube is cropped."

The present credit line is small and gray on near-black. A lighter color would make it readable on a phone.

## Real errors

None found in the physics, the numbers or the drawings. The incomplete credit above is the one thing that must change.

## Recommended wording changes

1. **1:39, "So that side, you never see."** Too strong.
   - *Why:* It is true for this photo, taken side-on. But a die that is still coming toward you does show its front, as long as you see it within 37° of its line of flight. That is where light from the front can outrun a die moving at 0.8 of light speed (the cosine of the angle must be larger than 0.8). My corner-by-corner calculation gives the same limit: the front is seen at 36° and hidden at 38°.
   - *Fix:* "So in this photo, you never see that side."
2. **3:56, caption "their ball, at 0.999 of light speed: it still looks round".** The ball in the picture is plainly wider than it is tall, just after the film promised "a perfect circle" (2:36).
   - *Why:* The team reports that the ball came out 11% too wide, "an artifact caused by the necessary tilt" of their flattened model toward the light. The true effect is a circle.
   - *Fix:* "their ball, at 0.999 of light speed: round, but 11% too wide because the model had to be tilted".
3. **3:45 to 3:52, the real picture of the cube.** A viewer will see doubled edges that nobody explains. Then the voice says "the edges bend" (3:58), while the glowing edges were straight and only the white calculated lines were curved.
   - *Why:* The paper explains both. The doubling comes from moving the cube in steps, and the brightness of the doubled bars follows the calculated curve.
   - *Fix:* caption "Doubled edges: the cube was moved in steps. White lines: the shape the team calculated."

## Acceptable simplifications (no change needed)

- **Color and brightness.** At 0.8 of light speed, seen side-on, light arrives at 0.6 of its frequency, so a red die would turn infrared. The film leaves this out and says so on screen.
- **"It's the same picture" (2:01).** Exact only from far away. The film says so in the caption, and again at 4:01. From the film's own 42 m the widths are 79.7 and 60.3 cm instead of 80 and 60.
- **"Looks turned".** A flat photo cannot tell a turned die from a sheared one. The film claims only that the pictures match, which is right.
- **Rounded numbers.** "Five centimeters" is 4.8 cm, "two meters a second" is 1.8 m/s, and "fifty years" is 1905 to 1959.
- **"Most physicists thought you would see the squash" (2:43).** Victor Weisskopf, a leading physicist of the time, wrote in Physics Today in 1960: "We all believed that, according to special relativity, an object in motion appears to be contracted". Anton Lampa had worked out the case of a moving rod in 1924, but his paper was overlooked. The end card names Lampa.
- **The invented lab room.** Labeled "Our model of the experiment".

## Could not verify

- The journal's own web page was not reachable from here. I read the published article, including its licence statement, in the copy hosted by INSPIRE. I compared the film's pictures with the figures of the arXiv version.
- The original papers of Lampa, Penrose and Terrell. I relied on Weisskopf's 1960 review, on the Vienna paper and on an encyclopedia article for what each of them showed.
- I checked the narration from its captions, not by ear.

## For the film's notes (not on screen)

The notes say that the paper gives no measured camera distance, and use 5 m. The published paper gives a camera position of 4.2 m for its calibration picture. This affects only the film's own model of the slices, not any claim.

## What I checked and recalculated

I solved for the moment when light left each corner of the moving die, without using the film's code. Script: `scripts/why-fast-objects-look-rotated/rotated.py`.

| Claim | Result |
|---|---|
| 0:10, 60% as long at 0.8 of light speed | √(1 − 0.64) = 0.6, right |
| 1:09, the die moves 80 cm while light covers 1 m | 0.8 × 1 m, right |
| 1:28, light from the tail is not blocked | Right, the tail moves ahead of its own light's path |
| 1:44 to 2:01, near side 60 cm, tail 80 cm, same as a die turned 53° | 0.600 and 0.800 against 0.600 and 0.800, turned 53.13° |
| 2:05, the squares add to one at every speed | v² + (1 − v²) = 1, right |
| 2:24, almost only the tail near light speed | At 0.999 the tail takes 0.999 and the near side 0.045, a turn of 87° |
| 2:36, the ball's outline is a perfect circle | Right at 0.8 and 0.999 of light speed, from 42 m and from 1.2 m |
| 2:41, the orange pole rolls to one side | Right direction, about 0.8 of the way to the edge |
| 0:15, "slowed down about 50 million times" | 48 million, right |
| 2:56, 1 kg at this speed needs the energy of a large hydrogen bomb, "14 million tons of TNT" | 6.0 × 10¹⁶ joules, 14.3 million tons. The largest US test, [Castle Bravo](https://www.brookings.edu/articles/castle-bravo-the-largest-u-s-nuclear-explosion), gave about 15 |
| 3:09 to 3:29, cube already squashed, less than a billionth of a second, thin slices, 5 cm steps, 32 times | Paper: 1 m × 1 m × 0.6 m, 0.3 billionths of a second, slices 4.5 cm deep, 4.8 cm steps, 32 positions |
| 3:42, light at two meters a second | 6 cm a picture at 30 pictures a second is 1.8 m/s |
| 2:53, never done in a lab before | The paper calls its work the first experimental visualization of the effect |
| 3:52, "this doesn't test Einstein" | Right, the contraction was built into the models |
| 3:45 and 3:56, the real pictures | Match the paper's figures, not altered apart from the crop |
| 3:58 to 4:03, edges bend up close, the exact turn needs distance | Right. At 2.3 m the upright edges bend by 4 to 5 cm. Weisskopf says the turn is exact only for objects that look very small |
