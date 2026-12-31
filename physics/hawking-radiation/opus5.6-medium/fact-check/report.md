# Fact-check: Hawking Radiation

Film: `<project files>/hawking-radiation/` (4:37). Checked 31 December 2026 by a fresh Claude (Opus 5.6) that did not make the film.

**Verdict: accurate. No correction required.** One counter is rounded the wrong way. It is worth fixing if the film is rendered again for another reason.

## Real errors

None in the narration.

### Minor: the "time left" powers of ten are always rounded down (3:09 to 3:23)

**What is shown.** The counter keeps only the power of ten and drops the number in front of it. It can therefore read up to ten times too short.

| Weight | Shown | My calculation |
|---|---|---|
| 120 million billion tons | 10³⁵ years | 3.4 × 10³⁵ |
| 730 billion tons | 10¹⁹ years | 7.6 × 10¹⁹, so 10²⁰ is closer |

**Source.** The film's code (`film.py`, `math.floor(math.log10(yr))`), and my own calculation using Page's 1976 emission rates.

**Suggested fix.** Round to the nearest power of ten, or show one digit in front, such as "8 × 10¹⁹ years".

## Acceptable simplifications

- **The lake and the torn ripple.** This is an analogy, but a careful one. It fits the modern view that the radiation forms in a region about as large as the hole, not at the edge itself (Giddings, [arXiv:1511.08221](https://arxiv.org/abs/1511.08221)).
- **"In 1974, Stephen Hawking got a shock. He did a calculation."** He found the effect in the months after September 1973, announced it in February 1974 and published soon after ([Royal Society memoir](https://arxiv.org/abs/2002.03185)). The calculation may fall in late 1973. "In 1974" is the usual date.
- **"The idea has passed a test in the lab" (3:52).** This is slightly strong. The experiment tests the mathematics with sound in cold atoms, not with a black hole. The film says "It's not a real black hole", which is enough.
- **The colored ball.** Its brightness is adjusted so it stays visible, and past blue the color only stands in for x-rays and gamma rays.
- **The lifetime of one Sun** counts only light and gravitational waves, which is right for so cold a hole because neutrinos have mass.

## Checked and correct

| Claim | My result or source |
|---|---|
| Sixty billionths of a degree for one Sun | 62 billionths |
| The number with 67 zeros | 1.16 × 10⁶⁷ years |
| A typical wave is about seven times wider than the hole | about 6.5 times at the peak of the spectrum |
| Glows red when smaller than a bacterium, and weighs as much as a big asteroid | 0.35 micrometres; 1.2 × 10²⁰ kg |
| More than a thousand tons in the last second | about 1,340 tons |
| About thirty million hydrogen bombs | 29 million, at one megaton each |
| Hawking did not believe it at first | "Initially, he thought there must be a mistake" (same memoir) |
| He warned not to take the pair picture too literally | "heuristic only and should not be taken too literally" ([Hawking 1975](https://scispace.com/pdf/particle-creation-by-black-holes-1htfzwsw5k.pdf)) |
| Space is warmer than such a hole, so it is growing | 2.7 degrees against 0.00000006 |
| Searches have found nothing | LHAASO saw "no significant" bursts ([arXiv:2505.24586](https://arxiv.org/abs/2505.24586)). One idea links the 2023 KM3NeT neutrino to an exploding black hole, but a 2026 paper argues strongly against it ([arXiv:2605.00565](https://arxiv.org/abs/2605.00565)) |
| 2019 lab test at the predicted temperature | Muñoz de Nova and others, [arXiv:1809.00913](https://arxiv.org/abs/1809.00913) |
| Emission rates used for the lifetimes | match Page 1976: 81% neutrinos, 17% light, 2% gravitational waves ([abstract](https://www.osti.gov/biblio/4048788)) |

## Could not verify

- I read the preprint of the 2019 lab experiment. The final Nature page would not open.
- The figures for the last second assume only the known particles. Nobody can check that today, and the film says "as far as we can tell".

## Added later on 31 December 2026: which way round the sky map is shown

**No correction needed.** The orange sky around the black hole (about 2:42 to 2:55) is made from the same Planck map files as the Big Bang's Afterglow film (2013 release). In that film's ground shot the map came out mirror-reversed, so I tested this one too. It is the right way round: put through the film's own ray tracer in all 48 possible orientations, the map fits the frame at 2:46 best in a correct one (0.85; no other is above 0.30). The film turns the sky to an arbitrary angle, which is fine because it names no place.
