# Fact-check: Photographing a Black Hole

Film: `<project files>/photographing-black-hole/` (3:58). Checked 31 December 2026 by a fresh Claude (Opus 5.6) that did not make the film.

**Verdict: needs a small correction.** The physics and the numbers hold up. Two places present the film's own homemade picture as if it were the official one. Both can be fixed with captions.

## Real errors

### 1. "The real picture, from the telescope data" (caption, 3:42 to 3:46)

**What is wrong.** The image above this caption is the film's own reconstruction, made with a simple program from the public data of 11 April 2017. It is not the picture the Event Horizon Telescope (EHT) team published. It looks different from the famous one: it is lumpier, with a smaller dark centre. "The real picture" will make viewers think this is the famous photograph, or wonder why it looks wrong. The film labels the same image honestly at 0:07 and 2:56, so this caption also contradicts the film itself.

**Source.** The film's code (`film.py`, `s_end`, which draws the average of its own runs), compared with the published image in EHT Paper I, [arXiv:1906.11238](https://arxiv.org/abs/1906.11238).

**Suggested fix.** "Our own picture, rebuilt from the public telescope data". Or show the published EHT image, with its credit.

### 2. The homemade picture beside the official measurement (3:17 to 3:29)

**What is wrong.** The same homemade picture sits next to "WHAT THE TELESCOPES MEASURED: a ring 42 wide, give or take 3", while the narration says "And the picture matched." There is no label on the picture. The 42 ± 3 is the EHT team's result, from their own analysis. I measured the ring in the film's saved runs and got 39 to 41, with no error estimate behind it. A viewer will read 42 ± 3 as a measurement of the picture on screen.

**Source.** EHT Paper VI, [arXiv:1906.11243](https://arxiv.org/abs/1906.11243) (42 ± 3); my own measurement of the film's saved runs.

**Suggested fix.** Caption the picture "Our own reconstruction" and change the label to "WHAT THE OFFICIAL TEAM MEASURED".

## Worth improving, not wrong

- **"Your line of sight wraps around the hole, through extra glowing gas. So it looks brighter. That is the ring." (1:05 to 1:13).** This follows the EHT's first paper, which says the ring is mainly wrapped, lensed light. Later work disagrees. Johnson and others give the wrapped light only about 10 to 20% of the total ([arXiv:1907.04329](https://arxiv.org/abs/1907.04329)). Gralla, Holz and Wald find that gas seen directly dominates ([arXiv:1906.00873](https://arxiv.org/abs/1906.00873)). EHT Paper VI itself says the bright ring "does not necessarily correspond to the photon ring itself". The film's sources sheet admits the blend, but the film does not. If the narration is re-recorded, a safer line is: "So it looks brighter. That light, and the glow of gas right beside the hole, make the ring."
- **"Now feed the same program fake data, from a plain disc. And you get back a disc." (3:07 to 3:12).** True for the two starting guesses shown. The third, two spots, failed to fit with the original settings. With other settings it gave an uneven patch with a slightly darker middle. The real-data test shows all three starts, so a careful viewer may ask where the third went. A small caption such as "a third start did not fit" would close the gap.
- **"2.6 times wider than the hole" (label, 1:00).** This should be "2.6 times as wide as the hole". The narration has it right.

## Acceptable simplifications

- The orange color is false color, because the telescopes record radio waves. That is standard practice.
- The edge is calculated for a hole that does not spin. Spin changes its size by a few percent.
- "A pattern of stripes" for what each telescope pair measures is a fair picture of the real method.
- "4,000,000 microarcseconds" for a 76 m dish is rounded up from about 3.5 million.

## Checked and correct

| Claim | My result or source |
|---|---|
| Edge more than two and a half times as wide as the hole | 2.598 |
| Every planet's orbit fits inside | the edge is about 100 billion km across and the hole 38 billion km; Neptune's orbit is 9 billion km |
| 55 million light-years | 16.8 million parsecs, or 54.8 million light-years |
| Like a doughnut on the Moon | 42 microarcseconds at the Moon is 7.8 cm |
| A dish about as wide as the Earth | 21 microarcseconds at 1.3 mm |
| Spain, Arizona, Mexico, Chile and Hawaii in April 2017 | seven stations at five sites; the South Pole cannot see M87 (Paper IV, [arXiv:1906.11241](https://arxiv.org/abs/1906.11241)) |
| Four teams, without comparing notes | "blind to each others' work" (Paper IV) |
| 6.2 billion Suns predicts about 38 | 37.6 microarcseconds (Paper I) |
| Gas-motion estimate about half as heavy | 3.5 billion Suns (Paper VI) |
| Ring 42 to 46, 41 to 44 and 43 to 44 in 2017, 2018 and 2021; the bright patch moves | [arXiv:2509.24593](https://arxiv.org/abs/2509.24593) |
| The ring is in the data | an independent method published in Nature in November 2026 found 42.2 ± 1.5 ([arXiv:2611.20418](https://arxiv.org/abs/2611.20418)) |

## Could not verify

- I measured the film's saved reconstructions, but I did not rerun its imaging program from the raw telescope data.
