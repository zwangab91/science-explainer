# Fact-check: Turbulence

Film: `<project files>/turbulence/Turbulence.mp4` (4:20). Checked 2027-01-01 against the captions, frames taken from the film, the film's own source code and accuracy sheet, my own runs of the film's water solver and of a second solver I wrote, my own recalculation of the numbers, and the sources listed at the end.

## Second check: the corrected film (2027-01-01)

**Everything passes except one caption, at 3:40. It counts the proofs wrong, and that wording was my own suggestion in the first check.** I compared the two cuts every half second and read the changes in the source code. Only the intended places differ, and the sentences after each corrected line start at the same times as before.

### To change before it goes public: the caption at 3:40 to 3:50

**On screen now: "As of January 2027: three claimed proofs, none independently confirmed. No prize awarded." and "One adds an outside push. Two need none."**

- **"Three" is too few.** It covers OpenAI's two claims and the one by Alpöge and Buckmaster. But two mathematicians at Fudan University, Lei and Ren, have also posted proofs of their own for the case with a push. One is a simplified, self-contained proof of OpenAI's September result [4]. The other, from December 15, proves a stronger version [22].
- **"None independently confirmed" can be disputed.** Outsiders who prove the same result themselves come close to confirming it. Against that, their papers are not refereed either, and a review dated December 22 still says that the first two claims "await independent validation" [7].
- **Fix, true whatever the count:** "As of January 2027: none of these proofs has passed peer review. No prize awarded." Second line: "Some add an outside push. Others need none." I found no refereed publication of any of them.
- **My mistake:** I had already read Lei and Ren's first paper when I suggested "three claimed proofs, none independently confirmed". I should have counted it.
- **Weight:** small to fix, but it sits on the most searched-for claim in the film. The voice needs no change. Look at the caption once more on the day of publication.

### What passes

**3:40, voice: "In twenty twenty-six, several proofs, built with A.I., claimed that it can. But they are about flows designed to break. They don't tell you what the milk will do."**

"Built with A.I." is true of each announced proof, and "with" is the right word:

| Claim | How A.I. was used |
|---|---|
| OpenAI, September 8 | About 10,000 A.I. agents, with the proof checked by computer in Lean [23]. |
| Alpöge and Buckmaster, November 20 | Their paper says: "We used Anthropic models (Claude) throughout this work". The main idea came from earlier work by Buckmaster and others, and the authors guided the agents [5]. |
| OpenAI, December 31 | Its own list calls these papers "produced by an unnamed internal OpenAI model" [1]. |

Lei and Ren used A.I. less: for technical details and for polishing the text [22]. "Flows designed to break" fits all of them. For openness: I am Claude, made by Anthropic, and so is the maker of this film. Anthropic's models were used in the second claim.

**2:14, label: "Biggest turbulence simulation so far (2026)".** Right, and easy to read.

**4:06, voice: "In perfectly still tea, milk would need years to spread through the glass." Caption: "Years for the specks that make milk white. Weeks for its sugar and salts."** Both right. The white specks need about 9 years to cross half the glass at 20 °C and about 4 years at 60 °C. Sugar and salts need about 1 to 12 weeks. The caption is now white, larger, and on screen until the stirring starts.

**0:11, label: "Slowed down 12 times".** Right. The code plays this shot at one twelfth of real speed. The label is small and grey, but readable.

**0:00, opening frame.** The very first frame now shows the glass of tea, lit. It brightens over the next 0.9 seconds.

**Sound of the new lines.** Every new sentence starts and ends in silence, so no word is cut off. A speech recognizer picked out the key words of both lines. It misheard "built with A.I.", but the pronunciation given to the voice program is right. I cannot listen by ear.

### For the accuracy sheet

The prize row says "Three claims" and "None is independently confirmed". Add the two papers by Lei and Ren [4, 22], and write "None has passed peer review". The other fixes listed at the end of the first check have been made.

# First check: the original film

## Verdict: three things to correct, all in short lines and labels

The story, the physics and the pictures hold up, and the flows really are computed from the equation for water. What needs changing:

1. **3:40 to 3:50, the prize.** There are now three claimed proofs, not two. The third came out on December 31, 2026. "Very special flows" will also age badly.
2. **2:14 to 2:20, the label "Biggest simulation so far".** It is the biggest simulation of turbulence, not the biggest simulation.
3. **4:06 to 4:10, "milk would need weeks".** Weeks is right for milk's dissolved sugar and salts. The white part, which is what we see, would need years.

## Real errors

### 1. The prize scene is out of date, in the voice and in two captions

**3:40, "In twenty twenty-six, two proofs, built with A.I., claimed that it can. They are still being checked. But they are about very special flows." On screen: "December 2026: both proofs await independent confirmation. No prize awarded." and "One adds an outside push. The other needs none."**

Where the claims stand on January 1, 2027:

| Claim | Outside push? | Status |
|---|---|---|
| OpenAI, September 8, 2026 [1, 2] | Yes, a smooth one | Checked by computer in Lean. Not refereed. Critics say the computer version does not match the written proof [3]. Two mathematicians at Fudan University have posted a shorter proof of the same result [4]. |
| Alpöge and Buckmaster, November 20, 2026, updated December 31 [5] | No | The last step is a very large numerical check. Its data were not public on December 22 [7] and were by December 31. Not refereed, and I found no independent rerun. |
| OpenAI, five papers, released December 31, 2026 [1, 6] | No | Says the blow-up also survives small changes to the starting flow. Checked by computer in Lean. Not refereed, and only a day old. |

- **Why it is wrong:** the film says "in 2026, two proofs". The year ended with three. "One adds a push, the other needs none" is now one with a push and two without.
- **Is "still being checked" fair?** Yes, today. A review by three fluid dynamicists, dated December 22, says both of the earlier claims "await independent validation" and that the Clay Institute still lists the problem as unsolved [7]. Clay said in September that the problem "has apparently been settled" and that its own process is deliberately unhurried [8]. Its rules ask for publication, a wait of at least two years and general acceptance [9], so a prize before late 2028 is very unlikely. The voice has no date in it, though, so it becomes false on the day someone confirms or breaks a proof.
- **Is "very special flows" fair?** It fits the two earlier claims. The newest papers claim the opposite for the case without a push: the blow-up happens for a whole range of starting flows around one designed flow, and "blowup itself requires no fine tuning" [6]. "Flows designed to break" is true of all three and stays true whatever the checkers decide.
- **Is "built with A.I." fair?** Yes, for all three.
- **Is "that one asks something else" fair?** Yes, and it is a good line. Blow-up asks if the equation can fail. It does not tell you how milk mixes. I found no claim in OpenAI's list of results, or elsewhere, to have derived the laws of turbulence.
- **Fix that ages well.** Voice: "In twenty twenty-six, several proofs, built with A.I., claimed that it can. But they are about flows designed to break. They don't tell you what the milk will do." Drop "They are still being checked", and let the dated caption carry the status: "As of January 2027: three claimed proofs, none independently confirmed. No prize awarded." and "One adds an outside push. Two need none." *(The voice line was used and is right. The caption wording is replaced by the one in the second check above.)*
- **Weight:** high. It is the newest and most searched-for claim in the film, and it is already out of date. Check the caption again on the day of publication.

### 2. "Biggest simulation so far" leaves out a word

**2:14 to 2:20, label: "Biggest simulation so far / 35,000,000,000,000 points".**

- **Why it is wrong:** a 2025 simulation of rocket exhaust used 200 trillion grid points, almost six times as many [10]. The 35 trillion run is the largest direct simulation of *turbulence* [11]. The voice says this correctly: "the biggest turbulence simulation ever run".
- **Fix:** "Biggest turbulence simulation so far (2026)". The year keeps it true when the record falls.
- **Weight:** small. One label, and the voice beside it is right.

### 3. Milk's white color would need years, not weeks

**4:06 to 4:10, "In perfectly still tea, milk would need weeks to spread through the glass." A faint grey caption adds: "Weeks even for dissolved sugar and salts. Fat droplets are slower still."**

- **Why it is wrong:** milk looks white because light bounces off its fat droplets and its tiny protein clusters, called casein micelles [12]. Measured in water at 20 °C, these clusters spread at about 2.2 × 10⁻¹² square meters per second [13], roughly 240 times slower than sugar. My own estimate from their size gives the same value.
- **The times:** with the film's own formula, they need about 9 years to cross half the glass, or about 4 years in tea held at 60 °C. A stricter measure, the time until the color is even to within 5%, gives 1.5 to 34 years, depending on the temperature and on where the milk starts. Fat droplets are slower again. For dissolved sugar and salts, "weeks" is right.
- **Is the caption enough?** No. It is the line that makes the sentence true, but it is small, grey, at the bottom left and hard to read. It also leaves out the protein, so a viewer still concludes that the white cloud would fade into the tea in weeks.
- **Fix:** voice "In perfectly still tea, milk would need years to spread through the glass." Caption, in white and larger: "Years for the specks that make milk white. Weeks for its sugar and salts." This also makes the ending stronger.
- **Weight:** medium. For the thing on screen, it is off by more than a hundred times.

## The opening

- **First frame:** completely black. The picture fades in over about 0.9 seconds: half bright at 0.5 seconds, clear at 0.95. Many players and folders use the first frame as the thumbnail, so this film would show a black box. Starting on a lit frame would fix it. This is a recommendation, not an error.
- **Clipped words:** none found. I cannot listen by ear, so I checked in two ways. A speech recognizer, run sentence by sentence on the first 41 seconds of both the voice track and the finished sound, found every sentence whole. The loudness curves show a natural start and a fade to silence at the end of each sentence. "Pour milk into a glass of tea" starts cleanly.

## Are the flows really computed from the physics of water?

**Yes, for everything the film says it computed.** I compiled the film's solver and tested it:

- **It solves the right equation.** I wrote a second solver that uses a completely different method, and gave both the same test, a pattern of swirls that breaks up by itself. Their energies agree to within 5.5% the whole way with the film's solver on a coarse grid (64 points a side), and to within 1.5% on a finer one (96). That is how a correct solver behaves.
- **The slow pipe** keeps the dye in a thread 0.02 pipe widths wide from one end to the other. "As straight as a ruler" is right.
- **The fast pipe**, at 9 times the speed and with the same bump, starts with the same thin thread. By the far end the dye is about ten times wider and keeps changing. Dye mixed evenly through the whole pipe would be 18 times wider.
- **Both milk pours.** I recomputed the first 0.87 seconds of each and laid them beside the film at 2:26. The clouds match, arm by arm and curl by curl, in both halves of the picture, so this is solver output and not an artist's drawing. The two pours start 0.22 mm apart. After 0.85 seconds, 58% of the milk is in different places, while the average depth is almost the same. That is exactly the point the film goes on to make about averages.
- **Water, not something thicker.** The glass is 7 cm wide, the stream 5 mm wide at 35 cm/s, and the stickiness is that of water at 20 °C. Milk is 3% heavier than the water, which matches its measured density [12].
- **What is not computed** is listed in the accuracy sheet: the stream above the surface, the small ripples, and a correction for swirls smaller than the grid. The film itself says that catching every swirl takes a billion points. Its own grid has 5 million. No number in the film is taken from these flows.

## What was checked and held up

| Time | Claim or picture | Result |
|---|---|---|
| 0:11 to 0:18 | Nobody can work it out on paper from the laws of water, even on average | Right. Feynman says it in almost the same words [14], and a 2024 review still finds no full derivation [15]. |
| 0:18 to 0:22 | Feynman: very old, not solved | Right. The sentence is in volume I, chapter 3, 1963 [14]. |
| 0:22 to 0:26 | A century and a half of trying | Right: 143 years since Reynolds, 149 since Boussinesq. |
| 0:31 to 0:50 | Reynolds, 1883, dye in a glass pipe; 9 times the speed | Right. The two computed pipes differ only in speed. |
| 0:52 to 1:07 | Momentum against stickiness; the balance tips near 2,000 | Right: 2,040 ± 10 in a pipe [16]. "Can grow" is the right strength, since a very smooth pipe stays calm far above that. |
| 1:09 to 1:24 | Two rings crash and break into smaller swirls | Right. It follows the Harvard experiments, at nearly the same strength [17]. |
| 1:27 to 1:35 | Richardson's rhyme, 1922 | Right, word for word [18]. |
| 1:37 to 1:44 | Stickiness wins at the smallest sizes, motion becomes heat | Right. |
| 1:48 to 1:50 | The rule since the 1840s; "1822 to 1845" | Right: Navier 1822, Stokes 1845. |
| 2:06 to 2:10 | About a billion points for a stirred glass | Right as a rough figure: 1.1 billion. |
| 2:11 to 2:14 | Ten million billion for an airliner | Right as a rough figure: 10¹⁶ in the standard table [19]. |
| 2:14 to 2:19 | Biggest turbulence simulation, about three hundred times too small | Right: 32,768³ is 35 trillion points, 284 times fewer than 10¹⁶ [11]. |
| 2:08 to 2:20 | The three cubes | Right. Their volumes match the numbers. |
| 2:22 to 2:28 | Moved by a fifth of a millimeter, a different cloud | Right: 0.22 mm in the code. |
| 2:40 to 2:54 | Averaging always leaves one unknown too many | Right. This is the closure problem. |
| 2:57 to 3:05 | Engineers use tuned guesses, good enough for airplanes | Right. |
| 3:08 to 3:17 | Kolmogorov, 1941: eight times smaller, half as fast | Right: the cube root of 8 is 2. The three drawn swirls have the right sizes and speeds. |
| 3:17 to 3:20 | It holds in tides, wind and the lab | Right. The tidal measurements are from 1962 [20], the rest from a review [15]. |
| 3:20 to 3:26 | Well, almost; rare violent bursts | Right [11, 21]. |
| 3:26 to 3:30 | Nobody has derived it from the laws of water alone | Right [15]. |
| 3:31 to 3:40 | Million-dollar prize, set in 2000, asks if the speed can run off to infinity | Right [9]. |

## Acceptable simplifications

- **"Half as fast"** is the average behavior, and only for swirls between the largest and the smallest. Measured values differ by a few percent. The film says "about" and "almost".
- **Kolmogorov's result for third powers** can be derived from the equation, but only with extra assumptions about the flow. "Alone" in the film's sentence covers this.
- **Water at 20 °C stands in for hot tea.** Hot tea is about half as sticky, so a real glass would be somewhat more turbulent.
- **Slow motion.** "Slowed down 4 times" is right where it is shown. Later milk shots run 12 to 17 times slow without a label. A short "slowed down 12 times" would help but is not needed.
- **"The average"** comes from two pours and all directions around the glass, and the caption says so.
- **Spirals and cubes** are diagrams.

## Fixes for the accuracy sheet

- The prize row: add the third claim (December 31, 2026), and say that Alpöge and Buckmaster have now published their numerical data.
- The record row: add "of turbulence", and name the 200 trillion point rocket simulation.
- The milk row: add the protein clusters, 2.2 × 10⁻¹² m²/s, years.
- The opening line says every "cloud, swirl, dye thread and ring" is a computed flow. The three spirals in the Kolmogorov scene are drawn, as the sheet says further down. Write "every flow" and name the exception.

## Could not verify

- **Whether any of the three proofs is correct.** No refereed check exists yet, and I did not try one myself. Lei and Ren's own proofs of the case with a push [4, 22] are the closest thing to an outside confirmation.
- **The sound by ear.** See above.
- **Reynolds's 1883 paper, and the originals by Navier, Stokes and Kolmogorov.** I relied on later papers that describe them.
- **The full text of the 1962 tidal paper.** I read its summary page.
- **The ring crash, the turbulence box and the stirring.** I read their code but did not run them again. They use the same solver as the flows I did run.

## Sources opened

1. OpenAI, [list of mathematics results and history](https://github.com/openai/math), entries of September 8 and December 31, 2026
2. Constantin, Ignatova and Vicol, [arXiv 2609.20803](https://arxiv.org/abs/2609.20803), which describes the September construction and does "not claim to have verified" it
3. Bastounis, Circelli and Hansen, [arXiv 2610.08144](https://arxiv.org/abs/2610.08144)
4. Lei and Ren, [A Simplified Proof of Finite-time Blowup of Navier-Stokes with Smooth Forcing](https://arxiv.org/abs/2611.41379), November 2026
5. Alpöge and Buckmaster, [paper and data](https://github.com/tristanbuckmaster/navier-stokes), and [Terence Tao's comments](https://terrytao.wordpress.com/2026/11/20/unforced-euler-singularity-unforced-navier-stokes-singularity-and-the-generalized-riemann-hypothesis/)
6. OpenAI, *Robust blowup in unforced 3D Navier–Stokes*, parts I to V, December 2026 (linked from source 1)
7. Newton, Gibbon and Sreenivasan, [Recent AI Constructions of Navier–Stokes Singularities](https://arxiv.org/abs/2612.09131), version of December 22, 2026
8. Clay Mathematics Institute, [Navier-Stokes announcement](https://www.claymath.org/news/navier-stokes-announcement/), September 11, 2026, and [update](https://www.claymath.org/news/millennium-prize-problems-update-2/), December 23, 2026
9. Clay Mathematics Institute, [Navier–Stokes problem](https://www.claymath.org/millennium/navier-stokes-equation/) and prize rules
10. Wilfong and others, [arXiv 2505.07392](https://arxiv.org/abs/2505.07392), 2025
11. Oak Ridge National Laboratory, [35 trillion grid points](https://www.ornl.gov/news/frontier-simulations-test-turbulence-theories-record-35-trillion-grid-points), February 2026
12. University of Guelph, [Physical properties of milk](https://books.lib.uoguelph.ca/dairyscienceandtechnologyebook/chapter/physical-properties-of-milk/)
13. Physical Chemistry Chemical Physics, 2026, [casein micelles measured by light scattering](https://pubs.rsc.org/en/content/articlehtml/2026/cp/d5cp04216j)
14. [The Feynman Lectures on Physics, volume I, chapter 3](https://www.feynmanlectures.caltech.edu/I_03.html)
15. McComb, [arXiv 2403.13962](https://arxiv.org/abs/2403.13962)
16. Avila and others, Science 2011, [The Onset of Turbulence in Pipe Flow](https://homepages.warwick.ac.uk/staff/D.Barkley/Research/Papers/Science2011Avila.pdf)
17. McKeown and others, [arXiv 1908.01804](https://arxiv.org/abs/1908.01804)
18. Lynch, [chapter with Richardson's rhyme](https://maths.ucd.ie/~plynch/Dream/Book/CHAP02.pdf)
19. Spalart, [Strategies for turbulence modelling and simulations](https://cfd.spbstu.ru/agarbaruk/doc/2000_Spalart_Strategies%20for%20turbulence%20modelling%20and%20simulations.pdf), table 1
20. Grant, Stewart and Moilliet, 1962, [Turbulence spectra from a tidal channel](https://www.cambridge.org/core/journals/journal-of-fluid-mechanics/article/turbulence-spectra-from-a-tidal-channel/AFFA9E09796500E668F411DCA7C26E07) (summary page)
21. Yeung, Sreenivasan and Pope, [Physical Review Fluids 3, 064603](https://tcg.mae.cornell.edu/pubs/Yeung_SP_PRF_18.pdf), 2018
22. Lei and Ren, [Finite-time Blowup of Navier-Stokes with Gevrey Forcing](https://arxiv.org/abs/2612.23519), December 15, 2026
23. Wikipedia, [Navier–Stokes existence and smoothness](https://en.wikipedia.org/wiki/Navier%E2%80%93Stokes_existence_and_smoothness), read January 1, 2027

The calculations are in `scripts/turbulence/`.
