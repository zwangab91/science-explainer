# Working notes for "Bose–Einstein Condensate"

What the film-maker noted for later films: the story, reusable code, and traps in the physics and the pictures.

- Made 2026-12-31 (4:48, 1080p24).
- Files: mp4, srt, sources-and-accuracy.md, source.
- Story: atoms are waves, cool them until the waves overlap, two identical coins match 2/3 of the time (not 1/2), 100 coins 1 in 101 (not 1 in 10^30), so atoms pile into one wave; 1995 JILA pictures; 1997 MIT stripes.
- Reusable: pt.cpp + ptlib.py = small C++ path tracer (glass, metals, copper coils, wood, paper, coins, glowing gas) with Open Image Denoise using albedo/normal guides, about 6-12 s per 1600x900 frame per core; lab.py = photoreal cold-atom lab; coins.py = tossed coins; gl3.py = 3D surface plots and wave packets in moderngl (under 1 s a frame); phys.py = exact trapped Bose gas; gp.py = colliding condensates; evap.py = evaporative cooling with real collisions.
- Order: vo.py, phys.py, evap.py, gp.py both/one, audio.py, srt.py, all.sh (seg.py K redoes a 2 s piece), ffmpeg concat. About 2 hours on 4 cores, mostly the ray-traced shots. Resting coins are drawn once and cached.
- Physics traps: cold alone is not the reason (ordinary atoms at that temperature would spread over 100,000+ states); atoms are not squeezed to a point; no attraction is needed; coin odds hold for equally likely states; JILA's quoted density and temperature don't give the textbook threshold together, so don't combine them on screen; laser cooling and superfluid helium belong to other films. Einstein quote: use the Pérez & Sauer translation (arXiv 1004.5567).
