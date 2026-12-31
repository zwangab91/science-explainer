# Fact-check: What Holds Up a Dead Star?

Film: `<project files>/dead-stars/What Holds Up a Dead Star.mp4` (4:48)
Checked 31 December 2026 by a fresh Claude (Opus 5.6) that did not make the film.

**Verdict: needs a small correction.** One spoken line is misleading (2:29). Four on-screen labels that the film's own code asks for never appear. The rest of the physics and every number I recalculated holds up.

## Real errors

### 1. "Many white dwarfs blow themselves to pieces just before they reach that line" (2:29 to 2:34)
Two parts of this sentence mislead.

- **"Many."** Only a small share of white dwarfs ever explode. Maoz, Hallakoun and Badenes find that about 10% of all white dwarfs have merged with another one, and that such mergers happen about 5.7 times as often as this kind of supernova ([arXiv:1801.04275](https://arxiv.org/pdf/1801.04275)). From those two numbers I estimate that about 1 to 2 in 100 white dwarfs explode. The usual end is the one the film itself gives for our Sun: they cool and go dark.
- **"Just before they reach that line."** That is one route, and current evidence says it is probably the less common one.
  - An element-abundance study allows white dwarfs near the 1.4 limit to make at most 20% of these supernovae ([arXiv:2209.04020](https://arxiv.org/pdf/2209.04020)).
  - The review the maker cites says explosions well below the limit are now favoured as the main channel in studies of how galaxies built up their elements ([arXiv:2412.01766](https://arxiv.org/pdf/2412.01766), section 3.2.1).
  - A study of 28 of these supernovae finds an average of 1.1 ± 0.3 Suns of matter thrown out, though it cannot fully separate the two routes ([arXiv:2408.11928](https://arxiv.org/pdf/2408.11928)).
  - The question is still debated, so the film should not state either route as the rule.

**Suggested fix:** "A few white dwarfs blow themselves to pieces before they ever reach that line." It fits the same slot and the picture can stay.

### 2. Four labels are missing from the picture
The code gives these labels an end time of "99", meant as "never". The film's clock passes 99 seconds at 1:39, so any such label after that is invisible. I confirmed each one is absent in the finished frames.

| Time | Missing label | Effect on the viewer |
|---|---|---|
| 2:32 to 2:34 | "Type Ia supernova" | The explosion is never named |
| 3:17 to 3:19 | "1.34 seconds" with its measuring bar on the chart | The pulse spacing is not marked |
| 3:20 to 3:23 | "smaller → faster" | Only the small note about 100 and 10,000 times shows |
| 3:30 to 3:33 | "30 turns a second" | The spin rate is only spoken |

None of these makes the film false, but the maker's code intended them.
**Suggested fix:** in `film.py`, change the end time 99 to a number past the end of the film (such as 999) in `s_e1a`, `s_f2`, `s_f3a` and `s_f4a` (lines 234, 301, 318, 331), then redo those four scenes.

## Worth improving, not wrong
- **2:22, "aboard a ship from India to England."** The ship went from Bombay to Venice, and he took the train from there to London ([National Academy of Sciences memoir](https://www.nasonline.org/wp-content/uploads/2024/06/chandrasekhar-s.pdf)). "Worked on this at sea, on his way from India to England" is exact.
- **4:36, "slowly go cold and dark."** The film turns the white dwarf black in seconds. The sources sheet says this takes far longer than the present age of the universe. A small caption saying so would help.
- **2:50, "In less than a second."** The collapse is that fast, but the new star is first about 50 km in radius and then shrinks as it cools ([arXiv:1307.6141](https://arxiv.org/pdf/1307.6141)). Only the sources sheet says so.

## Acceptable simplifications
- Electrons in a box moving one way only. The film says so on screen.
- 32 times for slow electrons and 16 times near light speed are the two limits. Real white dwarfs lie in between.
- "Something the size of a planet" (2:51). The film draws the iron core 3,000 km wide, about the size of our Moon. Published sizes vary: about 3,000 km across ([arXiv:1211.1378](https://arxiv.org/pdf/1211.1378)), "earth-sized" ([Fryer and New](https://pmc.ncbi.nlm.nih.gov/articles/PMC5253977)), or collapse from about 5,000 km (arXiv:1307.6141).
- The mass bar shows the most each support can hold. Real neutron stars can be lighter than 1.4 Suns.
- Chandrasekhar's 1930 work is told without Anderson and Stoner, who had related limits first. The film does not claim he was first, and it shows on screen that his first published value was 0.91.

## Checked and correct
"My calculation" means a separate program, not the maker's.

| Claim | Time | Check |
|---|---|---|
| Sirius B: as much matter as the Sun, 11,300 km wide | 0:08 | 1.018 Suns, 11,270 km ([arXiv:1703.10625](https://arxiv.org/pdf/1703.10625)) |
| Gravity 400,000 times ours (label 430,000) | 0:12 | My calculation: 434,000 |
| White dwarfs shrink as mass is added | 1:42 | My calculation: 8,860 km radius at 0.6 Suns, 5,580 at 1.02, 1,970 at 1.4 |
| Half the width: 16 against 32, then 16 against 16 | 1:48, 2:07 | Follows from pressure needed (1/R⁴) and electron pressure (1/R⁵, then 1/R⁴) |
| Push on the box walls, 7 times | 1:23 | My calculation: 6.8 |
| Limit about 1.4 Suns | 2:15 | My calculation: 1.46, or 1.43 with general relativity; slightly lower for real carbon |
| Chandrasekhar, 19, 1930, first value 0.91 | 2:17 | Memoir above and [MacTutor](https://mathshistory.st-andrews.ac.uk/HistTopics/Chandrasekhar_Eddington/); the memoir also supports "can never rest as a white dwarf" |
| Falls in at up to 70,000 km a second, about a quarter of light speed | 2:38 | Same figure in Fryer and New; it is 23% of light speed |
| Neutron star of 1.4 Suns, 24 km wide | 2:59 | My calculation with a published matter model: 23.9 km |
| New York at the same scale | 2:59 | The map is 96 km across in the source and in the scene |
| 1967, Jocelyn Bell, a pulse every one and a third seconds | 3:10 | 1.3373 s, found November 1967 ([PSR B1919+21](https://en.wikipedia.org/wiki/PSR_B1919%2B21)) |
| Some spin 30 times a second, where a white dwarf would fly apart | 3:29 | My calculation: break-up at one turn in 7.2 s for Sirius B, 1.6 s at 1.38 Suns |
| Fastest known, 716 turns a second | 3:33 | 716.36 ([arXiv:astro-ph/0601337](https://arxiv.org/pdf/astro-ph/0601337)). I found no faster confirmed pulsar in a 2026 search |
| "It's a note" | 3:37 | The tone in the soundtrack measures 717 Hz, within my measuring error of 2 Hz |
| Neutron crowding alone holds 0.7 Suns | 3:46 | My calculation: 0.71 |
| Pressure makes gravity too | 4:02 | Correct. My calculation at the centre of a 2.2 Sun star: pull about 3.7 times that of the matter alone |
| Heaviest well-measured: about 2 Suns | 4:01 | J0740+6620, 2.08 ± 0.07 ([Freire's list of measured masses](https://www3.mpifr-bonn.mpg.de/staff/pfreire/NS_masses.html)) |
| Limit 2.2 to 2.3 Suns, "nobody knows exactly where" | 4:09 | [arXiv:2605.00437](https://arxiv.org/pdf/2605.00437) |

## Could not verify
- The exact share of these supernovae that come from white dwarfs near the limit. Researchers still disagree.
