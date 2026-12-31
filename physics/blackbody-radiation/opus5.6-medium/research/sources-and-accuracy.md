# Blackbody Radiation: sources and accuracy notes

## What is computed, not drawn by hand
- **"Brighter than the Sun."** The old rule (every wave pattern gets kT of energy; Rayleigh-Jeans) gives a 65 °C cup of tea 37 MW per square metre in visible light alone (400 to 700 nm). The Sun's real surface (5,772 K) gives 23 MW per square metre in the same band, so the ratio is 1.6. Room-temperature objects (32 MW) and a person (34 MW) also beat the Sun, which is why everything in the shot blazes. The blue-white color is the computed color of that prediction. Adding ultraviolet makes the total grow without limit.
- **Glow colors.** Planck's law turned into screen color with the CIE 1931 eye response (Wyman, Sloan and Shirley's fit). Exposure adapts from shot to shot, as an eye or camera does, so very hot iron looks yellow to white on screen.
- **The kiln.** A light simulation in a closed brick chamber. Every object gives off exactly the light it does not reflect (Kirchhoff's law). With all objects at one temperature, the simulated picture came out even to 0.6%, although white, black, copper, clay and blue objects are all in it. The "own glow" and "reflected glow" shots are separate parts of the same simulation.
- **Heat camera.** Brightness at 10 micrometres from Planck's law, for assumed temperatures (tea 62 °C, face about 34 °C, room about 21 °C). The spoon looks cold because shiny metal gives off little infrared.
- **Trapped waves.** Real standing-wave shapes. Tile (nx, ny) has wavelength 2L/sqrt(nx² + ny²), and its color follows from that. This is one flat slice; the full set has three numbers, so patterns grow even faster.
- **October 1900 graph.** The dots are the nine rock-salt readings (51.2 micrometres) in Rubens and Kurlbaum's paper. Planck's formula, with one overall scale factor, matches them within 2 units on a 217-unit range. The blue line is Wien's formula with the scaling the authors used. The available scan is hard to read, so the row alignment was checked against the paper's own Wien and Planck columns.
- **Marbles.** Each hop gets a random energy from the law of heat (Boltzmann), and a marble climbs only if that energy covers the step. A test run gave the average energy of Planck's formula within half a percent for every step size tried (the drawn staircases have a top, which lowers the hottest infrared one by about 9%).
- **Afterglow graph.** Dots are COBE/FIRAS values; the line is Planck's law at 2.725 K. The published spectrum is a 2.725 K curve plus measured residuals, which are far too small to see here.

## Simplifications
- The copper jug's own glow looks yellow-green because copper reflects red well, so it gives off relatively more green and blue. The simulation uses three color bands, so the exact tint is approximate.
- The staircase step heights are in the right proportion to each other, but the heat is set much higher than in real red-hot iron. At 1,100 K a red step is about 19 times the typical shake and an ultraviolet one about 37 times. The panels above the stairs show brightness on an adjusted scale.
- Real light patterns are not staircases in space. "Steps" means that each pattern holds energy only in whole multiples of h times frequency. (The half-step of zero-point energy is left out.)
- "It doesn't matter what is glowing" is exact inside a closed chamber at one temperature. In the open, a surface gives off somewhat less, depending on the material. Gases, LEDs and fireflies glow in other ways.
- "Around 500 °C": Draper's classic value is 525 °C. Dark-adapted eyes can sense a colorless glow a little earlier.
- Stars are only roughly black bodies. Betelgeuse about 3,600 K (3,600 ± 25 K, Levesque and Massey 2020, https://arxiv.org/abs/2002.10463); Rigel about 12,000 K. In the narration, "degrees" for these stars means kelvin.
- The afterglow map exaggerates differences of about 1 part in 100,000.

## The history
- The popular story, that Planck set out to cure the "ultraviolet catastrophe", is not what happened. He wanted a sound derivation of the radiation law, and new infrared readings by Rubens and Kurlbaum (7 October 1900) showed that Wien's formula failed at long waves. Planck presented a new formula on 19 October and the derivation with energy steps on 14 December.
- Ehrenfest coined "ultraviolet catastrophe" in 1911.
- "An act of desperation" is from Planck's 1931 letter to R. W. Wood.
- Historians still debate how literally Planck took his energy steps in 1900. He called them "a purely formal assumption". Light itself coming in packets was Einstein's proposal in 1905.

## Sources
- H. Kragh, "Max Planck: the reluctant revolutionary", Physics World (2000). https://physicsworld.com/a/max-planck-the-reluctant-revolutionary/
- "The Ultraviolet myth", arXiv:2402.03405. https://arxiv.org/pdf/2402.03405
- H. Rubens and F. Kurlbaum, "On the Heat Radiation of Long Wave Length Emitted by Black Bodies at Different Temperatures" (1901). https://ifsc.usp.br/lavfis/wp-content/uploads/2025/03/On-the-Heat-Radiation-of-Long-Wave-Length-Emitted-by-Black-Bodies-at-Different-Temperatures.pdf
- "The Black Body and the Quantization of the World" (on the Berlin measurements). https://ifsc.usp.br/lavfis/wp-content/uploads/2025/03/The-Black-Body-and-the-Quantization-of-the-World.pdf
- Max Planck Society, "What did Planck discover?" https://www.mpg.de/19252749/what-did-max-planck-discover
- Draper point (J. W. Draper, 1847). https://en.wikipedia.org/wiki/Draper_point
- D. J. Fixsen et al., COBE FIRAS spectrum: deviations under 50 parts per million of the peak. https://www.arxiv.org/abs/astro-ph/9605054
- Star positions: Yale Bright Star Catalogue. https://github.com/brettonw/YaleBrightStarCatalog
- Rigel's temperature (12,100 ± 150 K, https://arxiv.org/abs/1201.0843) and Planck's letter to R. W. Wood (7 October 1931, Physics Today) were confirmed in the independent fact-check. Skin and tea temperatures are typical values from general knowledge.

## Credits
- Person: Microsoft Rocketbox avatar library (MIT licence). Afterglow map: reused from "The Big Bang's Afterglow" (Planck satellite's first public release, 2013, version R1.20, with the strip behind the Milky Way filled in).

## Rebuilding
- source.tar.gz holds the scripts. Not included: voice models, the Rocketbox person (free on GitHub), and the rendered Blender pictures, which plates/all.sh makes again.

## Corrections
- 31 December 2026: the narration gave Betelgeuse as 3,500 degrees while the label said 3,600 K. The line was re-recorded to say 3,600.
- 31 December 2026: the sky map in the afterglow shot (3:27 to 3:37) was mirror-reversed. It was checked against NASA's WMAP map (match 0.95 when mirrored, 0.31 at best the right way round) and redrawn the right way round. The view now shows a different part of the sky.
