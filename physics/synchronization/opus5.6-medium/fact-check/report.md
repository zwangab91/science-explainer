# Fact-check: Synchronization

Film: `<project files>/synchronization/Synchronization.mp4` (4:06). Checked 2026-12-31 against the captions, frames and sound taken from the film, the film's own source code and saved motion, separate simulations written for this check, and the sources listed at the end.

## Verdict: one spoken line to correct, and one caption to add

The metronome story, which is most of the film, is right and well supported. The line about heart cells says more than is known. The firefly result is reported correctly, but nothing on screen tells viewers that it is new and not yet peer reviewed.

## Real errors

**1. 3:41 to 3:43, "Every one can beat on its own." Many cannot.**

- **Said:** "Each heartbeat starts in a cluster of about ten thousand cells. Every one can beat on its own."
- **Why it is wrong:** the cell count is fine, but many cells from this cluster stay silent when they are alone. In a study of single human cells, 8 of 20 did not beat, and 4 of those 8 stayed silent even with an adrenaline-like drug [1]. In guinea pigs, 23 of 34 were silent [2]. A 2022 article says that more than half of the isolated cells are of this quiet kind, and that some cells in the intact cluster also do not fire [3].
- **Fix:** "Many of them can beat on their own." The next line, "But they nudge their neighbors, and so they beat as one", can stay.
- **Weight:** light to medium. It is one word, but it is a plain statement about the heart, and it is not true.

**2. 3:06 to 3:18, the firefly experiment needs a label**

- **Said:** "When it blinked just before the firefly was due, the firefly hurried. When it blinked just after, the firefly waited a little longer."
- **What is right:** this is what the researchers report: 127 males, one at a time, in a dark tent at Congaree [4, 5].
- **What is missing:** it rests on one preprint from January 2026. The university's own news item says it was posted "ahead of peer review" [5]. I searched and found no peer-reviewed version so far. The preprint also describes a tendency, not a law: the fireflies "typically" reacted this way, they rarely flashed on every blink, and some ignored the lamp completely [4]. The film gives none of this on screen. Only the sources sheet does.
- **Fix:** no new voice needed. Add a caption while the tent is shown: "A 2026 study, not yet peer reviewed. True on average, not every time."
- **Weight:** light. The film does not claim more than the study does, but it does present it as settled.

## Optional improvements

- **0:10, "What a racket."** By then they have been running for almost 15 seconds and are already more than half in step (agreement 0.7, where 1 is perfect). The scene starts 4 seconds after the metronomes do. Starting it at zero would make the opening messier and the change clearer.
- **3:34 to 3:37, the glow running over the heart.** It spreads evenly from the pacemaker cells over everything, even the big blood vessels. In a real heart the signal crosses the upper chambers, passes through one relay point, and then the left lower chamber lights up from the tip upward, with its base usually last [6]. Letting the glow stop at the upper chambers would avoid the question.
- **2:14 to 2:53, the clock faces.** The minute hand says 24 minutes past, but the hour hand stands almost at two. In `sets.js`, the hour hand's starting angle should be 0.73, not 0.95.

## What was checked and held up

| Time | Claim or picture | Result |
|---|---|---|
| 0:01 to 0:28 | 24 metronomes started at random reach one beat in about half a minute | Right. The film's data give 0.99 at 28 s. In my own simulation, eight new random starts all reached at least 0.999 after a minute. Six of them were above 0.95 at 30 s, the slowest at 0.78. |
| 0:01 to 0:34 | The clicks you hear | They are the simulated ticks, exactly on time. |
| 0:35 to 0:46 | Without the cans, still a racket after ten minutes | Right. Agreement in the film's data is about 0.2 at the start and 0.06 to 0.09 at ten minutes. Mine ends between 0.1 and 0.35 after five minutes. |
| 0:47 to 1:00 | A heavy weight hides below the pivot; weight goes right, board rolls left | Right. The two are exactly opposite. The board moves 5 mm, one mark. |
| 1:11 to 1:22 | The board feeds the one ahead and drains the one behind; swings of 49° and 40° | Right. My simulation gives 49° and 40° too. |
| 1:23 to 1:32 | A big swing takes longer; 4% here | Right. 50° against 20° gives 4.2%. |
| 1:32 to 1:40 | "Here is the key": the one ahead slows down, so the gap closes | Right, and this is the test I cared about most. When I made big and small swings equally fast and changed nothing else, the 24 metronomes never fell into step, not even after five minutes. |
| 1:49 to 2:07 | It grows like a snowball; board travel from 2 to about 5.5 mm | Right. Pantaleone links this to a standard theory of crowds falling into step [7]. |
| 2:08 to 2:13 | One set 25% faster never joins | Right. 123 ticks in 30 s, against 100 or 101. |
| 2:14 to 2:33 | Huygens, 1665, kept to his room, two clocks side by side, within half an hour, always opposite | Right. His letter says he had to keep to his room for a few days, that the clocks hung one or two feet apart, and that they agreed again within half an hour [8]. |
| 2:32 | "An odd kind of sympathy" | Right. It is the English wording of his letter as read to the Royal Society on 1 March 1665 [9]. |
| 2:34 to 2:42 | Curved plates make big and small swings take equal time | Right [9, 10]. My calculation gives identical times for 20° and 50°. |
| 2:42 to 2:53 | Swinging together drains energy through the frame; opposite does not | Right. This is the accepted explanation [9, 10], and Pantaleone gives the same one [7]. |
| 2:54 to 3:05 | Congaree, South Carolina, a few weeks each spring, in unison | Right. The Park Service says about two weeks, mid-May to early June [11]. |
| 3:19 to 3:34 | The one rule, given to 1,000 simulated fireflies, brings them into step | Right for the simulation, which is labelled. I also tried the exact response curve fitted in the preprint, and the crowd still fell into step (0.82 to 0.98 after 40 s). |
| 3:35 to 3:41 | Something like this in your chest; about ten thousand cells | Right [12]. The glowing spot is in the right place. |
| 3:43 to 3:46 | They nudge their neighbors, and so they beat as one | Right [12]. |

## Acceptable simplifications

- **Two metronomes do not always end up together.** In one careful experiment, 49 of 100 runs ended opposite instead [13]. With ordinary settings and a light board, in step is the usual result [7]. The sources sheet says so.
- **The gap closes, then overshoots.** The two swap places by about 15° before they settle. The film jumps ahead to the settled state.
- **Different causes under one title.** Metronomes, clocks, fireflies and heart cells do not work in the same way. The film says clearly that Huygens' clocks need another reason, and says only "something like this" for the heart.
- **The firefly rule's details matter.** With a much more abrupt reaction than the one measured, my simulated crowd only partly agreed. "Simulation" on screen is the right word.
- **"Slowed down 2 times" and "3 times"** are really 2.3 and 3.2 in two places.

## Could not verify

- How large the fireflies' shifts are. The numbers are in figures and a supplement that I could not read. The film draws a shift of about one sixth of a beat.
- The film's metronome weights and friction. They are typical values, not measured ones. With a board 25 times heavier, my crowd needed about five minutes.

## Sources opened

1. Single human pacemaker cells: https://pmc.ncbi.nlm.nih.gov/articles/PMC6138244
2. Silent pacemaker cells in guinea pigs: https://pmc.ncbi.nlm.nih.gov/articles/PMC8063038
3. Silent cells in the pacemaker cluster, 2022: https://pmc.ncbi.nlm.nih.gov/articles/PMC9780451
4. Martin and others, bioRxiv preprint, January 2026: https://www.biorxiv.org/content/10.64898/2026.01.19.700439v1.full
5. University of Colorado, 12 March 2026: https://www.colorado.edu/today/2026/03/12/south-carolina-swamp-researchers-uncover-secrets-firefly-synchrony
6. How the signal spreads in normal hearts (PNAS): https://www.sci.utah.edu/~macleod/conferences/vvred06/Materials/PNAS_ECGI_Normals.pdf
7. J. Pantaleone, "Synchronization of metronomes" (2002): https://www.uaa.alaska.edu/academics/college-of-arts-and-sciences/departments/physics-and-astronomy/_documents/metro.pdf
8. Huygens' letter no. 1335, in French: https://dbnl.org/tekst/huyg003oeuv05_01/huyg003oeuv05_01_0138.php
9. Wiesenfeld and others on Huygens' clocks: https://mulyanto.staff.uns.ac.id/wp-content/blogs.dir/406/files/2012/02/wiesenfeld-huygens.pdf
10. Wiesenfeld and Borrero-Echeverry (2011): https://schatzlab.gatech.edu/Library/Wiesenfeld2011.pdf
11. National Park Service on Congaree's fireflies: https://home.nps.gov/rlc/ogbfrec/synchronic-firefly-research-at-congaree.htm
12. Review of the pacemaker cluster: https://pmc.ncbi.nlm.nih.gov/articles/PMC8068396
13. "Huygens' synchronization experiment revisited: Luck or skill?": https://arxiv.org/pdf/1805.05070

The calculations are in `scripts/synchronization/`.
