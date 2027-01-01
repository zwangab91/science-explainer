# Working notes for "Why Fast Objects Look Rotated"

What the film-maker noted for later films: the story, reusable code, and traps in the physics and the pictures.


- Story: a 1 m red die passes at 0.8 c; expected squashed, photographed turned (the 5 on its tail shows). From above: the far corner's light leaves 1 m of light travel earlier, the die moves 80 cm, so photo = 80 cm tail + 60 cm near side = ordinary die turned 53 degrees, because v² + squash² = 1. A ball stays round. Vienna lab: nothing moved fast, squash built in by hand.
- Reusable: scene.py = exact ray tracer that follows light back in time to a moving die or ball on a dusk salt flat, reflections included, with separate switches for squash and light delay. lab.py = lecture hall with laser flash and a simulation of the gated-camera slices that reproduces the real picture, doubled edges included.
- Physics traps: the exact turn needs a distant or small object; up close edges bend. A ball's outline is a circle at any distance. The experiment illustrates relativity, it doesn't test it. Lampa had the moving rod in 1924. Seen side-on at 0.8 c, light arrives at 0.6 of its frequency (left out, said on screen).
- Picture traps: colored captions vanish against a bright sky, use white. Inter latin files have no arrow glyphs. ffmpeg's -shortest can drop the last frame at random.
- Corrected after an independent fact-check: full CC BY credit on screen, captions explaining the doubled edges and the ball's 11% extra width, and "in this photo, you never see that side" (a die still approaching does show its front within 37 degrees of its path).
- Picture credit, real pictures at 3:45 to 3:58: D. Hornof, V. Helm, E. de Dios Rodriguez, T. Juffmann, P. Haslinger and P. Schattschneider, "A snapshot of relativistic motion: visualizing the Terrell-Penrose effect", Communications Physics 8, 161 (2025), https://doi.org/10.1038/s42005-025-02003-6, licensed under CC BY 4.0, https://creativecommons.org/licenses/by/4.0/. The photo of the cube is cropped.
