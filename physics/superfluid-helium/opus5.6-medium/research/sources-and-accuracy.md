# Superfluid Helium: sources and accuracy

## Claims in the narration
| Said in the film | Checked value | Basis |
|---|---|---|
| Boils at minus 269 °C; bubbling stops about two degrees above absolute zero | 4.2 K (−268.95 °C); 2.17 K | [CERN](https://home.cern/science/engineering/cryogenics-low-temperatures-high-performance/); [Balibar, history of the discovery](https://arxiv.org/abs/physics/0611119) |
| Bubbling stops because heat travels so easily | very large thermal conductivity below 2.17 K | Balibar (above) |
| 1937: Kapitza in Moscow, Allen and Misener in Cambridge | notes received by Nature 3 and 22 Dec 1937, printed Jan 1938 | Balibar; [Allen and Misener](https://www.nature.com/articles/141075a0) |
| On screen: at least 1,500 times less friction than ordinary liquid helium, gap 0.0005 mm | Kapitza's viscosity estimate; slit of 0.5 micrometers | Balibar |
| Kapitza named it superfluid | yes | Balibar |
| Film about a hundred atoms thick | about 30 nm on glass near a centimeter above the liquid (83 to 100 atoms at 0.36 to 0.30 nm each) | [film flow paper](https://arxiv.org/abs/1807.05685); [summary](https://ftloscience.com/liquid-helium-superfluid/); [Heidelberg lecture notes](https://uebungen.physik.uni-heidelberg.de/c/image/d/vorlesung/20241/1875/material/LT2024_04.pdf) (about 20 nm at 10 cm) |
| Film slides at about 25 cm a second | measured flow of 7.5 × 10⁻⁵ cm³ per second per cm of rim, divided by 30 nm | Daunt and Mendelssohn 1939, figure quoted in the summary above (original paper not opened) |
| Cup empties in two and a half hours | 1.08 cm of level an hour for a cup 1 cm wide inside, 2.7 cm deep, at about 1.5 K or colder; closer to 2.17 K the film carries less and the cup takes longer | calculated: 2 × flow ÷ radius |
| Water would creep a quarter of a millimeter a day; over twenty thousand years | 0.254 mm a day at 20 °C; 24,000 years | calculated: a 30 nm film pulled by gravity, average speed = density × g × thickness² ÷ (3 × viscosity). Ignores evaporation |
| The flow has a top speed, so the cup drains steadily | level falls in an almost straight line | summary above; Heidelberg notes |
| Each ripple or whirlpool costs more energy than a gentle flow can pay | Landau's argument: a very long ripple can cost very little energy, but every ripple costs more than a slow flow gives up by making it, so there is a speed limit; confirmed with ions in helium (about 46 m/s at 25 bar; about 58 m/s at low pressure) | [Lancaster experiment](https://eprints.lancs.ac.uk/id/eprint/32514/1/PTRS1977BreakdownPrePrint.pdf); [review](https://arxiv.org/abs/cond-mat/0303561) |
| LHC magnets at 1.9 K whenever it runs, about 120 tonnes of helium, colder than outer space (2.7 K) | yes; stopped on 29 June 2026 for an upgrade and warmed to room temperature, due back in mid-2030 | CERN (above); [CERN on the warm-up](https://home.cern/the-lhc-is-being-warmed-up-from-near-absolute-zero-to-room-temperature/) |

## What is calculated, not drawn by hand
- **Drops.** The hanging drop follows the balance of surface tension and gravity for liquid helium (largest hanging drop about 2 cubic mm, one every 9 seconds in real life). The stretching and pinching at the end is animated by eye.
- **Ordinary liquid.** 1,480 atoms with standard pair forces between two rough walls, in two dimensions. Energy is conserved to about 0.05%. The two bars show the shared motion falling and the random motion rising.
- **One wave.** The Gross-Pitaevskii equation, flow past ten soft bumps. At the gentle speed (0.20 of the speed of sound) the push on the bumps is practically zero (under 0.02). At 0.92 it is about 12 in the same units, and whirlpools form. Bright stripes are the wave's crests.
- **Film picture.** 90,000 atoms packed at the real density of liquid helium. The motion is slowed about 40 million times.

## Simplifications
- Real liquid helium is nearly invisible. Color, glow and extra light bending were added; the film says so on screen. The film is far too thin to see.
- Drops fall in slow motion in the close-ups. Time-lapses are labeled.
- Below 2.17 K a small share of the liquid still behaves like an ordinary liquid (about a tenth at 1.5 K). In the thin film that share is held still by the wall, and only the superfluid part moves. The first layer or two of atoms stick to the glass.
- "One wave" means the superfluid part moves together. It does not mean every atom is in the same single-atom state; in real helium only about a tenth are.
- The simulated superfluid is the simplest model. Real helium is much denser, and in a film whirlpools set the top speed (tens of cm a second) long before Landau's limit of tens of meters a second.
- "Ordinary liquid helium barely gets through" depends on the pores; they must be about a micrometer or smaller.
- Water wets clean glass and can form such a film. Its speed here is an idealized comparison.
- The cup would normally sit inside a sealed, cold vessel. That vessel is left out. The threads holding the cup would also carry a little film.
- The collider tunnel is a simplified model with the real curve of the ring.
