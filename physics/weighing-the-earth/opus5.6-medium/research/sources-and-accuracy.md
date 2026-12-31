# Weighing the Earth: sources and accuracy

Main source: Henry Cavendish, "Experiments to Determine the Density of the Earth", Philosophical Transactions 88 (1798), 469 to 526: [scan](https://jhanley.biostat.mcgill.ca/bios601/Mean-Quantile/Cavendish1798.pdf). The sizes below are his.

## What was calculated, not drawn
- **The arm's motion.** The swinging in the telescope view and on the graph is a solved torsion balance (`phys.js`): pull of each big ball on each small ball, stiffness of the wire from the swing time, arm and balls from his sizes. Checked against his own readings in two ways:

| Wire | One swing, side to side | Our shift from the middle | His reading |
|---|---|---|---|
| second, stiffer (used in the film) | 423 s, 7 min | 3.11 marks | 3.1 marks |
| first | 895 s | 13.9 marks | 14.1 to 14.3 marks |

- **8 mm** from one side to the other: calculated 7.99 mm at the ruler. His measured shifts, 6.18 and 5.92 marks of 1/20 inch, are 7.8 and 7.5 mm.
- **The shed's apparatus** (arm, box, balls, wire, telescopes, room) is built to his published measurements.

## The numbers
| In the film | Exact | Where from |
|---|---|---|
| small ball 0.73 kg | 11,262 grains = 0.7298 kg | his paper |
| big ball 158 kg, "two people" | 2,439,000 grains = 158.04 kg | his paper |
| 22 cm between centers | 8.85 in = 22.48 cm | his paper |
| pull = one grain of fine sand | 1.52×10⁻⁷ N, the weight of 15.5 micrograms, a quartz grain 0.22 mm wide | calculated with the modern G |
| a mug of sand | 0.73 kg of dry sand is about 0.46 liter | calculated |
| 47 million times | 9.82 m/s² divided by G×158.04/0.2248² = 4.70×10⁷ | calculated; his own result gives 46.5 million |
| 28 million times farther | 6,371 km / 0.2248 m = 2.83×10⁷ | calculated |
| 6 million billion billion kg | the rounded numbers on screen give 5.8×10²⁴; exact 5.97×10²⁴ kg | [NASA fact sheet](https://nssdc.gsfc.nasa.gov/planetary/factsheet/earthfact.html?level=1) |
| his average 5.45, today 5.51 | the mean of his 29 results is 5.448; modern 5.513 | paper; our own average |

- He printed 5.48. A small arithmetic slip was found later (by Francis Baily); the corrected average is 5.45, 1.2% below today's value: [Max Planck Research Library](https://www.mprl-series.mpg.de/studies/7/19/index.html).
- He gave the Earth's **density**, not its mass in kilograms, and not the constant G. The film says he "gave his answer another way". The step to kilograms is ours.

## History
- The experiments began in August 1797 and ended in spring 1798, in an outbuilding at his home in Clapham, then outside London: [Clapham Society](https://www.claphamsociety.com/article/43-henry-cavendishs-clapham-observatory/).
- John Michell designed the apparatus and died in 1793; it reached Cavendish through Francis Wollaston. Cavendish says so on his first page.
- Newton judged that even a whole mountain's pull would be too weak to notice; Maskelyne measured Schiehallion's in 1774: [Schiehallion experiment](https://en.wikipedia.org/wiki/Schiehallion_experiment), [MacTutor](https://mathshistory.st-andrews.ac.uk/Extras/Maskelyne_Schehallien/).
- General check: [American Physical Society](https://www.aps.org/apsnews/2008/06/1798-cavendish-weighs-world), [Wikipedia](https://en.wikipedia.org/wiki/Cavendish_experiment).

**A trap in other accounts:** Cavendish's "time of vibration" is one swing from side to side, half of what we now call a period. Some web pages treat it as the full period. His own numbers only work out with the half (table above), so the film says "each swing takes seven minutes" and labels it "side to side".

## Simplifications
- The swings are sped up (a clock shows it). How fast they die away is our assumption; he did not wait for that, but averaged the turning points.
- The arm's turning is greatly exaggerated where the caption says so. Arrows are not to scale.
- The front of the box is left off in many shots so that the arm can be seen.
- The numbers on the ruler are arbitrary; the marks are his size, 1/20 inch.
- The boards, night garden, lantern, rope fittings and the figure of Cavendish are illustrations. No picture of the building is known to us. His violet suit and cocked hat follow descriptions by people who met him ("faded violet", "the cocked hat", "frilled shirt-wrist"), quoted in George Wilson's 1851 biography: [excerpts](https://laudatortemporisacti.blogspot.com/2011/10/one-of-most-ungregarious-of-beings.html).
- Each big ball also pulls the far small ball a little the other way (under 0.2%), and the box and rods pull too. Cavendish corrected for these; the film leaves them out.
- "The Earth pulls as if all of it were gathered at its center" is Newton's theorem for a ball made of even layers, very nearly true for the Earth.
- "The weight of the Earth's iron core": Cavendish's number showed that something much denser than rock lies below. That it is iron, 10 to 13 times as heavy as water, came later, from earthquake waves.
- The Moon, Sun and Jupiter: their masses compared with the Earth's (1/81, 333,000, 318) come from orbits; Cavendish's number turns them into kilograms. Sizes are not to scale.
- Schiehallion is drawn from real elevation data, seen from the west; grass and light are painted on.

## Credits
Figure of Cavendish built from Microsoft Rocketbox people (MIT licence). Earth and Moon images from the three-globe and three.js packages (NASA imagery). Elevation: AWS Terrain Tiles. Narration: Kokoro, a synthetic voice. Music and sounds were synthesized for this film.
