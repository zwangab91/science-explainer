# Working notes for "Resonance"

What the film-maker noted for later films: the story, reusable code, and traps in the physics and the pictures.

Folder resonance/: Resonance.mp4 (4:02, 24 fps), Resonance.srt, sources-and-accuracy.md, rebuild/source.tar.gz (code, plates, inputs, audio).

Story: a glass about to be broken by a note; child on a swing (20 pushes, wrong rhythm, 5% loss per swing); row of 21 pendulums on a shaken bar; glass rim (Q 3,500, about 1,100 pushes carried); London Millennium Bridge as feedback, not simple resonance; Tacoma as feedback; dampers.

How it was made: Blender 5.3.1 as a Python module (Cycles on CPU) draws still "plates" (one per angle, pose or time), and film.py moves and combines them from solved physics. About 3.5 hours of rendering on 4 cores, 6 minutes to assemble.

Reusable (bl/): meadow with oak and haze plus child on swing and parent with reaching arm; wine glass with real mode shape and shatter; pendulum row; London bridge with crowd, St Paul's, single walker; Tacoma deck twisting; walk.py (balance model of a walker on a moving deck).

Accuracy traps
- A push that begins at the turning point while she is still adds in quadrature, not in full. Use a push that lasts 0.8 s into the forward swing.
- 8 N for 0.8 s on 25 kg gives 11 cm first, 1.1 m after 20 pushes, 1.66 m limit.
- 1% off pitch at Q 3,500 is 1/70 of the peak. Rim breaks near 2 mm in measurements; the per-push gain is pi times the static bend.
- Bridge: do not say walkers fell into step. Threshold about 160 people; force on average goes with the motion (negative damping). The sign depends on how walkers sense the motion, so the sheet says so.
- Not "any other rhythm fails": a push on every second swing also works. The corrected cut says "out of rhythm with her" (0:53), pictures unchanged.
- Replacing one narration line without touching pictures: adjust the pause after it in script.py until the total sample count matches.
- Tacoma was flutter: say the wind force came from the deck's own motion.
- A push counter fed by a simulation can count the first push twice. Check it against the voice.

Render traps
- Glass goes black at the foot without transparent shadow rays.
- Rocketbox clips: copy rotations in armature space; own two-bone reach is more reliable than Blender's.
- Blender skips existing pictures here unless force=1: delete old plates after changing a scene.
