# Photographing a Black Hole: sources and accuracy

Every scientific claim in the film, where it comes from, and what was simplified.

## What is real, what is computed, what is drawn

| In the film | What it is |
|---|---|
| Orange picture of M87 (title, tests, ending) | Our own reconstruction from the public Event Horizon Telescope (EHT) measurements of 11 April 2017. It is not the picture the EHT team published, and it has not been peer reviewed. Color is false: the telescopes record radio waves, not colored light. |
| Golden black hole with swirling gas | A computer simulation. Light paths are solved from general relativity for a non-spinning hole. The gas is a simple model, tuned so that its blurred image resembles M87. |
| Lines of light bending, turning back, circling | Computed paths. Their total bending matches the exact integral to 0.01 degrees at five test distances. |
| Stripe patterns, gap map, "just added up" picture | Computed from the real 11 April 2017 data. |
| Doughnut on the Moon, radio dishes, Earth | Computer-made illustrations. |
| The four "team" rings, the wavy recordings and their clock digits | Sketches, not data. |

## Claims and sources

1. **A sharp edge, more than two and a half times as wide as the hole.** For a non-spinning hole, light aimed closer than √27 GM/c² falls in. The hole's own radius is 2GM/c², so the edge is √27/2 = 2.598 times as wide. The film's edge comes from the same calculation. Spin changes this by up to a few percent and shifts the edge sideways.
2. **The ring always faces you.** Shown by simulation at all tilts. This holds for gas that is thin enough to see through and close to the hole. Brightness around the ring does change with the viewing angle.
3. **Why there is a bright ring just outside the edge.** Lines of sight there wrap around the hole and cross more glowing gas. The rest of the ring is gas close to the hole, seen directly. The EHT's first paper stressed the wrapped light. Later work gives it a smaller share: [Johnson and others](https://arxiv.org/abs/1907.04329) estimate roughly 10 to 20% of the total, and [Gralla, Holz and Wald](https://arxiv.org/abs/1906.00873) find that direct light dominates. The narration names both parts, and a caption says most of the light probably comes straight from the gas. The exact mix is still debated.
4. **M87's hole is bigger than all the planets' orbits.** At 6.5 billion Suns it is 38 billion km across, about 257 times the Earth-Sun distance. Neptune's orbit is about 60 across.
5. **55 million light-years; a doughnut on the Moon.** Distance 16.8 ± 0.8 million parsecs (Paper I). A ring of 42 microarcseconds, placed at the Moon's distance, is 7.8 cm wide. ESO uses the same doughnut comparison for the black hole in our own galaxy, whose ring looks similar in size (52 microarcseconds).
6. **A dish as wide as the Earth.** Sharpness is roughly wavelength divided by dish width: 1.3 mm over 12,742 km gives 21 microarcseconds.
7. **Telescopes in Spain, Arizona, Mexico, Chile and Hawaii, April 2017.** Seven telescopes at five sites saw M87. An eighth, at the South Pole, cannot see it (Papers II and IV). The recordings were stamped by hydrogen-maser atomic clocks.
8. **Each pair gives one pattern of stripes.** This is the standard principle of radio interferometry: each pair measures one Fourier component of the image.
9. **Four teams, no comparing notes, four rings.** Paper IV. The teams worked separately for seven weeks. All found rings of about 38 to 44 microarcseconds, brighter toward the south.
10. **The size matches Einstein's theory.** The stars' motions gave about 6.2 billion Suns, which predicts a dark edge of 37.6 (+6.2, −3.5) microarcseconds. The measured bright ring is 42 ± 3, just outside it. A rival estimate from gas motion was about half as heavy and predicted 21; the picture disagrees with it. The film notes this on screen. The 42 ± 3 is the official team's result ([Paper VI](https://arxiv.org/abs/1906.11243)), not a measurement of our picture, whose ring is 39 to 41 wide.
11. **One side is brighter because gas there rushes toward us.** Paper I's interpretation, tested against its library of simulations.
12. **The ring stays the same size; the bright patch moves.** Ring width 42.0 to 46.4 (2017), 40.7 to 44.4 (2018) and 43.1 to 44.4 (2021) microarcseconds, from the EHT team's 2025 paper.

## Our own reconstruction, including where it struggled

The film says "we tried it ourselves". We wrote a small imaging program (not the EHT team's software) and ran it on the public data.

- **Real data, 11 April 2017** (264 measurements, 100 closure phases). Starting from a blob, a disc and two spots, all three ended as a ring 39 to 41 microarcseconds wide, with a centre at about a third of the ring's brightness. All three fit the data well (reduced chi-squared near 0.5 for closure phases and 0.9 to 1.0 for amplitudes).
- **Settings.** The smoothing and calibration settings were chosen by how well the result fit the data. Settings that failed to fit were dropped.
- **Fake data from a plain disc.** Starting from a blob or from a disc, a filled disc-like patch came back, never a ring. This is what the film shows. Starting from two spots, the same settings failed to fit the data; with other settings that start gave an uneven patch with a slightly darker middle. A caption in the film says so.
- **Two further controls.** Fake data from two spots gave back two spots. Fake data from an even ring gave back a ring, though smaller (33 instead of 42) and with a weaker dark centre.
- **Other days.** We also tried 5, 6 and 10 April. Our simple program gave noisier pictures, mostly without a clean ring. The EHT teams did recover rings on all four days. We used 11 April because it has the best coverage.
- **Shown brightness.** Faint parts are slightly lifted. On the title and closing pictures, noise near the picture's edge is faded out. The test panels show it.

- **"Just added up" picture.** It uses the measurements after our program had corrected each telescope's timing and sensitivity errors. The raw timing alone is too scrambled by the atmosphere to add up directly.

So our test supports "the ring is in the data", but the strong evidence is the EHT's own work and later independent analyses. One appeared in Nature in 2026, using a different method on the same data, and found a ring of 42.2 ± 1.5 microarcseconds.

## Simplifications

- The simulated hole does not spin. M87's probably does.
- "The hole itself" means the event horizon, drawn at its standard (Schwarzschild) radius.
- "The hole shows up as a silhouette": the dark patch is a shadow in the light of surrounding gas. Some gas in front still glows faintly, as the film notes.
- The view down a wider and wider dish is a blur calculation on the simulated ring.
- The simulated gas moves much faster than in reality. Real changes in M87 take days or longer.

## References

- EHT Collaboration 2019, Papers I to VI, Astrophysical Journal Letters 875, L1 to L6. Used most: [Paper I](https://arxiv.org/abs/1906.11238), [Paper II](https://arxiv.org/abs/1906.11239), [Paper IV](https://arxiv.org/abs/1906.11241)
- EHT data release 2019-D01-01: https://github.com/eventhorizontelescope/2019-D01-01
- EHT Collaboration 2025, M87 in 2017, 2018 and 2021, Astronomy & Astrophysics: https://arxiv.org/abs/2509.24593
- Later work on what the ring is made of: [Johnson and others](https://arxiv.org/abs/1907.04329), [Gralla, Holz and Wald](https://arxiv.org/abs/1906.00873)
- Lai, Thyagarajan, Wong and Diakogiannis 2026, Nature: https://doi.org/10.1038/s41586-026-11241-9 ([CSIRO release](https://www.csiro.au/en/news/All/News/2026/November/confirm-black-hole))
- ESO release eso2208, doughnut comparison: https://www.eso.org/public/news/eso2208/
- Earth surface image: NASA Blue Marble

Narration is a synthetic voice (Kokoro). Music and sounds were synthesized for this film.

Corrected on 31 December 2026 after an independent fact-check: our own picture is now labelled as ours wherever it appears, and the description of the ring's light was improved.
