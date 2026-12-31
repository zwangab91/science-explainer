# Fact-check: The Fourier Transform

Film: `<project files>/fourier-transform/The Fourier Transform.mp4` (4:14). Checked 2026-12-31 against the captions, frames taken from the film, its finished soundtrack, the film's own source code and data, separate calculations written for this check, and the sources listed at the end.

## Verdict: no correction needed

I found no wrong statement in the narration and no wrong number on screen. Every number shown came out the same when I calculated it again with my own code. Three optional touches are listed below, all light.

## Optional improvements

**1. 0:37 to 0:42, two labels sit on the wave above their own.** "C sharp: 554 wiggles a second" lies across the orange A wave, and "E: 659 wiggles a second" lies across the blue C sharp wave. The colors are right, but a quick viewer may match a label with the wrong wave. Moving each label down, closer to its own wave, or adding a dark patch behind it would fix this.

**2. 2:37 to 2:47, the landscape's heights are compressed.** The voice says "The height is how strong each note is." The heights are drawn on a compressed scale (strength to the power 0.62), so a note ten times weaker is still about a quarter as tall. This is normal practice for sound pictures and is in the sources sheet, but not on screen. A small caption such as "heights compressed so quiet notes show" would cover it.

**3. 1:29 to 1:32, "Lagrange and Laplace, 1808: not convinced".** This follows one good biography [2]. Another [3] says Laplace was in favor of accepting the work and that Lagrange was the strong opponent. The spoken line, "Some of the greatest mathematicians in Paris objected", is safe either way, because the 1811 prize report, whose committee included both men, also criticized the work [2]. "Lagrange and others: not convinced" would agree with both sources.

## What was checked and held up

| Time | Claim or picture | Result |
|---|---|---|
| 0:12 to 0:29 | "The real sound of this scene: our own café and our own song, equally loud"; air squeezed and stretched | Right. The café is scaled to exactly the loudness of the song over the 8 s used. The dots crowd together where the line is high. |
| 0:30 to 0:42 | A 440, C sharp 554, E 659 wiggles a second | Right: 440, 554.4 and 659.3. In the finished soundtrack I measure one, two and three tones with strengths 1, 0.60 and 0.80, the same as drawn. |
| 0:55 to 1:04 | Fourier, 1807, heat, a bold claim; an iron ring heated at one spot | Right. The memoir was read on 21 December 1807 [2]. Fourier did use a polished iron ring heated at one point [4]. |
| 1:01 to 1:04 | Four pure waves, "their sum, plus the average" | Right within 5%. The drawn sum uses 39 waves, and the four shown make up all but 3 to 5% of its peak. |
| 1:04 to 1:20 | A point on a circle gives a wave; circles carried by circles add up | Right. The number of circles on the label matches the picture. |
| 1:20 to 1:28 | 400 circles draw a treble clef | Right. My own calculation puts the 400-circle curve within 0.2% of the clef's height everywhere. |
| 1:32 to 1:35 | Later proofs, from Dirichlet (1829) on, settled which shapes work | Right. His proof is generally seen as the first satisfactory one [5]. |
| 1:45 to 2:00 | Wrapped at 317 turns a second the disc balances; at 440 it tips | Right. The balance point moves 17 times farther at 440 than at 317. |
| 2:01 to 2:18 | Three notes: the disc tips at three speeds, by different amounts | Right. My peaks are at 439.5, 554.0 and 659.5, with heights 1, 0.60 and 0.80. The small ripples between them are real and come from using a short piece of sound. |
| 2:18 to 2:23 | 42%, 25% and 33%; "the full transform also records where each wave starts" | Right. |
| 2:25 to 2:39 | Slices make a landscape; left to right is time, front to back is pitch | Right, and the arrows point the right way. |
| 2:40 to 2:47 | With the café back in, 36 of the song's 60 strongest peaks are still there | Right: 36. |
| 2:48 to 3:02 | Keep the peaks, pair them, one number per pair: 240 peaks, 1,817 pairs, 656 and 883 hertz, 0.54 s, 22,049,041 | Right, all of them. This is Wang's method [1]. |
| 3:01 to 3:06 | An index made from millions of songs | Right. Wang already reports over 1.8 million in 2003 [1]. The film labels its own test index as 1,001 songs, 1,000 of them invented. |
| 3:07 to 3:16 | A few numbers match by luck in lots of songs (993 of 1,001); the right place gives 69 pairs in line, the best other song 13 | Right: 993, 69 and 13, at 14.304 s. A wrong song typically gets 21 stray matches out of 1,817. |
| 3:16 to 3:25 | The method knows the recording, not the tune; sung by someone else, 1 pair in line | Right, and Wang says the same [1]. I also tried a synthetic singer in the same key and at the same speed as the recording. In 18 tries, across three ways of singing, the right song never came out on top. |
| 3:24 | Apps that recognize humming use other methods | Right [6]. |
| 3:28 to 3:40 | A few waves give a blur; 1 wave in 25 barely changes the picture; the idea behind JPEG | Right. The average change is under 2 steps out of 255. JPEG drops what the eye would miss, in blocks of 8 by 8 [7]. |
| 3:43 to 3:57 | The cochlea: about 35 mm, coiled; each spot has its own pitch; high near the entrance, low near the center | Right [8, 9]. A, C sharp and E sit 26, 30 and 33% of the way from the center, as drawn. |
| 3:53 to 3:57 | Your ear has already pulled the three notes apart | Right. The notes are 114 and 105 Hz apart, and the ear's own filters are about 78 and 90 Hz wide there [10]. |
| 4:00 to 4:12 | The phone names the song | It really works. I ran my matcher on the finished soundtrack from 0:08 to 0:16, narrator included. It still picked the right song at the right place, 14 pairs against 10. |

## Acceptable simplifications

- **"Practically any shape", "every one you could draw".** There are strange mathematical curves for which this fails, but nobody could draw them.
- **"The app".** The film shows the method published in 2003. Present apps do not publish theirs. The end card names Wang (2003).
- **"You have your recipe."** The tip of the disc gives how much of each note, not where each wave starts. The next caption says so.
- **The ear.** It is not an exact Fourier transform. The caption says so.
- **Whole-picture waves for the photo.** JPEG works in small blocks. The caption says so.
- **1:47 to 1:59, the balance point.** Its distance from the center is drawn three times too large. The caption's "exaggerated" speaks only of the tilt, but covers the idea.

## Could not verify

- How today's commercial apps work inside. The film does not claim to know.
- Greenwood's 1990 paper itself. I used his constants as given in an open paper [8].
- I rebuilt the matcher's calculation, but took the film's index of 1,000 invented songs as it is.

## Sources opened

1. A. Wang, "An Industrial-Strength Audio Search Algorithm" (2003): https://www.princeton.edu/~cuff/ele201/files/Wang03-shazam.pdf
2. MacTutor biography of Fourier: https://mathshistory.st-andrews.ac.uk/Biographies/Fourier/
3. Dictionary of Scientific Biography, Fourier: https://mathshistory.st-andrews.ac.uk/DSB/Fourier.pdf
4. T. N. Narasimhan, "Thermal conductivity through the 19th century", Physics Today: https://physicstoday.aip.org/features/thermal-conductivity-through-the-19th-century
5. "On the history of the Fourier series", Edinburgh Mathematical Society: https://www.cambridge.org/core/services/aop-cambridge-core/content/view/2E133C9A3EB69055C7CD01F0E0D79BD3/S001309150003131Xa.pdf/on-the-history-of-the-fourier-series.pdf
6. Google Research, "The Machine Learning Behind Hum to Search": https://research.google/blog/the-machine-learning-behind-hum-to-search/
7. G. Wallace, "The JPEG Still Picture Compression Standard": https://www.comp.nus.edu.sg/~cs5342/readings/wallace.pdf
8. Human cochlea lengths and Greenwood's constants: https://pmc.ncbi.nlm.nih.gov/articles/PMC2432090
9. Review of cochlear mechanics (35 mm, about 2.5 turns, high notes at the base): https://pmc.ncbi.nlm.nih.gov/articles/PMC4130145

10. Width of the ear's filters, ERB = 24.7 (4.37 F/1000 + 1): https://arxiv.org/pdf/2305.13213

The calculations are in `scripts/fourier-transform/`.
