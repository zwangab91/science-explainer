# Working notes for "What Holds Up a Dead Star?"

What the film-maker noted for later films: the story, reusable code, and traps in the physics and the pictures.

- Code trap found: a label end time of "99" meaning "never" hides the label after 1:39; use 999.
- Story: Sirius B, 430,000 times our gravity, why no collapse? Heat holds the Sun; crowded electrons in a box; pour on mass and it shrinks; 16 against 32, then 16 against 16 at light speed (1.4 Suns, Chandrasekhar's ship); core collapse; neutron star over New York; pulsars; nuclear force; pressure makes gravity; black hole; the Sun's future.
- Reusable (moderngl on CPU, whole film in about 20 min on 4 cores): lib.py star balls, Earth, real-star sky with drawn Milky Way, drifting gas cloud (drawn at half size, 7 times faster), pulsar beams and field lines, packed spheres, exact lensing round a compact star; film.py electron box with speed line, mass dial, layered giant star, night ship; nyc2/nyc3.py free Sentinel-2 city image.
- phys.py: white dwarf and neutron star sizes from their equations (1.4 Suns: 23.8 km wide; heaviest 2.24 with this model).
- Physics traps: neutron crowding alone holds only 0.7 Suns, the nuclear force does the rest. Only about 1 or 2 in 100 white dwarfs ever explode, probably mostly well below 1.4 Suns. Chandrasekhar's 1930 value was 0.91, not 1.4. A dwarf's push grows 32 times per halving only while electrons are slow. Pressure itself adds gravity in Einstein's theory.
- Picture traps: when zooming by a factor of thousands, shrink the camera's aim error with the field of view, or the target leaves the frame for seconds. three-globe's clouds.png keeps the clouds in its transparency channel; read as RGB it paints Earth almost white.
