# Working notes for "Standing on a Neutron Star"

What the film-maker noted for later films: the story, reusable code, and traps in the physics and the pictures.

- Made 2026-12-31 (3:44, 1080p24).
- Story: a complete Milky Way ring above the ground; coin drop; why starlight bends over the edge; bending slider; half the sky becomes three quarters; both poles seen from outside; clocks; squeeze the star until the sky is a dot and then a black hole.
- Reusable: ns.cpp, an exact light-bending renderer for a view from the ground or from outside, with any compactness; verify.py checks it against a separate calculation; an all-sky Milky Way (ESO/S. Brunier, CC BY 4.0, credit needed) with catalogue stars.
- Rebuild: prep.py, tts.py, audio.py, seg.py (`seg.py N` redoes a 2 s segment once its file is deleted), then ffmpeg concat. Voice models are not included.
- Physics traps: 75% of the sky is for 1.4 Suns and 12 km (73 to 77% for 13 to 11.4 km). NICER ended science operations in November 2026, so speak of it in the past tense. Radii are still disputed: J0437-4715 is 11.4 or 14.1 km depending on the analysis (review arXiv:2609.36169). No known star is small enough for light to circle it.
- Corrected cut 2026-12-31 (3:53) after a fact-check: the sky shrinks to a dot only if something holds the ground still. A 1.4-Sun star cannot hold itself up below 9.3 km across; someone falling with the ground still sees sky out to about 82 degrees from overhead at the horizon (collapse.py).
- Also run prep2.py after prep.py (smoothed sky for the squeeze scene).
