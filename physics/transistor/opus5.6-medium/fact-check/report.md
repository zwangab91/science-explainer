# Fact-check: The Transistor

Film: `<project files>/transistor/The Transistor.mp4` (3:53). Checked 2026-12-31 against the captions, frames taken from the film, the film's source code and saved calculation, my own recalculation, and the literature listed at the end.

## Verdict: needs one line and one picture corrected, plus one word

The physics of the switch is right, and the "hill" really is the calculated one. The line about "the newest" transistors is out of date, the AND scene leaves a patch empty that should be full of electrons, and "melt" should be "smelt".

## Real errors

**1. 3:06 to 3:12, "the newest ones" are no longer fins**

- **Said:** "In the newest ones, the silicon stands up like a fin, and the gate wraps around it for a firmer grip."
- **Why it is wrong:** Fins describe the chip just shown (Apple's A17 Pro, 2023), but not the newest chips. The newest use stacked flat ribbons of silicon with the gate on all sides ("gate-all-around" or "nanosheet"). TSMC began volume production of these at the end of 2025, Samsung put them in a phone processor (Exynos 2600) in mass production since December 2025, and Intel's 18A process uses them too.
- **Source:** IEEE Spectrum [1] contrasts the two designs directly: "Today's transistor, the FinFET, has a vertical fin of silicon at its heart. Nanosheet or gate-all-around transistors have a stack of narrow ribbons of silicon instead." Production dates: [2], [3], [4]. The A17 Pro is made in a FinFET process [5].
- **Fix:** change three words: **"In this chip, the silicon stands up like a fin..."** The rest of the line and the picture can stay. A caption such as "the newest chips, from 2025, wrap the gate all the way around" would complete it.
- **Weight:** moderate. It is a plain factual statement in the voice, and viewers who follow chips will notice.

**2. 2:02 to 2:14, the patch between the two hills is drawn empty**

- **Shown:** In the AND scene the blue patch between the hills has no electrons until the first hill sinks.
- **Why it is wrong:** That patch is the same phosphorus-rich silicon as the two lakes, and the film has just said such a patch has "plenty". The film's own calculation agrees: the patch sits at the same energy as the left lake (0.02 eV apart), which means it holds the same crowd of electrons, about 5 × 10¹⁹ per cubic centimetre. The electron animation starts with balls only in the two outer lakes.
- **Source:** the film's saved solution (`out/and0.npz`, `out/dev1.npz`) and the rule that doped silicon stays electrically neutral.
- **Fix:** start the animation with the middle patch as full as the lakes, and keep it filled. The logic does not change: with the second hill up, nothing gets through.
- **Weight:** minor. The AND lesson is still right, but the picture contradicts the film's own rule.

**3. 0:20, "Melt the silicon out of quartz"**

- **Said:** "Melt the silicon out of quartz."
- **Why it is wrong:** Melting quartz only gives liquid quartz, with the oxygen still attached. The oxygen has to be pulled off with carbon in a furnace at about 2,000 °C.
- **Source:** MicroChemicals [6]: quartz sand "is reduced in smelting reduction furnaces at approx. 2000°C with carbon to raw silicon".
- **Fix:** one word: **"Smelt the silicon out of quartz."**
- **Weight:** minor. Worth doing while line 1 is being re-recorded.

## What was checked and held up

| Time | Claim or picture | Result |
|---|---|---|
| 0:02 | Sand is mostly silicon and oxygen | Right for ordinary quartz sand |
| 0:22 | About one atom in a billion is anything else | Right for the refined silicon. The source gives purity up to 99.9999999%, and under 10¹⁴ impurities per cm³, which is 2 in a billion [6] |
| 0:28 | Four neighbours, two electrons in each bond, almost none free | Right. The crystal drawn is the true silicon arrangement. About 1 free electron per 5 trillion atoms |
| 0:38 to 0:55 | Phosphorus adds one electron, boron leaves a gap | Right, and the counts drawn around each atom are right |
| 1:05 to 1:13 | "The real shape, calculated from the physics" | Right. The saved solution gives a hill of 0.46 eV, and the picture is drawn from it |
| 1:15 | Electrons jitter, hardly any get over | Right. The jitter is drawn to the same scale as the hill (0.026 eV against 0.46 eV) |
| 1:20 | A battery keeps the right side lower | Right. Positive voltage lowers an electron's energy; 0.3 V is used |
| 1:32 to 1:40 | Positive plate pulls electrons, hill sinks | Right. The hill falls to under 0.01 eV. The orange streaks move up towards the plate, the correct direction for the pull on electrons |
| 1:52 to 1:57 | Flow 1 against 30,000,000 | Right for the example. The saved currents give 30.4 million. My separate textbook calculation gives 6 to 29 million, depending on how much the short length matters. The caption says "calculated for this example" |
| 2:15 to 2:20 | Two in a row is AND | Right. Both must be on |
| 2:21 to 2:27 | Side by side is OR | Right. The few balls on the "no" side are left over from when it was on |
| 2:30 to 2:42 | NOT | Right. The first transistor's output voltage drives the second gate, and the refilling current is captioned |
| 2:43 | Every calculation can be built from AND, OR, NOT | Right. This is a standard result of logic |
| 2:49 to 2:58 | Grain 0.5 mm wide covers more than 30 million | Right. 19 billion over 103.8 mm² is 183 million per mm², so about 36 million under a round grain. The grain is drawn at the right size against the chip |
| 3:00 | 19 billion transistors, A17 Pro, 2023; billions of switches a second | Right. The chip runs at up to 3.78 GHz [7] |
| 3:16 to 3:24 | 1959, Atalla and Kahng, Bell Labs, slow, not pursued | Right [8] |
| 3:24 to 3:33 | 13 sextillion by 2018; more than all beach sand; about 1,700 per grain | Right. 1.3 × 10²² [9] over 7.5 × 10¹⁸ [10] is 1,733. The zeros are counted correctly, and the film says "rough estimates" |

## Acceptable simplifications

- Height is energy, and the gate floats above the landscape. The caption says what height means.
- Each ball stands for many electrons, and the motion is slowed enormously. This is only in the notes. A short caption would help but is not needed.
- "Glass" and "a plate of metal": today's phone chips use a hafnium-based insulator, and the calculated example assumes a silicon gate. The idea is unchanged.
- "Nothing went through the glass": a few electrons do leak through very thin glass.
- The sand estimate covers beaches and deserts, so beaches alone hold fewer. This only strengthens the claim.
- NOT is shown in its older, one-transistor form. Today's chips use a second, opposite transistor to refill the plate.
- The fin, the 1959 device and the chip pattern are captioned as illustrations.

## Could not verify

- The original measurement of the A17 Pro's area (103.8 mm²). I found the figure in a news report [11] that does not say who measured it. The claim survives a 15% error.
- The report behind the 13 sextillion figure. The museum article [9] names the analyst, Jim Handy, but does not show the working.
- I did not rerun the film's full two-dimensional calculation. I read its saved results and compared them with an independent simpler calculation.

## Sources opened

1. IEEE Spectrum on TSMC's nanosheet transistors: https://spectrum.ieee.org/tsmc-n2
2. TSMC begins volume production, 4th quarter 2025: https://tomshardware.com/tech-industry/semiconductors/tsmc-begins-quietly-volume-production-of-2nm-class-chips-first-gaa-transistor-for-tsmc-claims-up-to-15-percent-improvement-at-iso-power
3. Samsung Exynos 2600 in mass production, December 2025: https://www.trendforce.com/news/2025/12/19/news-samsung-officially-unveils-exynos-2600-industry-first-2nm-gaa-ap-with-113-ai-performance-uplift/
4. Overview of TSMC, Samsung and Intel dates: https://en.wikipedia.org/wiki/2_nm
5. TechInsights report title, "Apple APL1V02 A17 Pro Processor TSMC 3 nm FinFET Process": https://www.techinsights.com/node/53863
6. MicroChemicals, from quartz sand to silicon: https://www.microchemicals.com/PRODUCTS/Wafer/Technical-Information/From-Quartz-Sand-to-Electronic-Grade-Si/
7. Apple A17 Pro: https://en.wikipedia.org/wiki/Apple_A17
8. Computer History Museum, 1959 device: https://www.computerhistory.org/siliconengine/metal-oxide-semiconductor-mos-transistor-demonstrated/
9. Computer History Museum, 13 sextillion (April 2018): https://computerhistory.org/blog/13-sextillion-counting-the-long-winding-road-to-the-most-frequently-manufactured-human-artifact-in-history/
10. NPR on grains of sand: https://www.npr.org/sections/krulwich/2012/09/17/161096233/which-is-greater-the-number-of-sand-grains-on-earth-or-stars-in-the-sky
11. A17 Pro area: https://www.tweaktown.com/news/100836/apple-a18-pro-soc-die-sizes-compared-bit-bigger-than-a17-built-on-tsmc-n3e-node/index.html
12. MIT course notes on barrier lowering and switching: https://www.ocw.mit.edu/courses/6-012-microelectronic-devices-and-circuits-fall-2009/d1575750e6746e5bccb23f27b5908322_MIT6_012F09_lec12_sub.pdf
