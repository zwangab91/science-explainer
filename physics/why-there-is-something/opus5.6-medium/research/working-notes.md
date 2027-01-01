# Working notes for "Why Is There Something?"

What the film-maker noted for later films: the story, reusable code, and traps in the physics and the pictures.

- Made 2026-12-31 (4:02, 1080p30).
- Story: two boxes of a billion sand grains annihilate, four gold grains are left (title); twins and pairs; Big Bang soup; a billion and four; counting old light in a 1.6 m box; no antimatter galaxies (no gamma glow); Sakharov's balance; LHCb 2025 51:49; known laws fall short by billions; neutrino suspects; "we are the almost".
- Reusable: photoreal Blender sets (bpy from PyPI, no download needed): two glass boxes with 24 sand levels plus a separate flash-light pass, gold grain macro, brass balance with 24 tilt frames, endless field of glass boxes, woman beside a 1.6 m wire cube. The fast 2D/3D compositor blends these plates with particles (film.py).
- Numbers (own calculation, phys/calc.py): 4 extra quarks per billion antiquarks at the start, but 1.6 billion photons per proton or neutron today; both are right and not the same ratio. Perfect tie would leave 1e-20 per photon. Standard Model gives about one grain per 15 billion boxes (rough).
- Traps: only baryon number has never been seen to change, so "pairs" is about experiments so far. LHCb's 2.45% is for one decay path; total lifetimes are equal. A neutrino CP difference would not prove leptogenesis. T2K at the hint: 6.7% against 3.3%, but 5.4 against 4.5 even with no difference, because of the rock. The film explains why there is matter, not why there is a universe, and says so.
- Render: plates about 45 min, film about 12 min with 4 workers. Render plates one after another, and use placeholder links to check all scenes meanwhile (delete the links before converting, or numpy writes through them).
