# Working notes for "The Hammer and the Feather"

What the film-maker noted for later films: the story, reusable code, and traps in the physics and the pictures.


Finished 31 December 2026, 3:34, 1080p, 24 frames a second.

## Reusable (in the package)

- Blender Cycles (pip bpy 5.3.1, CPU) photoreal plates plus small rendered windows for what moves (`lib.py` multi, `film.py` multi). Drawing only the windows is about 7 times faster than full frames.
- Moon set: NASA Z-2 suit with raised arms, lander, Apollo 15 terrain, bootprints, ballistic dust (`moon.py`). Workshop, desk by a window, carved marble, glass tubes, tower wall, bricks, tied stones (`earth.py`).
- `phys.py`: hammer with drag, feather and paper as falling plates.
- The NASA GLB files are Draco-packed. bpy from pip cannot open them, so run `npx gltf-transform copy` first.

## Facts and traps

- NASA's 30 g feather is a probable error. The Apollo Lunar Surface Journal uses about 1.2 g, so "about a thousand times" lighter.
- The drop is about 1.2 m in 1.2 s, not the report's 1.6 m.
- Don't say Galileo dropped things from Pisa. Say "the usual answer", not "everyone": Philoponus doubted it in the 6th century.
- Feather drop times are calculated, typical values, and labelled so.

## Picture mistakes caught late (check early with a zoomed still)

- Clean plates: hide the moving objects in the background picture, or they appear twice.
- The feather hung in mid-air beside the glove, and later hovered over the ground. Zoom in on contact points.
- The landing was below the frame; fixed by cutting on the action to the low camera.
- A brick wall passing at about half a row per frame flickers. Keep it under a fifth of a row per frame.
