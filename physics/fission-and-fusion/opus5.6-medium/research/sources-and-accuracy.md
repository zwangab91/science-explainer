# Fission and Fusion: sources and accuracy notes

Every number on screen is computed in `phys.py` from measured masses, unless noted.

## What the valley is
- Height = mass per particle (proton or neutron) of the neutral atom, minus that of iron-56. Data: Atomic Mass Evaluation 2020 (Wang et al., Chinese Physics C 45, 030003, 2021), ground-state table as shipped with pynucastro. With mass as height, any drop is exactly the energy released, including beta decays.
- On this measure iron-56 is the lowest nucleus of all (930.412 MeV). Nickel-62 is 0.006 MeV higher per particle, although it has the largest *binding energy* per particle (Fewell, Am. J. Phys. 63, 653, 1995). The film says "at the very bottom is iron", which is right for weight.
- Left to right = width of the nucleus, proportional to (number of particles)^(1/3). Front to back = share of protons. The terrain follows the measured masses along the floor and near it. Farther up the side walls it follows a smooth parabola, softened at the top, and rock texture is decoration. The far-left plateau beyond hydrogen has no meaning. More than a quarter of the table's masses, all far from the floor, are evaluated estimates, not measurements.
- The ribs across the valley are real: nuclei with even numbers are slightly lighter.

## Numbers
| Statement | Value | Source |
|---|---|---|
| Hydrogen to helium, particles get lighter | 0.712% (26.73 MeV per helium, neutrinos included) | AME2020 |
| "falls most of the way down" | 80% of the drop from hydrogen to iron | AME2020 |
| Proton alone; per particle in a carbon-12 nucleus | 1.0073; 0.9997 u (electrons removed) | CODATA, definition of u |
| Fission vs hydrogen fusion per pound | 1/7.7 to 1/7.9 | AME2020: U-235 + n to Ba-141 + Kr-92 + 3n, then beta decay to Pr-141 and Zr-92, 199 MeV. Average per fission 202.8 MeV (Kopeikin et al., hep-ph/0410100) |
| One 8 g pellet = about one ton of coal | 27 to 31 GJ at 45 to 50 GW-days per ton of uranium; coal 24 to 29 GJ per ton | whatisnuclear.com pellet calculation agrees for a 10 g pellet (1.2 t). Pellet mass varies by reactor |
| "worth about twice as much" | glue lost 171 MeV, push saved 344 MeV | liquid-drop formula (surface 17.8, Coulomb 0.711 MeV). An estimate, labelled so |
| Neighbours touching, 3 / 5.7 / 6.4 / 8.1 | computed from packed balls (contact within 12%) | illustration, labelled "packed-ball model" |
| Sun's core 15 million °C | standard solar models | thermal energy about 1.35 keV against a barrier of hundreds of keV, so tunnelling is needed |

## Simplifications
- Nuclei are quantum objects. Balls with fixed places are a model.
- "Glue" is the residual strong force; "push" is the electric force. On the curves, "push" also includes the cost of the extra neutrons that heavy nuclei need because of the push (the asymmetry term).
- Hydrogen fusion is drawn as one step. In the Sun it takes several, and two of the four protons become neutrons. The barrier curve shows only the push and the short-range glue.
- Barium-141 and krypton-92 are one common outcome of many. Three neutrons fit this split; the average is about 2.4.
- After the cut, the pieces' motion follows the electric push between their charges, slowed enormously.
- "Bump in front of every step" is not visible in the valley, which shows only starts and ends. The bump is shown separately.
- Used fuel is also radioactive because of plutonium and similar elements, hence "much of".
- Where uranium formed: neutron-star mergers are a confirmed site of heavy-element formation; rare kinds of stellar collapse are candidates (Bandyopadhyay & Beers 2025, arXiv:2507.08760). The film states the first as fact and the second as "perhaps". Loose neutrons sit at the top of the cliff because gravity's energy put them there; building uranium from them is itself downhill.
- The star cutaway and the collision are artist's views, labelled.

## What is schematic in the pictures
- The energy hill between two protons is not to scale: the real one is far taller compared with the Sun's typical particle energy (stated on screen).
- The three neutrons' directions and the spacing of nuclei in the chain reaction are drawn for clarity.

## Corrections after the independent fact-check (31 December 2026)
- Uranium's origin: the narration no longer presents ordinary collapsing stars as a known source.
- The curve "the two costs added together" is now shown at its true height, above both parts, before it slides down to become the valley floor (the slide only moves the zero of the scale).
- Labels now read "gold line: measured nuclear masses" and "joining iron to iron: uphill".
