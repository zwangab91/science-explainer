# The Fourier Transform: sources and accuracy

The question: how does an app name a song? The film answers it with a real, working matcher run on the film's own sound.

## What is calculated, not drawn by hand
- **The café sound.** Our own arrangement of "Ode to Joy" (Beethoven, 1824, public domain) for a synthetic trio, mixed at equal loudness with eight synthetic talkers, cup clinks and room rumble. The waveforms at 0:12 to 0:29 are this sound. The phone "listens" from film time 8 s to 16 s.
- **The matcher.** Peaks of short sound slices, pairs of peaks (pitch 1, pitch 2, time gap), one number per pair, look-up in an index, then counting how many matches agree on one position. This is the method of Wang (2003). Slices are 0.128 s long, one every 0.032 s.
- **The test.** Index of 1,001 songs: ours plus 1,000 invented by a program with the same instruments, in random keys, tempos, chords and tunes. The 8 s sample gives 240 peaks and 1,817 pairs. The right song has 69 pairs in line, at 14.304 s (true start 14.3 s). The best wrong song has 13. 992 of the 1,000 wrong songs have at least one stray match. The right song still wins with the café 9 dB louder than the song.
- **"36 of the song's 60 strongest peaks are still there"**: peaks of the clean song that are also peaks of the mix, within one step in time and pitch.
- **The sung version**: the same tune by a synthetic voice, other key and tempo. It puts 1 pair in line with our recording, less than chance matches elsewhere, so the method does not find it.
- **The winding disc.** The wave runs 0.07 s and fades in and out. The dot is the average position of the wound wire, which is the Fourier integral. The tilt is proportional to it (160 degrees per unit, exaggerated). The curve under the disc is the size of the same number at each speed. The small ripples between peaks are real: they come from using a short piece of sound.
- **The iron ring.** Exact solution of the heat equation on a ring, from one hot spot. The four waves are its first four terms, to the same scale as the sum.
- **The clef.** The outline of the glyph turned into 400 circles by a discrete Fourier transform. It uses 4,096 points along the outline.
- **The landscape.** Height is the strength of each pitch in each slice, compressed (power 0.62) so weak notes show (captioned). The café is added as sound, before the strengths are taken.
- **The photo.** Whole-picture cosine transform of a frame of this film. Keeping 1 wave in 25 leaves a picture 41.5 dB from the original, 1 in 100 leaves 39.4 dB.
- **The ear.** Positions from Greenwood's human map, F = 165.4 (10^(2.1x) - 0.88), x measured from the center end. A4, C sharp 5 and E5 land at 26%, 30% and 33%.

## Simplifications
- "Practically any shape": Fourier's own statement was broader than he could prove. Conditions came later (Dirichlet 1829 and after). A sum of smooth waves overshoots slightly beside a jump, visible in the film.
- "Some of the greatest mathematicians in Paris objected": Lagrange above all. Biographies disagree about Laplace: MacTutor counts Laplace among the critics, the Dictionary of Scientific Biography says Laplace favored the work. The film therefore says "Lagrange and others". The 1811 prize report, whose committee included both, also criticized it. The objection concerned the expansion of functions in such series, and its generality and rigor.
- Fourier wrote of sines and cosines. The picture of circles on circles is a later way to show the same sum.
- The full transform also records where each wave starts (its phase). The song matcher does not use that; it is captioned.
- "Finds the one recording that fits": commercial apps have changed since 2003 and do not publish their present method. Apps that recognize humming use other methods. Captioned.
- "Millions of songs": Wang (2003) reports about 1.8 million tracks already then.
- JPEG uses a cosine transform on blocks of 8 by 8 pixels, a close relative of the Fourier transform. The film uses the whole picture.
- The ear is not an exact Fourier transform. Its shiver is widened and enlarged in the picture. The spiral's proportions are schematic; the real one has about 2.6 turns and is about 33 to 35 mm long.
- Waves are shown in slow motion. The three demonstration notes are pure sine waves at 440, 554 and 659 hertz with strengths 1, 0.6 and 0.8, and those are the sounds you hear.

## Sources
- A. L.-C. Wang, "An Industrial-Strength Audio Search Algorithm", ISMIR 2003. https://www.princeton.edu/~cuff/ele201/files/Wang03-shazam.pdf
- J. Fourier, *Théorie analytique de la chaleur*, 1822; memoir read 21 December 1807. Biography: https://mathshistory.st-andrews.ac.uk/Biographies/Fourier/
- Fourier in the Dictionary of Scientific Biography: https://mathshistory.st-andrews.ac.uk/DSB/Fourier.pdf
- On the history of the Fourier series, Proc. Edinburgh Math. Soc. https://www.cambridge.org/core/services/aop-cambridge-core/content/view/2E133C9A3EB69055C7CD01F0E0D79BD3/S001309150003131Xa.pdf/on-the-history-of-the-fourier-series.pdf
- D. D. Greenwood, "A cochlear frequency-position function for several species, 29 years later", JASA 87, 2592 (1990); constants and coil counts as given in https://pmc.ncbi.nlm.nih.gov/articles/PMC2394499
- Apple, Shazam and privacy: the app sends a fingerprint, not the recording. https://www.apple.com/legal/privacy/data/en/music-recognition/
