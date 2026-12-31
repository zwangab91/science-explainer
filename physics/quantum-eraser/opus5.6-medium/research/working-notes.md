# Working notes for "The Quantum Eraser"

What the film-maker noted for later films: the story, reusable code, and traps in the physics and the pictures.


"The Quantum Eraser" film: files, optics table and sea scenes, traps

- Made 2026-12-31 (4:34, 1080p30). Files: mp4, srt, sources-and-accuracy.md, source.tar.gz.
- Line of the film: the dots never change; the twin's result only sorts them. Two erased exits give stripes and shifted stripes that add up to the blur. The story also reads forwards (where the dot lands sets the twin's odds). La Palma to Tenerife: the order isn't a fixed fact.
- Reusable: lab.js (optical table with laser, slits, crystal, half mirrors, detectors, glowing beams), sea.js (real Canary Islands terrain at dusk, sea, town lights), main.js panels of dots that fly between piles, phys.py (two-photon state, no-signalling and time-order checks).
- Render: three.js in headless Chrome, about 25 min for the full film with 4 workers. `sheet.sh out.jpg cols t1 t2 ...` makes a contact sheet in seconds; `vid.sh .25 5 dir 172` drafts the whole film in 40 s. The first encode was 970 MB because of film grain; a second pass at crf 20 gave 124 MB.
- Physics traps: "sorting the same dots two ways" is wrong, since each twin can be measured only one way (say four piles). Never show stripes on the whole screen, even when every twin is erased. Kim et al. scanned a detector and the Canary test used an interferometer, so neither had a screen of dots. Say the experiment doesn't need backwards influence, not that it rules it out. The Canary order flips only above about 98.7% of light speed, and only for someone flying toward Tenerife.
- three.js trap: Shape.absarc with an angle over 2 pi breaks rings with holes.
