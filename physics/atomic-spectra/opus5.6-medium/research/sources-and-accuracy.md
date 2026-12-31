# Atomic Spectra: sources and accuracy

## What was calculated for the film
- **The Sun's spectrum** (390 to 700 nm) is calculated, not drawn or photographed. Inputs: the MARCS solar model atmosphere, about 42,000 lines from the VALD database (molecules left out) and Stehle & Hutcheon hydrogen profiles, all as shipped with the open Korg.jl code. The calculation is my own (local thermodynamic equilibrium, disk-averaged light).
  Line strengths against published solar measurements, in thousandths of an angstrom:

  | Line | Calculated | Measured |
  |---|---|---|
  | Sodium D2 | 655 | 752 |
  | Sodium D1 | 488 | 564 |
  | Hydrogen alpha | 3936 | 4020 |
  | Magnesium b1 | 1463 | 1584 |
  | Iron 543.45 | 189 | 184 |
  | Iron 525.02 | 58 | 65 |

  Hydrogen beta comes out too strong (its window includes neighbouring lines), calcium K too weak. The film never states a line's strength, and all line positions are right. An independent fact-check confirmed the measured values against published tables (Kiel and A&A, linked below). The calculation gives about 6,100 separate dips deeper than 1% between 390 and 700 nm, which is the basis for "thousands".
- **Vega's spectrum**: the same method with a simpler (grey) model atmosphere at 9,550 K. Hydrogen beta and gamma strengths come out near typical values for this type of star; hydrogen alpha is shallower than in reality.
- **Element lines**: sodium, helium and neon wavelengths are NIST tables. Hydrogen's are the standard Balmer wavelengths. Iron's line strengths are calculated for hot gas at 5,000 K from VALD data.
- **Prism**: rays traced with Snell's law and Schott SF10 glass data.
- **Staircases**: step heights are real energy levels, to scale.
- **Sky**: real star positions, brightnesses and colors (Hipparcos). Vega is where it belongs.
- **Music**: each spectral line is played as a note whose pitch is proportional to the light's frequency.

## Simplifications
- Dark lines are drawn with raised contrast, and faint emission lines are brightened, so they can be seen on a normal screen. Screens cannot show pure spectral colors, so all colors are approximations.
- The "cooler gas" scene is a cartoon. In the real Sun there is no separate shell: the gas thins gradually, and in a line's color we see higher, cooler, dimmer layers. Atoms also lose absorbed energy in collisions. A caption says it is simplified.
- The staircase leaves out hydrogen's lowest step, far below the ones shown. A caption says so.
- The electron "ball" is a stand-in for the atom's energy, not a picture of an orbit. The next scene shows the wave.
- The wave pictures show the simplest (s) shape on each step, not to a common scale.
- A salt flame also gives very faint light from the flame gas itself, hence "almost nothing else".

## History
- Auguste Comte (1798 to 1857), *Cours de philosophie positive*, 1835, in a published English translation, shortened where marked.
- Joseph Fraunhofer saw the lines in 1814 and mapped over 570.
- Gustav Kirchhoff connected the sodium lines with the Sun in 1859, with Robert Bunsen; their joint papers followed in 1860.
- Helium: yellow line seen in 1868 (Janssen at the August eclipse, though he took it for sodium; Lockyer in October separated it from sodium). The name was first used publicly in 1871. William Ramsay isolated the gas in 1895. Luigi Palmieri reported the line in Vesuvius lava in 1882, so the film says "held some in a bottle", not "detected".
- Cecilia Payne, 1925 thesis: hydrogen about a million times more abundant than the metals, helium about a thousand times. Henry Norris Russell called it "clearly impossible" and confirmed her hydrogen result himself in 1929. Her thesis then called the values "almost certainly not real".
- "920 hydrogen, nearly 80 helium, about 1 everything else" are modern values for the Sun's surface (Asplund et al. 2009), and the film labels them so. Payne's own 1925 hydrogen figure, a million times the metals, was far too high; the film says only that her numbers made stars almost all hydrogen, which is right. Russell's full sentence was about that million: "It is clearly impossible that hydrogen should be a million times more abundant than the metals."
- **Corrected 31 December 2026:** the first cut placed the modern counts under Payne's name, before Russell's reply. The passage was re-recorded in the right order.

## Links
- Comte: https://history.aip.org/exhibits/cosmology/tools/tools-comte.htm
- Helium: https://physicstoday.aip.org/news/first-observation-of-helium-in-the-suns-spectrum and https://cos.unt.edu/chemistry/system/files/james-l-marshall-pdfs/helium.pdf
- Payne: https://physicsworld.com/a/cecilia-payne-gaposchkin-the-woman-who-found-hydrogen-in-the-stars/
- Kirchhoff: https://lindahall.org/about/news/scientist-of-the-day/gustav-kirchhoff
- Fraunhofer lines: https://en.wikipedia.org/wiki/Fraunhofer_lines
- NIST lines: https://physics.nist.gov/PhysRefData/Handbook/Tables/sodiumtable2.htm (also heliumtable2.htm, neontable2_a.htm)
- Solar mixture: https://arxiv.org/abs/0909.0948
- Solar line strengths: https://portia.astrophysik.uni-kiel.de/~koeppen/spectro/solare.html and https://www.aanda.org/articles/aa/full/2006/40/aa5175-06/table7.html
- Korg.jl: https://github.com/ajwheeler/Korg.jl
