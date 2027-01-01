# Why Fast Objects Look Rotated: sources and accuracy

The point of the film: a photograph collects light that arrives together but left at different times. For a fast object, that delay plus Einstein's length contraction gives exactly the picture of an ordinary object that has been turned.

## Picture credit (copy this into the description wherever the film is published)
Real pictures at 3:45 to 3:58: D. Hornof, V. Helm, E. de Dios Rodriguez, T. Juffmann, P. Haslinger and P. Schattschneider, "A snapshot of relativistic motion: visualizing the Terrell-Penrose effect", Communications Physics 8, 161 (2025), https://doi.org/10.1038/s42005-025-02003-6, licensed under CC BY 4.0, https://creativecommons.org/licenses/by/4.0/. The photo of the cube is cropped.

## Derived from first principles (checks/physics.py and checks/pictures.py)
Units: speed v as a share of light speed, a die 1 m on each side, camera far away, line of sight at right angles to the motion.

- Near side: every point is equally far from the camera, so its light leaves at one moment. Its width in the photo is the contracted length, sqrt(1 - v²). At v = 0.8 that is sqrt(1 - 0.64) = 0.6 m.
- Tail: the far corner is 1 m farther away, so its light must leave 1 m / c = 3.34 billionths of a second earlier. In that time the die moves 0.8 m. The tail therefore covers 0.8 m of the photo.
- An ordinary die turned by angle A shows widths cos A and sin A. Since 0.6² + 0.8² = 1, one angle fits both: arcsin 0.8 = 53.13°. In general sqrt(1 - v²)² + v² = 1 for every v, so the angle is always arcsin v: 30° at 0.5, 64° at 0.9, 82° at 0.99, 87° at 0.999.
- Without contraction the photo would be 1 + 0.8 = 1.8 m wide, which no turned die can match.
- Brute-force check: solving for the emission moment of all eight corners from 100 km away reproduces the turned die to better than 0.01 mm.
- Ball: the outline is an exact circle on the sky at any speed and any distance (tested at 0.8 and 0.999 of light speed, from 1.2 m and 42 m).
- Energy: 1 kg at 0.8 c has (5/3 - 1)mc² = 6.0 x 10^16 J = 14.3 megatons of TNT.

## How the pictures were made
Each camera ray is followed back in time to the point where it met the moving object, reflections in the water included. No turning is put in by hand. The salt-flat shots use a camera 42 m away (long lens); the "up close" shot is 2.3 m away. The view from above shows where things are at each moment on the ground's clock, not what anyone sees.

## The Vienna experiment
Hornof, Helm, de Dios Rodriguez, Juffmann, Haslinger, Schattschneider, "A snapshot of relativistic motion: visualizing the Terrell-Penrose effect", Communications Physics 8, 161 (2025), https://doi.org/10.1038/s42005-025-02003-6 ; preprint https://arxiv.org/abs/2409.04296v1

- Nothing moved near light speed. A 1 m cube frame, built already contracted for 0.8 c, and a ball flattened for 0.999 c were moved in steps between exposures.
- 1 picosecond laser pulses, camera gate 300 ps (0.3 billionths of a second; light goes there and back over 4.5 cm of depth), 32 slices 400 ps apart (6 cm of depth), 32 positions, cube step 4.8 cm (we say five).
- Played at 30 frames a second, light crosses 6 cm per frame: 1.8 m/s (we say two). Our own clip runs at half that speed, and says so.
- The contraction was built in, so the experiment shows what relativity implies; it does not test it. The film says so.
- The glowing picture, the photo of the cube frame and the ball are the team's own (credit above; copied from the preprint, which carries the same figures; only the cube photo is cropped). In their cube picture the white lines are the team's calculation. The doubled edges come from moving the cube in steps. Their ball came out about 11% wider than tall because the model had to be tilted. Both are said on screen.
- The room, the slices, the grid and the short clip are our own model and calculation. The camera distance in our slices (5 m) is taken from the paper's simulation; the published paper gives 4.2 m for its calibration picture. This affects only our own model. The furniture is invented.

## History
- A. Lampa, Zeitschrift für Physik 27, 138 (1924): the moving rod.
- R. Penrose, Proc. Cambridge Phil. Soc. 55, 137 (1959): the ball. J. Terrell, Physical Review 116, 1041 (1959): rotation.
- V. Weisskopf, Physics Today 13(9), 24 (1960): "We all believed that, according to special relativity, an object in motion appears to be contracted in the direction of motion." This is the basis for "most physicists thought you would see the squash". Fifty years is 1905 to 1959, rounded.

## Simplifications
- Colour and brightness changes (Doppler effect, beaming) are left out, and the film says so on screen. Seen side-on at 0.8 c, light would arrive at 0.6 of its own frequency: red would become infrared.
- The front of the die is hidden in this photo, taken side-on. A die still coming toward you does show its front, as long as you see it within 37° of its line of flight (cosine of the angle larger than 0.8).
- The turned look is exact only for an object that is small compared with its distance. The film says this and shows the bent edges up close.
- A flat photo cannot tell a turn from a matching shear. "Looks turned" means that the picture is the same as that of a turned die.
- The whole passage would take tens of nanoseconds. The first fly-by is slowed about 50 million times.
