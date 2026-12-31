# The Hammer and the Feather: sources and accuracy

## What is claimed, and where it comes from
| In the film | Basis |
|---|---|
| Apollo 15, 2 August 1971, Commander David Scott, hammer in the right hand, feather in the left; both landed together | NASA Apollo 15 Lunar Surface Journal, "The Hammer and the Feather": https://www.nasa.gov/history/alsj/a15/a15.clsout3.html ; NASA NSSDCA: https://nssdc.gsfc.nasa.gov/planetary/lunar/apollo_15_feather_drop.html |
| Hammer 1,320 g | Apollo 15 Preliminary Science Report, quoted in both pages above |
| Feather about 1.2 g, so "about a thousand times" lighter | The science report prints 30 g. Both NASA pages say that is probably an error; the Journal cites a measured falcon primary of 31.5 cm and 1.19 g. 1,320 / 1.19 = 1,109 |
| Drop of about 1.2 m lasting 1.2 s on the Moon | The report says 1.6 m; picture measurements in the Journal give 1.13 to 1.2 m, and 36 video frames give 1.2 s. Drawn: 1.18 m at 1.625 m/s2 = 1.20 s |
| The feather is still there "as far as anyone knows" | The Journal says the feather was left. We do not claim the same of the hammer |
| Aristotle: the usual answer was that heavy things fall faster | Aristotle, Physics IV.8 and On the Heavens. For bodies moving through a fluid it is a fair approximation: C. Rovelli, arXiv:1312.4057. Doubters existed long before Galileo (John Philoponus, 6th century), so the film says "the usual answer", not "everyone" |
| Galileo's tied stones, about 400 years ago | On Motion (about 1590) and Two New Sciences (1638). The film does not say that he dropped anything from the Tower of Pisa, which most historians doubt; the tower is only the view from the window |
| The pull on the ten-brick block is ten times as large, and so is the mass to move | Newton's second law with weight proportional to mass |
| The hammer moves the Moon by about a hundred-millionth of a proton's width | (1.32 kg / 7.35e22 kg) x 1.15 m = 2.1e-23 m; proton width 1.68e-15 m; ratio 1.2e-8 |

## What was calculated (phys.py)
- Hammer in air: weight minus drag (drag coefficient 1.1, side area 0.016 m2). 1.2 m takes 0.495 s, 1 ms longer than with no air.
- Feather and paper in air: a falling-plate model with lift, drag, added mass and turning (form of Andersen, Pesavento and Wang, J. Fluid Mech. 541, 2005), in two dimensions. Feather 1.19 g, 31.5 x 5 cm. It settles near 1.1 m/s, wavering between about 1.0 and 1.2, and takes 1.2 s for 1.2 m. Real feathers also spiral and vary a lot, so the time is typical, not exact.
- Glass tubes, 1.15 m: feather 1.16 s in full air, 0.57 s at a tenth, 0.49 s at a hundredth, 0.48 s with none. Hammer 0.48 to 0.49 s in all four. The film labels these as calculated.
- The two arrows in the air scene come from the same calculation; each is drawn relative to that object's own weight.

## Simplifications
- The spacesuit is NASA's Z-2 prototype model with raised arms, a gilded visor and grey boots. It is not the A7L-B suit Scott wore. The lander is NASA's public model.
- The mountains come from NASA's Apollo 15 landing site terrain, with small craters, stones and footprints added by us. The viewing direction is approximate.
- How the hammer and feather were turned while falling is our choice. After landing they are eased onto their sides, not simulated.
- The falling view past a tower wall is a drawing aid. "Heavy falls faster" in it is Galileo's supposition, shown so that it can fail.
- Galileo's argument, strictly, covers bodies of the same material (P. Palmieri, "Spuntar lo scoglio piu duro", 2005). The ten bricks have the same limit. That is why the film goes on to test metal against feather, and ends by calling the exact cancelling a puzzle.
- The small lift from buoyancy in air is left out; it would slow the feather very slightly more.
- The picture of the Moon tugged by a hammer is not to scale, and says so.
- Voice, music and sound effects are synthetic. There is no sound at the moment of landing on the Moon apart from the music.
