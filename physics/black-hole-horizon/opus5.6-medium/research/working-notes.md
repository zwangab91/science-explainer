# Working notes for "Falling Into a Black Hole"

What the film-maker noted for later films: the story, reusable code, and traps in the physics and the pictures.

- Reusable: C ray tracer for a non-spinning hole, any falling or hovering camera, inside or outside the horizon; checked against an independent integrator.
- Physics traps: nothing visible marks the crossing; at the horizon the dark patch does not fill the sky (about 84 degrees across for a faller from rest); a friend outside sees you freeze, redden and fade; the centre is a moment in the future, not a place; tides at the edge are gentle only for big holes (deadly for a 10-sun hole).
- Byte-identical output needs -march=sapphirerapids; gcc -march=native on another CPU changes the last digits, so record the CPU type for any film with compiled C.
