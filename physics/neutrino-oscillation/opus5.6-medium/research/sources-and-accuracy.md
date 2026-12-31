# Neutrino Oscillation: sources and accuracy

Film: 3:39, 1080p, 30 frames a second. Question: where did two thirds of the Sun's neutrinos go?

## What the film claims, and where it comes from

| Time | Claim | Basis |
|---|---|---|
| 0:01 | Ray Davis, 1960s, a tank of dry-cleaning fluid nearly a mile down | Homestake mine, 615 t of C2Cl4 (about 100,000 US gallons), 4,850 ft / 1,478 m deep. Davis's National Academy of Sciences memoir; Davis, Prog. Part. Nucl. Phys. |
| 0:24 | A neutrino turns chlorine into argon; atoms counted one by one | Reaction: electron neutrino + Cl-37 gives Ar-37 + electron |
| 0:34 | About three expected every two days, one found | Calculated here from 2.17e30 Cl-37 atoms. Measured 2.56 SNU = 0.48 a day. Predicted 7.6 to 8.5 SNU = 1.4 to 1.6 a day. Averages over the whole experiment (the first results, 1968, were an upper limit) |
| 0:44 | Other detectors came up short too | Kamiokande and Super-Kamiokande (Japan), SAGE (Russia), GALLEX/GNO (Italy). Review: hep-ex/0302035 |
| 0:50 | The Sun's ringing confirmed the solar model | Helioseismology, sound speed inside the Sun. Bahcall, physics/0406040 |
| 1:44 | Each neutrino is a blend of three waves of different mass | Standard three-neutrino mixing. Values: NuFIT 6.0 (arXiv 2410.05380), and JUNO (arXiv 2609.37895) for the solar pair |
| 1:58 | Japan: 295 km, almost no muon neutrinos left at the right energy | T2K (arXiv 2310.11942), beam peak 0.6 GeV. Calculated here at 295 km: electron 5.2%, muon 0.9%, tau 94% |
| 2:17 | Twice as far, nearly all change back | Calculated: muon share is back to 99.3% at 606 km. There is no detector there on this beam. Repeating cycles have been measured by KamLAND (arXiv 0801.4589) |
| 2:33 | Electron kind: one third. All kinds: as many as predicted | SNO 2002 (nucl-ex/0204008): electron 1.76, all kinds 5.09, predicted 5.05 million per square cm per second. These are only the rare high-energy (boron-8) neutrinos SNO could catch, about 1 in 13,000 of the 65 billion a second the Sun sends (solar model table in hep-ph/0301276). A caption says so |
| 2:45 | Most of the change happened inside the Sun | The matter (MSW) effect; Smirnov, arXiv 1609.02386. Calculated here for 10 MeV: 31% electron, 41% muon, 28% tau at the surface. Integrating the Schrodinger equation directly gives 33/40/27 on average |
| 3:14 | The heaviest neutrino is at least a million times lighter than an electron | KATRIN: below 0.45 eV, plus the small measured mass differences. 511,000 eV / 0.45 eV = 1.1 million |
| 3:21 | Davis got the Nobel Prize in 2002, aged 88 | Born 14 Oct 1914, prize presented 10 Dec 2002, died 31 May 2006 |

Calculations: `phys/osc.py` in the source archive.

## Simplifications

**Physics**
- "Oscillation" and what happened to the Sun's energetic neutrinos are not the same process. The Japanese beam really does swing back and forth in flight. The energetic solar neutrinos changed gradually inside the dense Sun, then stopped. The film says this at 2:45.
- "Two thirds" holds for energetic solar neutrinos, the kind Davis and SNO mostly caught. Most solar neutrinos have low energy, and a little over half of those still arrive as the electron kind. A caption says so.
- The Sun scene draws a smooth change. The first instants, from 100% electron kind to the average blend at the centre, are eased in.
- The change scene at 1:12 is only an idea at that point in the story, and is captioned so.
- The three pendulums follow the exact slow-exchange solution for three coupled swings with the same mathematics as neutrino mixing. The smallest mixing angle, the CP phase and a fast small ripple are left out.
- The three waves are not to scale. Their ripples stand for how fast each part's phase advances, not for a measured wavelength. Their slipping is sped up enormously. Which mass is heaviest is not settled, and is captioned so.

**SNO**
- SNO could not tell muon from tau neutrinos. Colors are drawn in, and the half-and-half split of the two in the third jar is for illustration. Both shots say it could not tell them apart.
- Its all-kinds count was really made from the glow after a loose neutron was captured, not from three different colored rings.
- Beads are rounded: 50.5, 17.6 and 50.9 shown as whole beads. The all-kinds measurement is uncertain by about 12%, the prediction by about +20% and -16%.

**Pictures**
- Neutrinos are invisible. Streaks and colors are drawn so they can be followed.
- The cavern is wider than the real chamber, so the tank can be seen. The room, the figure of Davis and the clothing are illustrative, not portraits.
- The Sun's wobble is hugely exaggerated.
- Japan and its neighbors are real elevation data, with heights stretched five times. The beam is drawn above the land, but really runs underground, up to 1.7 km deep.
- The Earth beside the Sun is not to scale.

## Corrected after the independent fact-check (31 December 2026)
- 2:33 to 2:44: the jars now say they count only the rare high-energy neutrinos SNO could catch. The first jar reads "what the Sun should send".
- 1:58 to 2:21: the map now holds real terrain for all of Japan and its neighbors. Before, the land stopped at a map edge.
- 0:41 to 0:43: the year counter now runs to 2001, when SNO's first result came out.

## Credits
Person: Microsoft Rocketbox avatar (MIT). Terrain: Mapzen / AWS Terrain Tiles. Earth textures: three-globe. Voice: Kokoro (open source). Rendering: three.js. Music and sound effects: synthesized for this film.
