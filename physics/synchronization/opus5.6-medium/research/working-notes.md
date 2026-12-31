# Working notes for "Synchronization"

What the film-maker noted for later films: the story, reusable code, and traps in the physics and the pictures.


- Made 2026-12-31 (4:06, 1080p24, Kokoro af_heart, free tools only).
- Story: 24 metronomes on a rolling board, random racket to one beat in 30 s; take the cans away and it never happens; inside one metronome; the board feeds the one ahead (bigger swing) and drains the one behind; a big swing takes longer, so the gap closes; it snowballs; a 25% faster one never joins; Huygens 1665, always opposite; fireflies of Congaree; heart cells; two ingredients.
- Reusable (three.js, src/web): metro.js = realistic metronomes on a board with cans, x-ray body; sets.js = plain pendulums, 1660s room with two clocks on a beam and chairs, night forest with fireflies, dark tent with firefly and lamp, beating heart and cell cluster; main.js = renderer that averages several drawings per frame (true motion blur, depth of field, soft shadows).
- Reusable simulation: src/sim/sim.h (exact metronomes on a moving board), swarm.py (firefly rule), huy.cpp (Huygens' clocks). maps.py sends one film-time to simulation-time map to both pictures and sound, so every click is on its tick.
- Physics traps: for metronomes the reason is that a big swing is slow, so the leader (swing pumped up) slows down. Huygens' clocks had curved plates that remove this, so the mechanism is different (swinging together loses energy in the frame) and the result is opposite. Do not explain both with one story. An ordinary-pendulum model of Huygens' clocks wrongly gave in-step. Two metronomes can also settle opposite with other settings.
- Fireflies: the Photuris frontalis rule is from a 2026 preprint (Martin and others, bioRxiv). The Millennium Bridge is not an example of walkers synchronizing causing the wobble (Belykh 2021): left out on purpose.
- Render traps: set material.needsUpdate when transparent flips, or the x-ray body stays solid. Bloom puts square halos round tiny bright points; draw the halo in the sprite and turn bloom off. A wavefront driven by a sine goes out and comes back; drive it by a one-way ramp. Voice trap: "it snowballs" is heard as "it's no balls"; say "grows like a snowball".
- Accuracy: many heart pacemaker cells stay silent when alone, so say "many can beat on their own", never "every one". Caption results that rest on a preprint.
