# Working notes for "What If I Kept Shrinking?"

What the film-maker noted for later films: the story, reusable code, and traps in the physics and the pictures.

- Made 2026-12-31 (4:12, 1080p24).
- Story: a ladder, each rung ten times smaller. Hand, skin, cell, limit of light, DNA, atom, nucleus, proton, quark (18 rungs explored), then 16 unknown rungs to the Planck length, where one probe particle would make a black hole.
- Reusable: true-scale zoom engine (everything is a function of field width in metres), photoreal hand and fingerprint plates (Blender), cell interior, real nucleosome (PDB 1KX5), electron clouds from published orbital exponents, proton interior, exact black hole lensing table.
- Order: vo.py, geo/hand_mesh/skin_tex/plates, audio.py, all.sh (seg.py N redoes one 4 s piece), ffmpeg concat, then a 9.5 Mbps encode (film grain makes the raw cut 1.1 GB).
- Render trap: after a machine restart, runs died with "Illegal instruction"; `export MESA_SHADER_CACHE_DISABLE=true` cured it.
- Render trap: a buffer drawn with additive blending but never cleared looks fine in single stills and blows out to white in a full render. Test runs of consecutive frames, not only stills.
- Render trap: Blender random-walk skin scattering is very slow close up; BURLEY at 12 samples took about 35 s a plate.
- Physics traps: quark size is only an upper limit, and ZEUS and LHC limits rest on different assumptions; the 1% / 99% proton mass split counts quark masses only; the Planck-scale black hole is what theory suggests, not something tested; Planck length is not proven to be the smallest length.
- Corrected cut 2026-12-31 (about 17:00Z) after the independent fact-check: end card, nucleus-dot note at 2:02, softer "no experiment" label. Lesson: anything drawn larger than life must be said on screen, not only in the notes.
- Render trap: a smooth curve through zoom keys changes on both sides of an edited key. After editing one key, redraw every piece the curve touches, not only the pieces between the keys.
