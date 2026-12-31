# What If You Fell Into the Sun? Sources and accuracy

The Sun in this film is computed, not painted from imagination. Its temperature, density and "fogginess" (opacity) come from Model S, a standard solar model. For each pixel near and below the surface, the renderer adds up the light emitted and absorbed along the line of sight.

## What was derived (phys.py, mc.py)
| Claim in the film | Result | How |
|---|---|---|
| The fall takes 65 days | 64.6 days, from rest at the Earth's distance | Free fall under gravity |
| More than 2 million km/h | 616 km/s, or 2.2 million km/h, at the surface | Energy conservation |
| Gas thousands of times thinner than air | 0.0002 kg/m3, about 6,000 times thinner | Model S |
| At this speed the gas would crush you: about 700 times air pressure | 750 atmospheres at the surface, rising with depth (gas density times speed squared; roughly 10% less on a blunt body). Braking would peak above 15,000 g | Model S density at 616 km/s; good to about a factor of two |
| Your hand vanishes within three seconds, with gas drag switched off | Sight distance falls below half a metre 1,430 km down, 2.3 s at 616 km/s | Model S opacity |
| Light grows brighter and bluer | Colour of an ideal glowing body at the local temperature | Planck's law and the eye's colour response |
| You float almost halfway in | Gas density matches a person (985 kg/m3) 47% of the way down | Model S |
| Iron 66%, gold 74% | Where gas density matches 7,870 and 19,300 kg/m3 | Model S |
| One litre weighs 150 kg | 154 kg | Model S |
| Core gas the size of a person makes under 20 W | 18 W for 0.07 m3 | Model S energy rate |
| A flash goes under a tenth of a millimetre | 0.05 mm at the center | Model S opacity |
| Straight out in just over two seconds | 2.3 s | Radius divided by light speed |
| Zigzag takes tens of thousands of years | About 31,000 years to the base of the churning outer layer | Random-walk formula, confirmed by a Monte Carlo simulation to 1% |
| One X-ray becomes thousands of rays | About 2,700 | Ratio of center to surface temperature |
| Energy takes tens of millions of years | 25 million years | Heat stored in the gas divided by the Sun's output |

## Where experts' numbers differ
- Published zigzag times run from about 10,000 to 170,000 years. Fiorentini and Ricci find 40,000; Mitalas and Sills find 170,000. The film therefore says "tens of thousands" and gives no single figure.
- Stix (2003) argues that the energy, as opposed to the light, needs about 30 million years, because the gas holds far more heat than the light does.

## Simplifications
- The magic suit ignores heat and pressure. The film says on screen that gas drag is switched off for the fall into the fog. With drag on, a spread-out person would lose half their speed in about 600 km, a little over a second, and would not reach the depth where the hand vanishes in three seconds. Drag is back on for the floating scene, since something has to stop you there. Real comets that hit the Sun are destroyed in the same thin gas.
- The glowing shock in front of the astronaut is an artist's impression.
- The floating depths compare densities at normal, uncompressed values. Real iron and gold would be vapour at these temperatures.
- The visor adds contrast. By eye, the surface cells would differ less in brightness. The corona is brightened too: beside the Sun's disc it is about a million times fainter.
- The cells' pattern is generated to match measured size, lifetime and contrast. It is not a full simulation of the gas flow. Their size varies from about 500 to 2,000 km and their life from 5 to 10 minutes.
- Opacity is averaged over all colours, so sight distances are good estimates rather than exact values for visible light.
- The cutaway colours, the cleared fog, the size of the zigzag steps and the brightness of the detector flashes are illustrative. In the relay picture, light splits in neat doublings; the real process is messier.
- "About twenty a day" is the number of solar neutrinos Super-Kamiokande identifies: 65,443 in 2,970 days.

## Sources
- Christensen-Dalsgaard et al., "The current state of solar modeling", Science 272, 1286 (1996): Model S
- Mitalas and Sills, Astrophysical Journal 401, 759 (1992): https://ui.adsabs.harvard.edu/abs/1992ApJ...401..759M/abstract
- Fiorentini and Ricci (1997): https://arxiv.org/pdf/astro-ph/9702133
- Stix, Solar Physics 212, 3 (2003): https://link.springer.com/article/10.1023/A:1022952621810
- Granulation review, Living Reviews in Solar Physics (2018): https://link.springer.com/10.1007/s41116-018-0013-5
- Super-Kamiokande Collaboration, solar neutrinos (2024): https://arxiv.org/pdf/2312.12907
- Super-Kamiokande Collaboration, second gadolinium loading (2024), why the label no longer says "pure water": https://arxiv.org/abs/2403.07796
- Brown, Carlson and Toner, comets hitting the Sun (2015): https://arxiv.org/abs/1507.05062
- NASA, why Parker Solar Probe does not melt: https://www.nasa.gov/missions/parker-solar-probe/traveling-to-the-sun-why-wont-parker-solar-probe-melt/
- NASA, Parker Solar Probe's 30th pass (Dec 2026): https://science.nasa.gov/blogs/parker-solar-probe/2026/12/09/nasas-parker-solar-probe-marks-30th-solar-encounter/
