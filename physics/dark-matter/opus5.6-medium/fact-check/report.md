# Fact-check: Dark Matter

Film: `dark-matter/Dark Matter.mp4` (4:42, 1080p24, version of 20:19 UTC on 2026-12-31). Checked 2026-12-31 by a fresh Claude that did not make the film: narration, on-screen numbers and labels, frames, and the simulation files behind the pictures.

## Verdict
**One picture needs a small fix. The narration is right throughout.** In the cluster crash (3:30 to 3:38), the left-hand circle marked "mass is concentrated here" sits on top of the brightest gas, while the voice says that most of the mass is not with the gas. The real cluster shows a clear gap there; the film's simulation does not. Everything else checked out.

## Real errors

### 1. Left side of the cluster crash, 3:30 to 3:38 (picture and label)
- **Said:** "And most of it isn't with the gas. It's out here, with the galaxies." (3:28 to 3:32)
- **Shown:** two circles marked "mass is concentrated here". The right one is clear of the bright gas. The left one encloses the brightest gas in the picture.
- **Why it is wrong:**
  - In the real Bullet Cluster, both mass peaks are clearly separated from their gas, at about 8 sigma each. From the positions in [Clowe et al. 2006](https://arxiv.org/abs/astro-ph/0608407) (text and Table 2), the gap in the larger cluster is about 245 kpc (800,000 light-years) from the mass peak, or 209 kpc from its brightest galaxy.
  - In the film's own simulation data, that gap is only about 50 kpc (mass peak at 102, X-ray peak at 54). That is about five times too small, or some 30 pixels on screen. The left circle holds about 29% of all the X-ray light in the picture; the right one holds 3%.
  - This is a known limit of the model the film follows. [Springel & Farrar 2007](https://arxiv.org/abs/astro-ph/0703232) say that, unlike the observations, their simulation "does not show a significant spatial offset between the mass centroid of the parent cluster and its associated X-ray centroid".
  - The left circle is also centered on the average position of the galaxies (166 kpc), not on the calculated mass peak (102 kpc). The label is therefore about 43 pixels off.
  - The right side is good: 192 kpc in the film, 162 (from the mass peak) to 194 kpc (from the brightest galaxy) in the real cluster.
- **Fix (no new voice needed):** keep the circle and label on the right-hand cluster only, where the model matches the sky. Then add a caption such as "On the left, our simple model leaves gas and mass overlapping. In the real cluster they are about 800,000 light-years apart." Running the simulation again with the same settings will not help.
- **Also correct in the sources sheet:** "the gap between gas and galaxies all come out of the calculation" is true for the smaller cluster only.

## Optional polish
- **The breakup, 0:16 to 0:25 and 1:56 to 2:05.** The empty hole in the middle depends on how heavy the stars are assumed to be (0.5 Suns per Sun of light). The sources sheet says so, the screen does not. The main point is safe: beyond about 80,000 light-years, 95 to 100% of the stars and gas start out faster than escape speed for any reasonable star mass. A caption such as "Star masses estimated from their light" would cover it.
- **Black holes, 2:22 to 2:50.** The survey rules out dark objects from about 4 Earth masses to 860 Suns as the main ingredient. Much smaller black holes, about as heavy as an asteroid, are not tested by it. A caption could say so.
- **"Five times more gravity than everything we can see provides", 1:36.** The calculation gives 5.3 times as much, so "about five times the gravity" is the tidier wording. With heavier stars (0.7) it is 4.5.
- **Rebuild files.** The galaxy runs in `simulation-data.tar.gz` hold data only up to 352 million years; every later step is zeros, although `BUILD.md` says 720. The film uses at most 312, so nothing on screen is affected.

## Acceptable simplifications
- Mass from v²r/G is exact only for matter spread evenly around the center. The film's curve uses the measured layout instead.
- The halo has no sharp edge. "About 2 million light-years" is a fair round number.
- The bag of sugar is 1 kg; the caption gives 0.6 to 0.8 kg.
- The crash is head-on, seen from the side, and called a simulation on screen.
- Blue for dark matter, squeezed planet distances and exaggerated color shifts are all labeled.
- NGC 3198's curve comes from radio measurements of gas, not from Rubin and Ford. The film does not claim otherwise.

## Could not verify
- The LZ team's own paper was not opened. The numbers were checked against Berkeley Lab's announcement and the CERN Courier article.
- The original 1970 and 1980 Rubin papers were not opened; the 1978 one was.

## What I checked and recalculated
| Claim | Result |
|---|---|
| Earth 30 km/s, escape 42, Neptune 5.4, Mercury 47, Jupiter 13 | 29.8, 42.1, 5.4, 47.9 and 13.1 km/s. Mercury's average orbital speed is 47.4 to 47.9 depending on the method. Right |
| Neptune's speed and distance give the Sun's mass | 1.97 to 1.99 × 10³⁰ kg. Right |
| Rubin and Ford, "one galaxy after another", 1970s | [Rubin, Ford & Thonnard 1978](https://articles.adsabs.harvard.edu/pdf/1978ApJ...225L.107R): ten spirals, all curves approximately flat, out to 50 kpc. Right |
| NGC 3198 graph | Points, curve and both axes match the [SPARC](https://arxiv.org/abs/1606.09251) table: 149 km/s measured and 65 from visible matter at 144,000 light-years |
| About five times | (149/65)² = 5.3 with 0.5 Suns per Sun of light, SPARC's preferred value; 4.5 with 0.7, its upper limit for the average |
| It should be flying apart | From the starting positions and speeds: 26% of the simulated stars and gas are unbound at once (15% with star mass 0.7). Beyond 25 kpc it is 100% in both cases. By 200 million years the typical distance from the center has tripled. Right |
| Nearly 80 million stars, 20 years, 554 expected, 13 seen, ordinary stars explain them | 78.7 million, 2001 to 2020, 554 for one-Sun objects, 13, and "all thirteen" explained by known stars: [Mróz et al. 2024](https://arxiv.org/abs/2403.02386). Right |
| Gas outweighs the stars several times over | 5.5 against 0.54 (trillion Suns) at the main brightest galaxy, 5.8 against 0.12 at the smaller gas cloud ([Clowe et al.](https://arxiv.org/abs/astro-ph/0608407)). Right, and cautious |
| Changed gravity "still being tested. Most still need some unseen matter" | [Famaey 2026](https://arxiv.org/abs/2605.10022) finds missing mass centered on the galaxies. [Zhang et al. 2026](https://arxiv.org/abs/2606.19454) argue that many dead stars could supply it. Fair wording |
| Milky Way halo about 2 million light-years across | 292 ± 61 kpc radius gives 1.9 million (1.5 to 2.3): [Deason et al. 2020](https://arxiv.org/abs/2002.09497). Right |
| Five times more dark than ordinary matter | 0.120 / 0.0224 = 5.4 (Planck values as quoted in the sources sheet). Right |
| 0.6 to 0.8 kg inside the Earth | 0.3 to 0.4 GeV/cm³ gives 0.58 to 0.77 kg; densities from [Read 2014](https://arxiv.org/abs/1404.1938). Right |
| LZ: a mile underground, tons of xenon, one event, about 1 in 200 | Nearly a mile, 10 tonnes, one event in 220 live days, 2.6 sigma, about 0.5%, no claim of dark matter: [Berkeley Lab](https://newscenter.lbl.gov/2026/09/01/lz-sees-surprising-result-in-search-for-dark-matter/), [CERN Courier](https://cerncourier.com/a/lz-records-an-intriguing-event/). Right |
