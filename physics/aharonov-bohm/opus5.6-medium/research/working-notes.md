# Working notes for "The Aharonov–Bohm Effect"

What the film-maker noted for later films: the story, reusable code, and traps in the physics and the pictures.

- Made 2026-12-31 (4:50, 1080p30).
- Story: sealed coil still moves electron stripes; compasses show the field is trapped; two arrows (clock hands) disagree after going round; paper cone with two ants as the analogy; Tonomura's shielded ring (1986) as proof.
- Reusable (moderngl shaders on CPU, 0.2-0.4 s per 1080p frame, whole film ~15 min with 4 workers): lab.py = copper coil with cutaway field, two-opening wall, glowing solved wave sheet, dotted screen; table.py = compasses, bar magnet growing into a coil with exact field lines; cone.py = exact rolling paper cone with ants; ring.py = cutaway torus and stripes. sim.py/runst.py/packet.py = 2D Schrodinger solver with magnetic flux.
- Order: sim.py 0, runst.py, packet.py .5, nocoil.py s and p, vo.py, audio.py, seg.sh, finish.py. Kokoro models not included.
- Physics traps: the incoming wave must carry the potential's phase too, or stripes shift too little; the patch as a whole does not move, only the stripes inside it; pattern repeats at flux h/e; with a superconductor the shift is 0 or half a stripe (flux in h/2e units), and rings with no shift also occurred; Ehrenberg and Siday had it in 1949; "potential is real" is still debated.
- Code trap: GLSL pow() of a slightly negative number gives NaN specks with halos; clamp first.
