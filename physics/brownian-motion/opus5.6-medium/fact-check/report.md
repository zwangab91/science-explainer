# Fact-check: Brownian Motion

Film: `<project files>/brownian-motion/Brownian Motion.mp4` (3:59). Checked 2026-12-31 against the captions, frames taken from the film, the film's source code, my own recalculation of every number, and the literature listed at the end.

## Verdict: needs one on-screen number changed

The narration is right throughout. One label, the distance a person in a bath jiggles in a second, is about 200 times too large, because it uses Einstein's formula where that formula does not apply. Every other number, label, chart value and arrow I checked holds up.

## Real error

**2:04 to 2:07, "You, floating in a bath: about 0.000 001 mm a second"**

- **Said:** "...and why you don't jitter in the bath." This is true and can stay.
- **Shown:** "about 0.000 001 mm a second".
- **Why it is wrong:** The number comes from Einstein's square-root-of-time formula, sqrt(2Dt). That formula only works after many hits have made the body forget its earlier motion. For the specks and the pollen grain this takes from under a microsecond to about half a millisecond, so their labels are fine. For a 70 kg body in water it takes hours (about 4 hours with simple Stokes drag, longer with the dragged water included). Within one second a person simply drifts in a straight line at the speed that heat gives a 70 kg object, sqrt(kT/m), about 0.000 000 000 008 m/s in any one direction.
  - Exact calculation (Langevin equation, 1 s, 20 °C): 0.000 000 008 mm along one direction, 0.000 000 013 mm in all three. Counting the water carried along gives 0.000 000 006 mm and 0.000 000 011 mm.
  - The film's figure along one direction is 0.000 0013 mm, which is 170 to 210 times larger. At bath temperature (37 °C) the gap is slightly bigger.
- **Source:** The review [7] gives the straight-line rule for short times, (kT/m)t², the changeover time m/(6πηa), and states that Einstein's theory "is only applicable at long time scales". The changeover has been measured directly in a liquid [8].
- **Fix:** change the label to **"You, floating in a bath: about 0.000 000 01 mm a second"**. If a comparison is preferred, "about a tenth of the width of an atom in a second" is also right.
- **Weight:** minor. It is on screen for about three seconds and the point it makes (far too small to notice) becomes stronger, not weaker.

## What was checked and held up

| Time | Claim or picture | Result |
|---|---|---|
| 0:06 | Specks about a thousandth of a millimetre | Right for the smaller particles. Brown's own figures and modern remeasurements span about 0.4 to 1.7 µm for these, with larger oblong ones up to about 8 µm long [3] |
| 0:07 | "Calculated motion, real speed" | Right. The code uses D = 0.43 µm²/s for a 1 µm ball in 20 °C water, and I get the same |
| 0:23 to 0:39 | Brown, London, 1827; pollen in water; grains burst and pour out specks | Right. June to August 1827 [2]; Brown lived in Soho Square at the time [4]; grains about 0.1 mm wide, too big to dance visibly; bursting confirmed [3] |
| 0:42 | Powdered glass, granite, a chip of the Sphinx | Right. All three are in Brown's paper [2] |
| 1:10 | Slowed about a trillion times | Right. One second of film is one trillionth of a second of simulated water |
| 1:13 | Struck billions of billions of times a second | Right. My estimate is 15 billion billion |
| 1:20 | One hit moves the speck by about two proton widths; label 0.000 003 nm | Right. I get 0.0000029 nm, 1.7 proton widths |
| 1:30 to 1:52 | Giant ball, crowd arrows and orange leftover arrow | Right. The orange arrow is computed as the sum of the pushes and the ball follows it |
| 1:54 to 1:59 | Hits from left and right, then leftover arrow | Right. The counts come from the simulation. They end at 305 left and 293 right, and the arrow then points right |
| 2:00 | 0.001, 0.01 and 0.1 mm balls move about 0.001, 0.0003 and 0.0001 mm a second | Right. I get 0.0009 to 0.0013, 0.0003 to 0.0004 and 0.00009 to 0.00013, depending on whether one or two directions are counted |
| 2:14 to 2:27 | Four times as long, twice as far; rings at 0.01 mm (1 minute) and 0.02 mm (4 minutes) | Right. I get 0.0101 and 0.0203 mm. The square-root law is in Einstein's 1905 paper [1] |
| 2:29 to 2:49 | A speck's share of heat motion equals one molecule's; fewer molecules, bigger share | Right. This is equipartition with the total held fixed |
| 2:52 to 2:58 | 3,700 J ÷ 0.000 000 000 000 000 000 006 J = about 600,000 billion billion | Right. I get 3,656 J, 6.07 × 10⁻²¹ J and 6.0 × 10²³. The zeros are counted correctly |
| 3:02 to 3:16 | Tree-resin balls, a mark every 30 seconds, one square = 0.003 mm, each line breaking into thirty | Right. Perrin's 1909 paper has the 30-second marks and the thirty-sided outline [5]; 16 squares = 50 µm [6], so one square is 0.0031 mm |
| 3:16 | "Thousands of measurements" | Right. Perrin's paper says about 5,000 displacements [5]; a historical study says 3,000 [6] |
| 3:20 | Perrin 1909: about 700,000 billion billion; today 602,214,076,000,000,000,000,000 | Right. The paper gives 71.5 and 70.5 × 10²² [5]. Digits counted |
| 3:29 | Chart: 64, 68, 65, 64, 61, 62 to 70, 75 | Right. All seven values and their labels match Perrin's Nobel lecture [9] |
| 3:33 to 3:41 | Ostwald gave in and wrote that atoms were now proven by experiment | Right as a paraphrase. The 1909 preface speaks of "the experimental proof of the atomic nature of matter" [10] |

## Acceptable simplifications

- Molecules drawn far too large around the ball. The film says so on screen.
- A "hit" has no sharp definition in a liquid, where neighbours are always touching. Only the power of ten is meaningful, and that is all the film claims.
- "Perfectly smooth water would leave the speck still" is the limit of ever smaller, ever more numerous molecules. That is the correct limit of Einstein's formula.
- Brown was not the first to see small things jiggle. The film does not say Brown was.
- The chart comes from 1926 but appears just before Ostwald's 1909 change of mind. Both dates are on screen. Ostwald's preface credits two things, J. J. Thomson's work on ions and the Brownian motion results, and the film mentions only the second.
- Perrin's value from the jumps is about 70 in 1909 and 64 in the 1926 chart. Perrin revised it. Each is labelled with its own year.

## Could not verify

- The number of specks in one pollen grain ("thousands"). Reference [3] counts only parts of its photographs. Thousands is plausible for a 0.1 mm grain filled with particles around a micrometre in size.
- Ostwald's preface in the original book. The archive scan would not open, so I relied on the passage as quoted from the Dictionary of Scientific Biography.
- The scans of Brown's and Perrin's papers are poorly digitised. I read the figures above through those scans, and where a number was unreadable I used a second source.

## Sources opened

1. Einstein 1905, English translation: https://www.mit.edu/~kardar/research/seminars/motility/eins_brownian.pdf
2. Brown 1828: https://www.rpgroup.caltech.edu/marseillePBoC2024/assets/pdfs/Brown1828.pdf and https://www.physik.uni-augsburg.de/theo1/hanggi/History/Brownian.pdf
3. Pearle and others, "What Brown saw and you can too": https://arxiv.org/pdf/1008.0039
4. Ford on Brown's microscope and home: https://www.physik.uni-augsburg.de/theo1/hanggi/History/Ford.pdf
5. Perrin 1909 (in French): https://www.rpgroup.caltech.edu/marseillePBoC2025/assets/pdfs/Perrin1909.pdf
6. "A visual history of Jean Perrin's Brownian motion curves": https://cak.ehess.fr/system/files/2021-05/A%20visual%20history%20of%20Jean%20Perrin%E2%80%99s%20Brownian%20motion%20curves.pdf
7. Review of Brownian motion at short times: https://arxiv.org/pdf/1211.1458
8. First measurement of the straight-line stage in a liquid (abstract only): https://chaos.utexas.edu/?p=7678
9. Perrin's Nobel lecture, 1926: https://www.mit.edu/~kardar/research/seminars/motility/PerrinNobelLecture.html
10. Ostwald's 1909 preface as quoted: https://todayinsci.com/O/Ostwald_Wilhelm/OstwaldWilhelm-Quotations.htm
