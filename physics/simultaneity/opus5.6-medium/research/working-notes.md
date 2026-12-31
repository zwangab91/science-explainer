# Working notes for "The Relativity of Simultaneity"

What the film-maker noted for later films: the story, reusable code, and traps in the physics and the pictures.

- Made 2026-12-31, 3:41, 1080p30, free cloud pipeline.
- Story: two bolts hit a train at 0.6 c; Maya (platform) says together, Leo (train) says front first; baseballs vs light; Leo's view; stacked-frames block with tilted "now" slices; cause before effect; airliner 11 ns, equator 207 ns, Andromeda 4 days.
- Realistic human characters: microsoft/microsoft-rocketbox on GitHub (MIT, readable by git clone with --filter=blob:none), 100+ rigged people plus motion-capture clips; load with three.js FBXLoader (people.js). Check clothing for brand logos.
- Reusable: world.js (night station, 30 m railcar, wet reflective platform, light shells that light surfaces as they pass, exact two-frame kinematics), extra.js (spacetime block ray marcher, globe with clock ring, bench under Andromeda).
- Render traps: very long boxes (30 m+) near the camera get wrong depth for single frames in SwiftShader, so subdivide them; antialias the reflection target or puddles flicker. Run glitch.py (one-frame change detector) on the frames before encoding.
- Audio trap: here `-aac_coder fast` gave +2 dB peaks; twoloop plus a 0.70 limiter gave -0.8 dB. Try both and measure the MP4.
- Accuracy traps: "he moved toward it, so he saw it first" is only a delay; the real step is equal distance plus equal light speed. Bolts must be simultaneous in one named frame. Say the pictures are maps of "now", not what a camera sees.
