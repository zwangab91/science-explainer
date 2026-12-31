# Working notes for "Fission and Fusion"

What the film-maker noted for later films: the story, reusable code, and traps in the physics and the pictures.

- Story: a valley built from measured nuclear masses, iron near the bottom; glue (short reach) against push (long reach); small nuclei gain by joining, giants by splitting; why each needs a shove (tunnelling, a slow neutron); lost weight is the energy.
- Fact-check lessons: only colliding neutron stars are confirmed makers of uranium, ordinary collapsing stars are not (say "perhaps in a few rare collapses"). A curve labelled as a sum must be drawn above its parts; do any shift of the zero after the label has gone.
- Reusable: terr.py (cinematic mountain terrain from any height data, with a cut face and glowing profile), phys.py (every number from the AME2020 mass table), fis.py (volume-preserving fission shape path plus electric flight apart), packed-ball nuclei with glue links, photoreal coal plate (Blender).
- Physics traps: which nucleus is lowest depends on the measure. Mass per particle makes iron-56 the bottom; binding energy per particle makes nickel-62 the bottom. Say "iron", state the measure. Uranium-235 gives 173 MeV at once, 199 MeV after decays. Per kilogram, fusion of hydrogen to helium beats fission about 8 times. Fission loses glue (171 MeV) but saves more push (344 MeV, electric part only, liquid-drop estimate). On the two-cost curves, "push" also includes the asymmetry cost; without it the bottom lands in the wrong place.
- Render traps: a waiting loop using pgrep -f matched its own shell and hung for ever; wait on a process id or count output files. Terrain shots took about a minute per 5 s piece on 4 cores. A crf 15 join was 736 MB; crf 19 preset medium gave 229 MB.
