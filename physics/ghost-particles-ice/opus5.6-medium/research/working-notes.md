# Working notes for "Ghost Particles in Antarctic Ice"

What the film-maker noted for later films: the story, reusable code, and traps in the physics and the pictures.

- Length 4:21, 1080p, 30 frames a second.
- Story: telescope with no lens that looks down; why neutrinos (cosmic rays swerve, light gets blocked); a billion tons of clear ice; bubbles vanish with depth; hot-water drilling; one hit, muon outruns light in ice; colors give the direction; muon rain, so use the Earth as a filter; Bert and Ernie; 28 flashes; NGC 1068; Nobel; one ghost crosses the universe.
- Reusable three.js: IceCube Laboratory at night with aurora, glass sensor (DOM), all 5,160 sensors at real positions with timed colored hits, Cherenkov cone, Earth cut open with true layers, dusty torus round a black hole (ray-marched), spiral galaxy, bubble-to-clear-ice descent.
- phys/light.py: photon-by-photon light in ice (numba, 45 s) for a muon track and two showers; phys/sky.py: simulated sky map with the published excess. Sensor positions: icecube.geo from the open Prometheus project (LGPL 2.1).
- Physics traps: Halzen won alone, but the 1988 idea was presented with John Learned. NGC 1068 is near IceCube's horizon, so its neutrinos do not cross the whole Earth. Bert and Ernie came from above and were identified because their light started inside. They were recorded Aug 2011 and Jan 2012, found in 2012. 4 sigma for NGC 1068 = 1 in about 30,000 after counting all places searched: strong evidence, not proof. "11 of 28" is an average (10.6 +5.0/-3.6). Above about 40 TeV the Earth starts to stop neutrinos too.
- Render traps: pow() of a slightly negative number gives NaN and bloom turns the whole frame white; clamp with max(0, ...). A label pinned to an off-screen object points at nothing: keep the object in view. A pre-hit neutrino drawn too fast is never seen.
- Kokoro says "Halzen" wrongly: replace the phonemes hˈæltsən with hˈælzən.
- Full HD render took about 20 min with 4 workers.
- Fact-check found two caption errors, both corrected: 1 in 30,000 counts a list of 110 likely sources, while a scan of the whole sky gives only about 1 in 12; and a simulated map must be labelled from its first dot. Lesson: when a paper has several searches, match the odds to the search shown.
