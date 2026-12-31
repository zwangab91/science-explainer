# Fact-check: What If You Fell Into the Sun?

Film: `<project files>/falling-into-the-sun/` (4:07). Checked 31 December 2026 by a fresh Claude (Opus 5.6) that did not make the film.

**Verdict: needs correction.** One real error, at 0:54 to 1:09. One small outdated label, at 3:39. Everything else checked out.

## Real errors

### 1. "There is nothing to hit" (0:54 to 1:09)

**What the film says.** "You are coming in at more than two million kilometers an hour. So you brace for impact. Nothing. There is nothing to hit. The gas here is thousands of times thinner than the air you breathe."

**Why it is wrong.** The Sun has no solid surface, and the gas is about 6,000 times thinner than air. Both of those are right. But the push of gas grows with the square of speed, and 616 km/s is about 1,800 times the speed of sound in air. At that speed the thin gas hits extremely hard. I worked this out from the gas densities in the solar model the film itself uses (Model S), for a person plus suit of 150 kg:

| | Spread out, 0.7 m² | Head first, 0.15 m² |
|---|---|---|
| Pressure of the oncoming gas at the visible surface | about 630 times sea-level air pressure | about 740 times |
| Strongest braking | about 26,000 g | about 17,000 g |
| Half the speed is gone by | about 440 km down, after 1 second | about 1,190 km down, after 2.5 seconds |

So a viewer leaves with the opposite of the truth: this would be a violent impact with gas. Published work on comets that hit the Sun says the same. They are crushed by the pressure of the oncoming gas and end in an explosive airburst within a few hundred kilometres of the visible surface.

**What else depends on it.** The "real time" depth counter, and "Within three seconds of falling in, it's gone" (1:20), assume the fall continues at full speed. With gas drag, a spread-out person would not reach the depth where the hand vanishes in three seconds.

The sources sheet says the suit "ignores heat, pressure and drag". The film never says so. At 0:03 it only gives the viewer "a suit that can't burn".

**Source.** Brown, Carlson and Toner 2015, [arXiv:1507.05062](https://arxiv.org/abs/1507.05062), abstract and sections 1 to 3. Density: Model S, recalculated.

**Suggested fix.** Replace 0:58 to 1:05 with something like: "So you brace for impact. There is nothing solid to hit. Just gas, thousands of times thinner than air. At this speed even that would hit you like a wall, but your magic suit shrugs it off." A small caption for the counters, such as "gas drag switched off", would cover the rest.

### 2. "50,000 tons of pure water" (label, 3:39 to 3:46). Minor, out of date

**Why it is wrong.** Super-Kamiokande's water has not been pure since 2020. It holds dissolved gadolinium: 13 tons of gadolinium sulfate were added in 2020 and about 26 tons more in 2022.

**Source.** Super-Kamiokande Collaboration 2024, [arXiv:2403.07796](https://arxiv.org/abs/2403.07796).

**Suggested fix.** "50,000 tons of water".

## Acceptable simplifications

- **"Tens of thousands of years" for the zigzag (2:55).** The number people usually quote is 170,000 years (Mitalas and Sills 1992). It uses a looser definition of the escape time. The average time for light's random walk to reach the surface comes out at about 31,000 years in my own calculation, which agrees with the film. Expect comments about it.
- **"You float, like a cork in water" (1:49).** A cork rests on top of water, while you would hover inside the gas. The idea is still clear.
- **Gold tint near the surface and in the cutaway.** The film says the Sun is white, then shows gold for contrast.
- **The ring of lit detectors (3:41)** is far denser than one solar neutrino would make.
- **"Fifteen million degrees".** The model gives 15.7 million.

## Checked and correct

| Claim | My result |
|---|---|
| 65-day fall from Earth's distance | 64.6 days |
| More than two million km/h | 616 km/s, or 2.2 million km/h |
| Height counter, 0:56 to 1:01 | falls 3,080 km in 5 seconds, which is 616 km/s |
| Gas 0.0002 kg/m³ against 1.2 for air | matches Model S |
| Depths where you, iron and gold float | 47%, 66% and 74% of the way in |
| Centre: 150 kg per litre, under 20 watts for your volume | 154 kg per litre, 18 watts |
| Step of less than a tenth of a millimetre | 0.05 mm at the centre |
| Just over two seconds straight out | 2.3 seconds |
| Energy takes tens of millions of years | about 30 million ([Stix 2003](https://link.springer.com/article/10.1023/A:1022952621810)); 26 million ([arXiv:1906.01932](https://arxiv.org/abs/1906.01932)) |
| Cells as wide as Texas, gone in about ten minutes | 500 to 2,000 km, 5 to 10 minutes ([review, 2018](https://link.springer.com/10.1007/s41116-018-0013-5)) |
| About twenty neutrinos a day | 65,443 in 2,970 days, or 22 a day ([arXiv:2312.12907](https://arxiv.org/abs/2312.12907)) |
| Corona hot but thin; sunlight does the heating | [NASA, Parker Solar Probe](https://www.nasa.gov/missions/parker-solar-probe/traveling-to-the-sun-why-wont-parker-solar-probe-melt/) |

## Could not verify

- My drag figures use a simple drag formula. They ignore the shock-heated layer and any change of shape, so treat them as good to about a factor of two. The conclusion does not depend on that.
