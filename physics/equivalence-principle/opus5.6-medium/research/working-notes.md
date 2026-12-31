# Working notes for "The Equivalence Principle"

What the film-maker noted for later films: the story, reusable code, and traps in the physics and the pictures.

- "The Equivalence Principle", 4:15, 1080p24, made 2026-12-31.
- Story: a helium balloon goes forward when a car pulls away; same picture as a car parked on a hill; flight simulator; falling lift; space station; satellite test; light and clocks in a rocket; two apples drift together (the catch).
- Reusable three.js code: car with see-through side and interior, teddy bear with fur, helium balloon and hanging charm with real forces (phys.js), lift/rocket room, flight simulator, Earth, station, MICROSCOPE satellite, hill street.
- Physics traps: in an accelerating car things weigh about 6% more than on the matching hill, so never say "you could never tell" there. "No way to tell" holds only in a small sealed room for a short time. The rocket argument gives only half the measured bending of starlight by the Sun. MICROSCOPE compared titanium and platinum alloys; over a real fall from 1 au to the Sun its two-standard-deviation limit allows about 1 cm (9.5 mm; fall.py). Limit times distance (1 mm) is wrong because it assumes a constant pull. The first cut said a millimetre and "a speeding rocket"; both were corrected 2026-12-31 ("a rocket that's speeding up"). Real light drop across a 3 m room is about 0.3 of a proton's width, so label the drawn bend as exaggerated.
- Render: 6,132 frames took about 70 min with 4 workers. Depth of field was the slow part: skipping sharp pixels early sped it up a lot. Check text cards at full size: two sat on top of the balloon or a clock and had to be redone.
