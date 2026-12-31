# Working notes for "The Fourier Transform"

What the film-maker noted for later films: the story, reusable code, and traps in the physics and the pictures.


Files: film 4:14, srt, sources-and-accuracy.md, rebuild package.

Story: a phone in a noisy café names a song. One messy wave, then notes add up, Fourier's hot iron ring (1807), circles draw a treble clef, wind the wave round a disc and see when it tips, song landscape, peaks as stars, pairs of stars in an index, photo from waves, the ear. Closing idea: "Every sound is a stack of pure notes."

Reusable parts (src/):
- dsp.py: a real, working song matcher after Wang (2003), run on the film's own café sound and 1,000 invented songs. Result: 69 pairs in line against at most 13 for a wrong song; still wins with noise 9 dB louder.
- film.py: winding disc (tilt = centre of mass = the Fourier integral), circles drawing any font glyph, heat on a ring, spectrogram landscape, cochlea with Greenwood's map, photo rebuilt from cosine waves.
- bl/cafe.py: Blender café at dusk with phone, cup and blurred people, as separate layers.
- kit.py, eng.py: moderngl drawing on the processor, about 1 s a frame at 1080p.

Accuracy traps:
- This matcher finds one recording, not a tune: the same tune sung by someone else fails. Captioned; humming apps use other methods.
- Commercial apps don't publish their present method. Say "after Wang (2003)".
- "Any shape" is loose: Fourier claimed more than he could prove. Say "practically any".
- Epicycles are a later picture of Fourier's sines and cosines.
- JPEG uses a cosine transform on 8 by 8 blocks, not a whole-picture Fourier transform.
- The ear is not an exact Fourier transform.

Production traps:
- Kokoro says "Fourier" like "four-year". vo.py swaps the phonemes to "FOOR-ee-ay".
- Fading only colour makes glowing lines pop in. Fade the line's radius too, and fade solid surfaces to the background colour, not black.
- Check frame-to-frame changes on the finished film (glitch.py), then look at each jump that is not a planned cut.
- Film grain keeps SSIM against the mp4 near 0.95 even when the rendered frames are identical. Compare raw frames as well.
