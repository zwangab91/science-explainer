# Fact-check: Moving at the Speed of Light

**Film:** `light-speed/Moving at the Speed of Light.mp4` (4:42). Checked 31 December 2026 by a fresh Claude that did not make the film.

## Verdict

**One small on-screen correction needed.** The narration is right throughout, and the big claims hold up when recalculated: the order in which stars, dust and Big Bang afterglow take over, the constellations that swing into view, and the travel times. One moving marker contradicts the speed shown below it.

## Real errors

1. **2:38 to 2:45, the strip labelled "visible, ultraviolet, X-rays".**
   - **Shown:** The "starlight" marker sits in the green part of "visible" while the speed reads 99.0% to 99.1%. It only leaves the visible part at about 99.3%.
   - **Why it is wrong:** Light from dead ahead is squeezed by the factor γ(1 + v/c). At 99% of light speed that factor is 14, so a Sun-like star that peaks at 500 nanometers at rest peaks at about 35 nanometers, deep in the ultraviolet. Its peak left the visible range at about 27% of light speed. The film itself turns the sky ahead blue-white at 2:22, long before this. The source code shows the cause: the marker follows the timing of the narration, not the speed (`source/render.py`, function `dark`).
   - **Source:** The relativistic Doppler formula, recalculated here. The [Physics FAQ](https://math.ucr.edu/home/baez/physics/Relativity/SR/Spaceship/spaceship.html) describes the same shift of the whole spectrum.
   - **Fix:** Place the marker with 500 nm ÷ [γ(1 + v/c)] on a logarithmic scale. A faint second marker, "at rest", can stay in the visible part so the narration still fits. No new narration is needed.

| Speed on screen | Peak of a Sun-like star dead ahead |
|---|---|
| 99.0% | 35 nm (ultraviolet) |
| 99.5% | 25 nm (ultraviolet) |
| 99.8% | 16 nm (extreme ultraviolet) |
| 99.9% | 11 nm (edge of X-rays) |
| 99.92% | 10 nm (X-rays, by the usual boundary) |

## Optional polish

1. **End card, "All views computed from special relativity."** Positions and colors are computed, but the brightness of the stars from 2:46 to 2:58 is turned down by hand, and the soft Milky Way glow is painted rather than measured. Safer: "Positions and colors computed from special relativity. Brightness adjusted, as a camera would."

## Acceptable simplifications (no change needed)

- **2:46, "start to fade".** Right in direction, but stronger on screen than in reality. I get a total starlight brightness of magnitude −6.5 at 99.9% and −6.1 at 99.97%. The stars mainly lose out because the dust becomes far brighter.
- **1:20, running in the rain.** The usual picture for this effect. The film uses the exact relativistic formula for the views.
- **4:05, "that number falls to zero".** A limit, not a journey anyone could take, and the film says so at 0:33 and 4:12.
- Dust in our own solar system, other galaxies and the danger to the crew are left out.

## Could not verify

- I did not find a published simulation that includes the dust. [One detailed calculation](https://oikofuge.com/celestial-view-from-relativistic-starship-4/) leaves it out but says it would become visible before the Big Bang afterglow, as the film shows. The brightness figures are my own and rough. They treat all starlight as coming from Sun-like stars spread evenly over the sky, and the dust as spread evenly too.
- The temperatures of the afterglow (2.725 K) and of the Sun's surface (about 5,770 K) are textbook values that I did not look up again.

## What I checked and recalculated

| Claim | Result |
|---|---|
| Orion shrinks at 50% of light speed | Right. Angles near the center shrink to 0.58 of their size; I measured about 0.55 on screen. |
| Big Dipper swings in at 90% | Right. Its stars move from 87 to 112 degrees off center to about 25 to 37. |
| Scorpion appears at 99.9% | Right. From 142 to 148 degrees (behind you) to 7 to 9. |
| Orange backs of passed buildings at the edges | Right. At 90%, what you see 45 degrees off center is really 122 degrees off, behind you. |
| Sky ahead turns blue-white, sky behind reddens and goes dark | Right. |
| Stars, then dust, then Big Bang afterglow | Right. Dust passes the stars near 99.97%. The afterglow passes the dust near 99.9998%. |
| Dust "just twenty degrees above absolute zero" | Right. [Planck](https://arxiv.org/abs/1312.1300v5) finds a mean of 19.7 K. |
| Afterglow "almost as hot as the surface of the Sun" | Right. 5,451 K at 99.99995%. |
| "Brighter than everything else" | Right. Magnitude −21 against −17 for the dust and −3 for the stars. |
| 1,000 years becomes 436, 141, then 1 | Right, for 90%, 99% and 99.99995%. |

## Added later on 31 December 2026: which way round the microwave sky is shown

**No correction needed.** The shot captioned "the real microwave sky, mapped by NASA's WMAP" (3:28 to 3:35) does not use the Planck files that came out mirror-reversed in other films. I compared the frame at 3:29 with NASA's map in all 48 possible orientations. It is the right way round and in its true place for the direction the ship faces (correlation 0.96; no other is above 0.51).
