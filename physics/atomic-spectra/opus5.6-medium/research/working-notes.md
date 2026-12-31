# Working notes for "Atomic Spectra"

What the film-maker noted for later films: the story, reusable code, and traps in the physics and the pictures.

- Made 2026-12-31 (4:42, 1080p30). Corrected the same day after the fact-check (Payne passage).
- Story: Comte says we can never know what stars are made of; prism and the Sun's dark lines; salt flame; gas tubes as bar codes; hydrogen's staircase (each drop one color); guitar-string waves; cooler gas removes light; helium found in the Sun; Payne finds stars are almost all hydrogen, then today's count in 1,000 marbles (921 H, 78 He, 1 other); viewer reads Vega's spectrum.
- Reusable: synth.py calculates the Sun's and Vega's spectra line by line (atmosphere, VALD line list and hydrogen profiles from the open Korg.jl repo); spectra.py turns wavelengths into screen colors; optics.py traces a real glass prism; film.py has a real star field whose stars unfold into spectra; plates.py has Blender prism, burner, gas tube and marble sets, lit live with overlays; music where each spectral line is a note.
- Order: synth.py, plates.py, vo.py, patch_vo.py, audio.py, run.sh (`run.sh N` redoes one 8 s piece), ffmpeg concat.
- Accuracy: calculated hydrogen beta is too strong and calcium K too weak; the sodium, iron and magnesium lines are close (measured values confirmed by the fact-check).
- History trap: never put modern numbers under a historical name. Payne's 1925 figure was hydrogen a million times the metals (for stars in general, not just the Sun), far above today's roughly 1,000; Russell's "clearly impossible" was about that million.
- Traps: the voice says "Comte" as a rude word unless given the phonemes kˈɔːmt; glass marbles are too slow in Cycles, glossy opaque ones look as good; captions over busy marbles need a dark band behind them.
