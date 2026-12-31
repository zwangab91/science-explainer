# Fact-check: Resonance

Film: `<project files>/resonance/Resonance.mp4` (4:02). Checked 2026-12-31 against the captions, frames taken from the film, the film's own source code and accuracy sheet, my own recalculation, and the sources listed at the end.

## Verdict: no correction needed

I found no error in the narration, numbers, labels or arrows. The two bridges, which I was asked to check with extra care, are told correctly. The film avoids both popular mistakes: that London's walkers caused the sway by falling into step, and that the wind broke Tacoma Narrows by simple resonance. There is one optional change of wording, and the accuracy sheet has three points to fix before it goes public.

## The two bridges in detail

**London Millennium Bridge (2:36 to 3:50)**

| Time | Claim or picture | Result |
|---|---|---|
| 2:36 to 2:47 | Opened June 2000; swayed "by up to seven centimetres"; label "each way" | Right. Newland gives about 75 mm at 1 Hz for the centre span and 50 mm at 0.8 Hz for the south span [3]. "Each way" fits: 7 cm each way at 1 Hz means 0.28 g, and 1.86 to 2.45 m/s² (0.19 to 0.25 g) was recorded [1]. Half that sway would give only 0.14 g |
| 2:47 | Soldiers break step on bridges | Right [1] |
| 2:53 | "Who was keeping time? The bridge was" | Fair. The film does not say that walkers fell into step. In the measurements the sideways force followed the bridge's motion, and there was no direct evidence of matching footsteps [1] |
| 2:56 to 3:00 | Pushes left and right, equal on a still bridge | Right. My walker model gives 23 N one way, then 23 N the other |
| 3:03 to 3:12 | The floor carries your foot, the pushes no longer match, and on average each walker shoves the bridge the way it is moving | Right, and the best current explanation: "uncorrelated pedestrians produce positive feedback, through negative damping on average" [1]. The engineers measured it: about 300 N for each metre a second of bridge speed, per person [5]. My model gives 100 to 210. The big and small arrows in the picture match my own run (53, 5, 7 and 40 N) |
| 3:15 | Calm in tests until about 160 people | Right. Published as "about 165" [6] and "as low as 160" [7] |
| 3:20 | "Add a few more, and the shoves beat the friction. The sway grows by itself" | Right. In the film's own setup the sway halves every 17 minutes with 155 people and doubles every 17 minutes with 165, then ever faster. The graph shows this slow start and says "calculated" |
| 3:25 | Not simple resonance, "because the swing times its own pushes" | Right [1] |
| 3:39 to 3:50 | Dampers; then 2,000 people walked across and "it barely moved" | Right. Damping went from 0.5% to 20%, and the peak shaking from 0.25 g to 0.006 g, about 40 times less, in the test with 2,000 people [4] |

**Tacoma Narrows (3:30 to 3:39)**

| Claim or picture | Result |
|---|---|
| "Wind did something similar"; "as the deck twisted, it steered the very wind that was twisting it" | Right. A 2022 full simulation concludes that the twisting "occurs through the aeroelastic fluttering" [8], and the state's own history page also calls it self-excited [9] |
| Not told as simple resonance | Right. Whirls behind a deck at rest would come about 0.8 times a second, 4 times faster than the twisting. Twisting feeds itself above about 9 m/s, and the wind was 18 m/s [8] |
| Reconstruction: November 1940, still point in the middle, 0.2 twists a second, up to 38 degrees | Right. 7 November 1940, one full wave along the span, 0.18 to 0.23 a second, up to 45 degrees [8] |

## Optional improvement

**0:53, "Push to any other rhythm ... She never gets far."** A slower rhythm also works: a push on every second swing. In my run that takes her to 0.93 m, so a viewer may object. Suggested fix if the voice is recorded again: "Push out of step with her, and some pushes help her along". The picture (a push every 2.2 s) is right: she never passes 13 cm. Weight: small.

## Fixes for the accuracy sheet (not the film)

1. The glass paper is by Skeldon, Nadeau and Adams of the **University of Glasgow**, "The resonant excitation of a wineglass using positive feedback with optical sensing", American Journal of Physics 66, 851 (1998). Rose-Hulman only hosts the copy, and the title in the sheet is not the paper's title.
2. The sheet puts 0.1 J at 1 mm of swing. The paper gives it for about 4 mm from side to side, which is 2 mm each way, and for a brandy glass. The push for 2 mm is then the weight of about 4 to 6 g for that glass, or 3 g for a wineglass that rings longer, not 12 g. This makes the film's "sheet of paper" (5 g) safer, not weaker.
3. Add that the note must slide down very slightly as the swing grows. The glass's own pitch falls by 1 to 2 Hz near breaking [2]. A note held exactly still would reach only about 40% of the full swing.

## What else was checked and held up

| Time | Claim or picture | Result |
|---|---|---|
| 0:07 | Each wave pushes about as hard as a sheet of paper weighs | Right in size. I get 2 to 8 g from the measured energies [2] and 1.4 g from the sound level that breaks glasses (125 dB). A sheet of A4 weighs 5 g |
| 0:21 to 0:44 | First push about 10 cm; a whole metre each way after 20 | I get 11 cm and 1.10 m, with my own solver that pushes each time she starts forward |
| 0:46 to 0:52 | About three seconds, set mostly by the ropes | 3.1 s for 2.4 m ropes, 3.2 s at the largest swing |
| 0:53 to 1:01 | "Helps" and "undoes" arrows, a push every 2.2 s | Right; 13 cm at most |
| 1:02 to 1:27 | Five percent lost, so she stops climbing; older pushes fade | Right. She levels off near 1.6 m, and the fading bar shows 95% steps |
| 1:27 to 1:48 | Bar moves 5 mm, one ball answers, then another | I get 19 cm for the matching ball and 7 cm for the next, then 17 and 10 cm. The same balls are picked as in the film |
| 1:49 to 1:55 | Radio, and the inner ear "in much the same way" | Fair. The ear combines a travelling wave with local resonance [10] |
| 1:59 to 2:06 | The rim goes from circle to oval, about 600 times a second | Right; about 630 measured [2] |
| 2:12 | About two thousandths of a millimetre for each push | 0.0018 mm |
| 2:18 | About a thousand pushes carried | 1,114 |
| 2:21 | A few seconds, 2 mm each way, then a flaw opens | Right. It builds up in about 1.8 s for each step of growth. One measured glass broke at about 2 mm each way, and cracks start at the rim [2] |
| 2:29 | One percent low, about 70 times smaller | 70. The graph's curve is drawn to scale |
| 3:50 to 3:59 | Closing words | Right |

## Acceptable simplifications

- "The size of the swing depends on two things" (1:20) leaves out how hard each push is. The film has just said that all pushes are equal.
- The crowd shot sways at 0.5 Hz with the 7 cm label. The 7 cm was measured near 1 Hz, though the centre span also moved at 0.5 Hz.
- "In tests" (3:15): the test was on one span, the north one.
- "Just one steady note" (0:05): near breaking, the note has to slide down by about 3 to 6 hundredths of a semitone [2].
- Older articles, including the 2005 Nature paper [7], say that the London crowd fell into step. The film follows the newer evidence.
- A few researchers think that Tacoma's twisting started in the structure itself, with the wind only supplying energy. The 2022 study tested this and found that the wind is needed [8].

## Could not verify

- I could not open the engineers' own 2001 papers on the London bridge. The 160 to 165 people and the 300 N s/m come from later papers that cite them.
- At the slow 0.5 Hz sway, whether an average walker feeds the bridge depends on how people sense the motion. My model gives +210 if they sense their speed over the ground, and -129 if they sense it relative to the deck. The film says "on average", which the measurements on the real bridge support, and its sheet already states this limit.
- The 5% loss per swing and the pendulums' damping are the maker's own reasonable choices.

## Sources opened

1. Belykh and others, *Emergence of the London Millennium Bridge instability without synchronisation*, Nature Communications 2021: https://pmc.ncbi.nlm.nih.gov/articles/PMC8664840/
2. Skeldon, Nadeau and Adams, American Journal of Physics 66, 851 (1998): https://www.rose-hulman.edu/~moloney/Ph425/ejp_projects_0708/resonant%20wineglass%20excitation%20n%20measurement%20AJP000851.pdf
3. Newland, *Vibration of the London Millennium Bridge: cause and cure*, 2003, first page: https://iiav.org/ijav/content/volumes/8_2003_710551272264886/vol_1/385_firstpage_196081286806609.pdf
4. Taylor, *Damper retrofit of the London Millennium Footbridge*: https://www.taylordevices.com/wp-content/uploads/66-Damper-Retrofit-of-London.pdf
5. Eckhardt and others, Physical Review E 75, 021110 (2007): https://dmabrams.esam.northwestern.edu/pubs/Eckhardt%20et%20al%20-%20Modeling%20walker%20synchronization%20on%20the%20Millennium%20Bridge%20-%20PRE%202007.pdf
6. Belykh, Jeter and Belykh, Science Advances 2017: https://math.gsu.edu/ibelykh/Belykh_Science_Advances.pdf
7. Cornell news on Strogatz and others, Nature 438, 43 (2005), and the paper itself: https://news.cornell.edu/node/281741
8. Song, Kim, Kwon and Choi, Journal of Fluid Mechanics 949, A11 (2022): https://www.cambridge.org/core/services/aop-cambridge-core/content/view/C2CFEF100A9D081515C09310070BEEEB/S0022112022007480a.pdf/
9. Washington State Department of Transportation, Tacoma Narrows Bridge history: https://wsdot.wa.gov/tnbhistory/bridges-failure.htm
10. Reichenbach and Hudspeth, *The physics of hearing*, 2014: https://arxiv.org/pdf/1408.2085

The calculations are in `scripts/resonance/`.
