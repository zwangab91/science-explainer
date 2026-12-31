# Fact-check: Blackbody Radiation

**Film:** `blackbody-radiation/` (3:59). Checked 31 December 2026 by a fresh Claude that did not make the film: the narration, frames every 4 seconds, and a recalculation of the numbers and curves.

## Verdict

**Accurate. One number is spoken and shown differently**, which is worth a quick fix. The history is better than in most textbooks.

## Real errors

### 1. Betelgeuse has two temperatures (small)

- **Where:** 3:19 to 3:23.
- **What is said and shown:** The voice says "around thirty five hundred degrees". The label says "about 3,600 K".
- **Why it matters:** The best recent measurement is 3,600 ± 25 K, so the label is right and the voice is not. In Celsius it would be about 3,330 degrees, so that does not explain it either.
- **Source (opened):** [Levesque and Massey 2020](https://arxiv.org/abs/2002.10463).
- **Suggested fix:** Say "around **thirty six hundred** degrees".

## Acceptable simplifications (no change needed)

- **"It doesn't matter what is glowing."** Exact inside a sealed kiln, which is where the film says it.
- **2:02, "new measurements broke the best formula".** Earlier 1900 measurements in Berlin had already raised doubts. The October ones settled it.
- **2:18, energy "comes in steps".** Historians debate how literally Planck meant this in 1900. The film rightly says that he did not believe in packets of light.
- **"First red. Then green. Then blue."** The order is right. The staircases' brightness is on an adjusted scale.
- **"Degrees" for kelvin** in the star temperatures.

## Could not verify

Nothing of substance.

## What I checked and recalculated

| Claim | Result |
|---|---|
| Tea would outshine the Sun by 1.6 times in visible light | Old rule: 37 MW per square metre. Sun: 23. Ratio 1.6. Right. |
| Faint red at around 500 °C, label from about 525 °C | Matches the classic Draper point, 525 °C. |
| The nine dots of October 1900 | Match the table in [Rubens and Kurlbaum](https://ifsc.usp.br/lavfis/wp-content/uploads/2025/03/On-the-Heat-Radiation-of-Long-Wave-Length-Emitted-by-Black-Bodies-at-Different-Temperatures.pdf). Planck's formula fits them within about 3 units out of 217, and Wien's misses badly. Both drawn curves are right. |
| "An act of desperation", 1931 | Letter to R. W. Wood, 7 October 1931 ([Physics Today](https://aip.brightspotcdn.com/PTO.v19.i11.23_1.online.pdf)). Right. |
| Planck was not fighting the "ultraviolet catastrophe"; the name dates from 1911 | [Kragh, Physics World](https://physicsworld.com/a/max-planck-the-reluctant-revolutionary/). Right. |
| Rigel about 12,000 | 12,100 ± 150 K ([source](https://arxiv.org/abs/1201.0843)). Right. |
| The kiln curve at 1,230 °C | Peak and visible edge are in the right places. |
| Less than three degrees above absolute zero | 2.725 K. Right. |

## Added later on 31 December 2026: which way round the sky map is shown

**The real sky map in the afterglow shot (3:27 to 3:33) is mirror-reversed, left and right swapped.** This is a small picture fault, not a reason to re-render by itself. The caption reads "afterglow of the Big Bang, tiny differences exaggerated". It does not say "real data", and no viewer would notice.

- **Which map:** the six map files are identical to those in the Big Bang's Afterglow and Cosmic Inflation films. They come from Planck's first public release, 2013 (R1.20). No release is named on screen or in the sources sheet, so nothing is labeled wrongly.
- **Test:** I laid NASA's WMAP map, made by a different satellite, over a frame at 3:30 in all 48 possible orientations, through the film's own camera at the center looking outward. The best fit is a mirrored one (correlation 0.94). The best fit the right way round is only 0.21.
- **Fix:** in `web/s_data.js`, in the shader of the sky dome (line 8), change `textureCube(m,normalize(p)).r` to `textureCube(m,normalize(p)*vec3(-1.,1.,1.)).r`. The camera will then look at a different part of the sky, which does no harm here.
- **Optional:** the sources sheet could say "Planck's first public release, 2013 (R1.20), with the strip behind the Milky Way filled in".
