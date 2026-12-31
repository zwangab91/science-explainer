# Fact-check: Maxwell's Equations

**Film:** `maxwells-equations/` (4:13). Checked 31 December 2026 by a fresh Claude that did not make the film: the narration, frames every 3 seconds plus close-ups, the source code of the calculated scenes, Maxwell's own paper and other sources, and a recalculation of the numbers.

## Verdict

**One small on-screen number needs a correction** (X-rays, 3:41 to 3:44). The narration, the four rules, the arrow directions and the history are right. One optional label change at 0:26.

## Real errors

### 1. The X-ray on screen would not get through your skin

**Where:** 3:41 to 3:44.
**What is said and shown:** The voice says "Much faster, and it goes right through your skin. X-rays." The screen reads "1 billion billion wiggles a second, one wiggle is 0.3 nanometers long".
**Why it is wrong:** X-rays that slow are stopped by skin. At 1 billion billion wiggles a second, each X-ray carries 4.1 keV of energy. In soft tissue such rays fade within about 0.13 mm, so only about 1 in 100,000 would get through 1.5 mm of skin. The X-rays used in hospitals wiggle about ten times faster. At 10 billion billion a second (41 keV) they fade over about 35 mm, and about 96% get through the skin. The sentence is true for those.
**Sources (opened):** [NIST X-ray table for soft tissue](https://physics.nist.gov/PhysRefData/XrayMassCoef/ComTab/tissue.html): 81.6 cm²/g at 4 keV and 0.27 cm²/g at 40 keV. The energies are my own calculation from the frequency.
**Suggested fix:** Let the counter run on to "10 billion billion wiggles a second, one wiggle is 0.03 nanometers long". No new narration is needed. In `film.py`, the last points of `lf` become 19 instead of 18, the bar (which ends at 18.6) must be made longer, and `lword` needs two decimals, because it would print "0.0 nanometers".

## Optional touch-up

**0:26, "314,858 kilometers per second, the speed of light, as Fizeau had timed it in 1849".** This is the figure Maxwell gives for Fizeau in [his 1865 paper](https://en.wikisource.org/wiki/A_Dynamical_Theory_of_the_Electromagnetic_Field/Part_VI). [Fizeau's own paper](https://skullsinthestars.com/2008/03/31/fizeaus-experiment-the-original-paper/) says 70,948 leagues of 25 to the degree, which is about 315,300 km/s. The difference is 0.15% and changes nothing in the story, but the exact figure is Maxwell's.
Suggested label: "the speed of light, from Fizeau's 1849 measurement, as Maxwell quoted it".

## Acceptable simplifications (no change needed)

- **2:03 to 2:19, "each one can stir the other".** In a light wave the two fields rise and fall together, and the shaken charge is the source of both. The film never says that they take turns, and its pictures show them in step.
- **1:05, magnetic arrows "only make loops".** The exact rule is that they never start or end. In complicated fields a line may never quite close. The film says both.
- **0:59 and 1:14, electric arrows from plus to minus, and also in loops.** Both are true. The screen says "loops: no charges needed" when the loops appear.
- **0:05 to 0:14, the jar experiment.** The real one also measured the charge by its electric push. The film adds this at 2:46. The needle hung inside the coil, as the picture shows, while the voice says "next to".
- **0:21, "hidden in their numbers was a speed".** Weber's own constant was 439,450 km/s, which is the square root of 2 times larger because of the way he defined it. The caption says "the speed Maxwell worked out from their measurements".
- **2:12 to 2:18, the single line through the ripple.** The front arrow points up. For a plus charge that is first pushed up, as in the film's own calculation, it would point down first. The scene does not show the charge or say which way it moved, so no viewer is misled.
- **2:31, the two strengths "you can measure on a table".** True in history. Since 1983 the speed itself is fixed by definition. The caption says "modern values".
- **3:33, 500 trillion wiggles.** This is orange light (600 nanometers), so "a bit slower looks red, a bit faster looks blue" is right.
- **Slow motion, sizes, the magnet's swing and the star's charges** are changed for the picture, and captions say so.

## Could not verify

- The exact layout of Hertz's room and the size of the jar. The film calls Hertz's scene "reconstructed".

## What I checked and recalculated

| Claim | Result |
|---|---|
| 1850s, two German physicists, a jar discharged through a coil, a magnet kicked (0:01) | Weber and Kohlrausch, 1855, published 1857, in [Assis's study](https://www.ifi.unicamp.br/~assis/Weber-Kohlrausch(2003).pdf). Right. |
| 310,740 km/s (0:21) | Maxwell's paper: 310,740,000 meters per second. 439,450 divided by the square root of 2 gives 310,738. Right. |
| "The only use made of light in the experiment was to see the instruments", 1865 (2:57) | Word for word, and it is about this experiment. |
| Four equations on screen (0:54) | Written correctly, with the right signs. |
| Compass needles and magnet arrows (0:48 to 1:12) | Out of the red (north) end, into the white (south) end, and south to north inside. Cutting gives two complete magnets. Right. |
| Rule 3, direction of the electric rings (1:15 and 1:57) | Checked at four moments, two with the magnetism growing and two with it shrinking. They turn the right way each time. |
| Rule 4, rings around the wire, coil and gap (1:23 to 1:52) | Right-hand rule holds. The field in the gap runs from the plus plate to the minus plate. Right. |
| Rule 4, changing electric field (2:02) | Shrinking at that moment, and the magnetic rings turn the right way. |
| Maxwell filled the hole in the 1860s (1:42) | 1861, in [the history of the equations](https://en.wikipedia.org/wiki/History_of_Maxwell%27s_equations). Right. |
| The ripple is "calculated from the four equations" (2:09) | I ran the maker's test again: the picture obeys rules 3 and 4 to about 2 parts in 100,000, and its lines follow the exact field to 0.003 degrees. The charge's top speed is 0.56 of light speed. Right. |
| Wave arrows (2:12, 2:39, 2:51, 3:21) | Electric, magnetic and travel directions fit together. Right. |
| 8,987,551,786 ÷ 0.0000001, square root 299,792,458 (2:39) | 299,792,458 meters per second. Right. |
| "Maxwell understood what that number meant" (2:50) | Weber and Kohlrausch did not make the link to light. Maxwell did, in 1861. Right. |
| Hertz, 1880s, a spark answered by a tiny spark in a loop (3:06) | [A one-meter wire pair with a spark gap, and a single loop with a tiny gap](https://en.wikipedia.org/wiki/Heinrich_Hertz), 1886 to 1889. Right. |
| 100 million is FM radio, 3 meters (3:27) | 3.0 m. Right. |
| A few billion is Wi-Fi; 500 trillion is visible; 448 trillion is red at 670 nm | Right. |
| Nearest star after the Sun: 40 trillion kilometers (3:51) | 4.25 light-years is 40.2 trillion km. Right. |
