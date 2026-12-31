# Working notes for "The Transistor"

What the film-maker noted for later films: the story, reusable code, and traps in the physics and the pictures.

- The published film is the corrected cut (3:53, 1080p24, Kokoro af_heart), which replaced the first version after a fact-check.
- Fact-check traps: fins are no longer the newest (2025 chips wrap the gate all the way around); the doped strip between two gates in a row is full of electrons from the start; quartz is smelted with carbon, not melted.
- Render trap: fin.sh with a shot name draws black outside that shot, so replace only that shot's own frames. tts.py keeps old line starts from out/tl_old.json.
- Story: sand chooses the dots on your screen; title in glowing sand grains; silicon crystal, phosphorus, boron; two electron lakes with a hill between; a charged gate sinks the hill; AND (two hills in a row, elevator), OR (side by side), NOT (one feeds the next one's gate); a sand grain on a phone chip; fins; 1959; 13 sextillion made; the film ends on a phone lying in sand.
- Reusable: device.py solves a real silicon transistor (2D Poisson + drift-diffusion, 15 s); sim.py moves thermal electrons on the result; set.js draws the energy landscape, gates and electrons; bl/plates.py has photoreal Blender stills of macro sand, a phone half buried in sand (screen shows any picture), words spelled in glowing grains, and a chip with a sand grain on it.
- Trick: one Blender still plus its depth picture gives a moving camera in the shader, so photoreal shots cost one render. Save depth as nearness (1/z) in 8 bits; the browser cuts 16-bit PNGs to 8 bits and straight lines then kink.
- Order: tts.py, device.py/tab.py/and.py, sim.py (each shot, then merge), audio.py, plates.py, disp.py, fin.sh, enc.sh.
- Physics traps: height is energy, not a real hill; NOT needs something to recharge the plate; about 1,700 transistors per sand grain rests on a very rough 7.5e18 grain estimate; "30 million under a grain" is average density of the A17 Pro (19 billion on 103.8 mm2); 1947 was the first transistor, 1959 the first of this kind.
