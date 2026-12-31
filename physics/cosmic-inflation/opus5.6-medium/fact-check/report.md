# Fact-check: Cosmic Inflation

**Film:** `cosmic-inflation` (3:54). Checked 31 December 2026 by a fresh Claude that did not make the film.

## Verdict

**One caption should change. The narration is right throughout.** I recalculated every number with my own integrals and they agree with the film. The film is also fair about what is known: it says "strong evidence, not proof", names what is missing, and mentions the critics. Two small picture faults are worth fixing in the same render, although no ordinary viewer would notice them.

## Real errors

### 1. Ninety doublings is the least that works, not a "typical" number (caption, 2:23 to 2:31)

- **Said:** "About ninety times in a row". **Shown:** "doublings: 90", with the caption "typical numbers; the true ones depend on details nobody knows yet".
- **Why it is wrong:** about 90 is the minimum needed for one small patch to grow into everything we see. The real count could be far higher.
  - Alan Guth writes that the patch must expand "for at least 65 e-foldings, but the amount of inflation could be much larger than this" ([Guth 2004, page 5](https://sites.astro.caltech.edu/%7Eccs/Ay21/guth_inflation.pdf)). His 65 is 94 doublings.
  - A 2026 review says the requirement "is not a fixed total duration, but a minimum duration" ([arXiv:2606.24474](https://arxiv.org/abs/2606.24474)).
  - The film's own calculation says "at least 89 doublings are needed". Only the sources sheet tells the viewer that.
- **Fix:** change the caption to "about 90 is the least that would do; nobody knows the real number". No new narration is needed.

## Optional polish

1. **3:21 to 3:26 and 3:43 to 3:46, the real sky map is mirror-reversed.** I compared the map with an independent picture from the WMAP satellite in all 48 possible orientations. It is the real sky (correlation 0.84), but left and right are swapped when it is shown as a sky seen from the ground. The caption says "real data", so it should be the right way round.
   - **Simple fix:** in the `SKY` shader in `film.py`, look the map up with `vec3(-d.x, d.y, d.z)` instead of `d`. Do the same for the ball at 3:47.
   - **Better fix:** put the map in its true place behind the stars. If `g` is the direction in galactic coordinates (undo the matrix `G` in `milkyway.py`), look up `vec3(g.x, -g.z, -g.y)`. The note "not aligned with the drawn stars" can then go.
2. **3:31 to 3:42, the stars over the South Pole telescope belong to another latitude.** The star field is turned for 30° south. At the South Pole the south celestial pole is straight overhead and the center of the Milky Way always stands 29° above the horizon. In the film it stands at 14°. Turn the star field for that shot, or caption it "illustration".
3. **About 2:34, "about 10²⁶ times farther than light's reach".** The film's own numbers give 5 × 10²⁶. Write "about 5 × 10²⁶".
4. **1:58, "1980" above six names.** Linde, Albrecht and Steinhardt published in 1982. "1980 to 1982" is exact. The voice says "around", which is fine.
5. **0:57 and 1:03.** The voice says 380,000 years while the clock stops at 370,000. Both are fair roundings of 372,000, but they are on screen together. Stop the clock at "380,000", or show "about 370,000".

## Acceptable simplifications (no change needed)

- **2:13, "it has the chance to even out".** This is how Guth himself explains it: uniformity is reached in a tiny region before inflation starts ([MIT lecture](https://www.mit.edu/course/8/8.286/www/slides18/lec24-euf18-4up.pdf)). Whether such a patch is likely is part of the critics' case, and the film says at 3:27 that nobody knows how it began.
- **2:23 and 2:46, the time and the size of an orange.** Both assume that inflation ended at about 10¹⁵ GeV. Guth says the energy could be as low as about 1,000 GeV, which would make the size far larger and the time far longer. "May have been" and the caption "a centimeter to several meters or more" cover this.
- **1:23, "had ever been in touch".** The 2.3° circle is where two places could share a common past. For one to have signaled the other directly, the limit is half that.
- **3:14, "nearly the same strength at every size".** True of the ripples inflation leaves. In the map that follows, sound waves in the early gas have since made blotches of about one degree stand out.
- **3:17.** A pattern with equal strength at every size had been suggested around 1970, before inflation. The film calls it strong evidence, not proof, which is fair.

## Could not verify

- arXiv:1807.03098, one of two papers the sources sheet gives for the 10,000 patches. I did not open it. The other one supports the number.
- The original papers of Guth (1981), Starobinsky (1980) and Sato (1981). I used Guth's later accounts and recent reviews. Sato's part is not covered by what I read.

## What I checked and recalculated

| Claim | Result |
|---|---|
| Oldest light from 380,000 years | Right: 372,000 |
| Opposite spots 83 million light-years apart, light's reach 840,000 | Right: 83.0 million and 839,000. The drawing is to scale (ratio 99) |
| Patches 2.3° wide, about 10,000 of them | Right: 2.32° and 9,790. Published estimates run from 9,000 ([Lineweaver](https://ned.ipac.caltech.edu/level5/March03/Lineweaver/Lineweaver4_4.html)) to 20,000 ([Weinberg's course notes](https://www.astronomy.ohio-state.edu/weinberg.21/A5682/notes12.pdf)). The drawn grid has 9,786 cells |
| 290,000 years: 72 million light-years. 3,000 years: 5.9 million. 2,500 years: 5.4 million, reach 5,100 | Right: 71.6 million, 5.90 million, 5.37 million, 5,080 |
| 1 second: 18 light-years apart, reach 2 light-seconds | Right: 17.8 and 2.0 |
| Tea equal to a hundredth of a degree | Right: 0.013 °C for tea at 60 °C |
| Patch trillions of times smaller than a proton | Right: 31 trillion times |
| Light can cross the patch | Right: it is 0.39 of light's reach |
| 90 doublings make space a thousand trillion trillion times wider; also 31, 42 and 73 | Right |
| Far less than a trillionth of a trillionth of a second | Right for the chosen energy: 3 × 10⁻³⁵ seconds |
| About the size of an orange, from a centimeter to meters | Right: 6.8 cm, and 1.2 cm at the highest energy still allowed |
| Space growing has no speed limit; light's reach stays fixed while space grows | Right (Guth's MIT lecture, event horizon) |
| Contrast turned up about 10,000 times | Right: the colors span 1 part in 9,100 |
| Ripples nearly equal at every size | Right: 0.9649 ± 0.0042, where 1 is exactly equal ([Planck 2018](https://arxiv.org/abs/1807.06211)) |
| No gravitational waves from inflation found so far | Right as of December 2026 ([arXiv:2612.16093](https://arxiv.org/abs/2612.16093)) |
| Some physicists disagree, but it is the leading idea | Right ([Scientific American](https://www.scientificamerican.com/blog/observations/a-cosmic-controversy/): 33 physicists answer three critics) |
| Map from Planck, 2013, strip behind our galaxy filled in | Right: the map's makers name file R1.20 ([source](https://github.com/hannorein/planck_cmb_cubemaps)), which is the 2013 first release ([ESA](https://wiki.cosmos.esa.int/planckpla/index.php/CMB_and_astrophysical_component_maps)) |
