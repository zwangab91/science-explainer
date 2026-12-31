# Fact-check: Chaos

Film: `<project files>/chaos/Chaos.mp4` (4:30). Checked 2026-12-31 against the captions, frames taken from the film, the film's own source code and saved weather data, separate calculations written for this check, and the sources listed at the end.

## Verdict: the narration is right. Two small on-screen numbers to fix.

Both are light. One is a printing slip in the Lorenz table, the other a rounding effect in the proton clock.

## Real errors

**1. 1:57 to 2:18, two numbers in the printed table have lost a zero**

- **Shown:** row 8 reads "-1.297" and row 14 reads "-1.715". They are easy to read in the close-up from about 2:05 to 2:15.
- **Why it is wrong:** the calculation behind the table gives -10.297 and -10.715. The code that drops the leading zero, so that 0.506 prints as .506, also removes the zero from "10.". The curve beside the table is drawn from the right values, so table and curve disagree.
- **Source:** own calculation of the same equations. The other 19 rows match.
- **Fix:** in `film.py`, function `paper_base`, drop the zero only when the number is smaller than 1 in size. Then row 8 reads "-10.297" and row 14 reads "-10.715".
- **Weight:** light, but this scene is about a number that lost digits on paper, so a careful viewer may well look.

**2. 1:55, the proton clock stops at 14.5 s, but the pair really parts at 14.2 s**

- **Said:** "And it buys us about fourteen seconds." This is right.
- **Shown:** the clock passes 14.2, 14.3 and 14.4 s with "together for", then shows "14.5 s, then they part" for about a tenth of a second while the scene is already fading.
- **Why it is wrong:** the film's calculation takes steps that are a little too large for a gap this small. With steps half as long, the film's own code gives 14.17 s. My separate calculation, with 33-digit numbers and a different method, also gives 14.17 s. The other three times (3.97, 7.29 and 11.03 s) are right.
- **Fix:** in `film.py`, use `sub=120` instead of `sub=60` for the pendulum runs. The clock then stops at 14.2 s. As a bonus, viewers get to see the fourth pair part before the scene ends. The sources sheet says "14 to 15.5 s" and can say 14.2 s.
- **Weight:** light.

## What was checked and held up

| Time | Claim or picture | Result |
|---|---|---|
| 0:01 to 0:22 | Same size, same weight, one a hair's width ahead; they move as one, then part | Right. The starting gap is 0.07 mm, a real hair's width. They are 10 cm apart after 3.97 s. |
| 0:23 to 0:29 | Nobody can tell you whether it will rain on a given day three months from now | Right for day-by-day forecasts. Seasonal forecasts give averages, not days. |
| 0:31 to 0:47 | Eclipse of 16 July 2186, off South America, almost seven and a half minutes; moving shadow with clock | Right. 7 min 29 s, longest at 7.4° N, 48° W [1]. The film's path is within 1 km of the published one at the six times I compared. |
| 0:50 to 0:59 | Same start, same motion, twice | Right. The film calculates it twice and checks that both are identical. |
| 1:02 to 1:17 | The gap multiplies: hair, fingertip, hand; gauge from 0.07 mm to 58 cm | Right. The gap also shrinks at moments, and the voice says "on the whole". |
| 1:18 to 1:24 | An ordinary pendulum: ten swings later, still about a hair | Right. The gap grows from 0.07 to 0.13 mm. The gauge shows this. |
| 1:28 to 1:46 | Hair 4 s, virus 7 s, atom 11 s, proton about 14 s; "forty billion times finer" | Right: 3.97, 7.29, 11.03 and 14.17 s. A proton is 1.7 millionths of a nanometer across, 42 billion times less than the hair. |
| 1:49 to 1:55 | Ten times better buys about one more second | Right. My average over 24 nearby starts is 0.93 s, between 0.7 and 1.3. |
| 1:56 to 2:19 | Lorenz, 1961, .506 instead of .506127, coffee, new weather nothing like the old | Right [2, 3, 4]. He retyped a whole row of rounded numbers, of which .506 is the famous one. |
| 2:23 to 2:35 | A modern weather model, started from 1 January 2026, and its twin with temperatures nudged by about a third of a degree | Right. The nudge in the data is typically 0.30 °C, at most 1.1. |
| 2:36 to 2:40 | Two of the best weather maps of the same day disagree by about that much | Right. I compared two leading analyses on four other dates: 0.2 °C high up, 0.5 °C near the ground. |
| 2:41 to 2:48 | Day 5 the same; day 12 the clouds begin to disagree | Right. In the data the difference is 5% of that between two unrelated days on day 5, and 32% on day 12. |
| 2:50 to 2:57 | Day 19, New York -15 °C and +4 °C, 1.5 km up | Right. I get -15.6 and +2.9 with simpler averaging between grid points. Near the ground it is about -8 and +8, so "deep freeze" is fair. |
| 2:59 to 3:11 | What the butterfly effect does and does not mean | Right, and it matches Lorenz's own caution [2]. |
| 3:13 to 3:25 | Ten days now, up to five more, a wall near two weeks, AI work that hints at further | Right [5, 6]. "Might" and "hints" are the right words: the AI result needed starting conditions tuned afterwards. |
| 3:32 to 3:41 | About fifty runs; 35 with rain means 70% | Right. The European center runs 51 [7]. |
| 3:48 to 3:59 | A thousand pendulums: no single one can be followed, but the crowd settles to a fixed shape | Right, and better than an analogy. The orange curve can be worked out from the energy alone, without following any pendulum. My curve from theory matches the film's to 3 pendulums in 1,000. The crowd reaches it after about 7 s. |
| 4:06 to 4:12 | Planets are chaotic too; a gap takes about ten million years to grow ten times | Right for the inner planets, as the label says [8]. |

## Acceptable simplifications

- **3:42 to 4:04, crowd and season.** The crowd shows why averages can be known when single paths cannot. The season itself comes from the tilt of the Earth. The film uses the crowd as a picture, not as the cause.
- **4:07, "weather: about 5 days".** This fits large weather systems. Small storms lose their way within hours, and the film's own model is slower (about 8 days). The sources sheet says so.
- **2:23 to 2:57, the model.** It is a coarse model that mixes physics and machine learning. Models of this kind let very tiny errors grow too slowly [9]. The film avoids the problem by starting with an error of realistic size, not a butterfly.
- **3:38, "they tell you, seventy percent".** Forecast centers correct the raw count before they publish it. The sources sheet says so.
- **No friction.** The caption at 0:52 says so.

## Could not verify

- I did not rerun the weather model. I read its saved results.
- I read summaries of the papers in [5], [6] and [9] through a web reader, not every page.

## Sources opened

1. EclipseWise (Espenak), path of the total solar eclipse of 16 July 2186: https://eclipsewise.com/solar/SEpath/2101-2200/SE2186Jul16Tpath.html
2. MIT Technology Review, "When the Butterfly Effect Took Flight": https://www.technologyreview.com/2011/02/22/196987/when-the-butterfly-effect-took-flight/
3. APS News, "This Month in Physics History" (Lorenz, winter of 1961): https://aps.org/publications/apsnews/200301/history.cfm
4. Motter and Campbell, "Chaos at Fifty": https://arxiv.org/pdf/1306.5777
5. Zhang and others 2019, "What Is the Predictability Limit of Midlatitude Weather?": https://texmex.mit.edu/ftp/pub/emanuel/PAPERS/Zhang_etal_2019.pdf
6. Vonich and Hakim 2025: https://arxiv.org/abs/2504.20238
7. ECMWF fact sheet, ensemble weather forecasting: https://www.ecmwf.int/node/25419
8. Laskar, "Is the Solar System Stable?": https://arxiv.org/pdf/1209.5996
9. Selz and Craig 2026, on AI weather models and the butterfly effect: https://publikationen.bibliothek.kit.edu/1000194866 , and Eos on their 2023 paper: https://eos.org/research-spotlights/ai-meets-its-match-the-butterfly-effect
10. WeatherBench 2 data (ECMWF analysis and ERA5), read directly for the comparison at 2:36: https://storage.googleapis.com/weatherbench2/datasets/
