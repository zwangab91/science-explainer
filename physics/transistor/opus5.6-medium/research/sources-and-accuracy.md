# The Transistor: sources and accuracy

## What was calculated, not drawn
- **The hill.** `device.py` solves the standard semiconductor equations (Poisson's equation together with electron drift and diffusion) on a 2D cross-section of an n-channel silicon transistor at room temperature: gate length 100 nm, 2 nm of silicon dioxide, boron 3×10^18 per cm³ in the strip, 5×10^19 per cm³ donors on each side, battery voltage 0.3 V. The height on screen is the energy of an electron at the silicon surface.
- **How it switches.** Gate at 0 V: hill about 0.46 eV, against a typical heat energy of 0.026 eV. Gate at 0.65 V: the hill is almost gone. Calculated current goes from 1.3×10^-8 to 0.40 A per cm of width, a factor of 3×10^7. That is the "30,000,000" on screen; the narration says "millions of times". Below switch-on the current grows tenfold for every 80 mV or so, consistent with the textbook limit of 60 mV at room temperature.
- **AND** uses a second calculation with two gates in a row. **OR** uses two single-gate results side by side. **NOT** uses one transistor's falling output voltage as the gate voltage of the next.
- **The electrons** are particles with room-temperature heat motion, moving on the calculated landscape. Nobody chose which ones get across.

## Simplifications
- Each ball stands for many electrons. The motion is hugely slowed.
- Height is energy, not a physical hill. The gate is drawn above the landscape; in a real chip it lies flat on the silicon, about a nanometer or two away.
- The gate also gathers electrons into a layer at the surface a few nanometers thick. "The hill sinks" and "electrons are pulled to the surface" are two descriptions of the same thing.
- "Nothing went through the glass": true to a very good approximation for the calculated device. In very thin glass a few electrons do tunnel through; modern chips use a different, thicker insulator (hafnium-based) partly for that reason.
- NOT is shown in its simplest form, one transistor plus a small recharging current (captioned). Today's chips use a second, opposite type of transistor for the recharging.
- In the AND scene the strip between the two gates is doped like the lakes, so it holds electrons from the start and stays filled. The left lake is topped up from the battery while the hills fill.
- Beach sand is not used as is. Chips start from very pure quartz. A real elevator has more safety checks.
- "Smelt": quartz is heated with carbon to about 2,000 °C, and the carbon takes the oxygen away. Melting alone would leave quartz.
- The fin shape is that of the chip in the film (Apple A17 Pro, 2023). It is no longer the newest: chips such as those on TSMC's N2 process (volume production from late 2025) use thin sheets with the gate all the way around, as the caption says: [IEEE Spectrum](https://spectrum.ieee.org/tsmc-n2), [Wikipedia, 2 nm process](https://en.wikipedia.org/wiki/2_nm).
- The fin transistor, the 1959 device and the pattern on the chip are illustrations and are labeled so.
- In the crystal, silicon atoms and electrons are not to scale. Almost none are free: about 1 free electron for every 5 trillion atoms at room temperature (10^10 against 5×10^22 per cm³).

## Facts and where they come from
- Quartz to silicon, purity up to 99.9999999%: [MicroChemicals](https://www.microchemicals.com/PRODUCTS/Wafer/Technical-Information/From-Quartz-Sand-to-Electronic-Grade-Si/)
- Barrier lowered by the gate, exponential switching: [MIT 6.012, lecture 12](https://www.ocw.mit.edu/courses/6-012-microelectronic-devices-and-circuits-fall-2009/d1575750e6746e5bccb23f27b5908322_MIT6_012F09_lec12_sub.pdf)
- 1959, Atalla and Kahng at Bell Labs, "slow", not pursued: [Computer History Museum](https://www.computerhistory.org/siliconengine/metal-oxide-semiconductor-mos-transistor-demonstrated/). The first transistor of any kind was in 1947, also at Bell Labs; the film says "of this kind".
- 13 sextillion made by 2018 (estimate by analyst Jim Handy, 99.9% of them this kind): [Computer History Museum](https://computerhistory.org/blog/13-sextillion-counting-the-long-winding-road-to-the-most-frequently-manufactured-human-artifact-in-history/)
- 7.5×10^18 grains of beach sand (University of Hawaii, very rough; NPR describes it as covering beaches and deserts, so beaches alone would be fewer): [NPR](https://www.npr.org/sections/krulwich/2012/09/17/161096233/which-is-greater-the-number-of-sand-grains-on-earth-or-stars-in-the-sky). 1.3×10^22 / 7.5×10^18 is about 1,700. A deliberately generous estimate of our own (300,000 km of beach, 30 m wide, 5 m deep, 10^10 grains per m³) gives about 4.5×10^20, and transistors still win by about 30 to 1.
- 19 billion transistors in the Apple A17 Pro: [Wikipedia, citing AnandTech and TechCrunch](https://en.wikipedia.org/wiki/Apple_A17). Chip area 103.8 mm²: [TweakTown, citing High Yield](https://www.tweaktown.com/news/100836/apple-a18-pro-soc-die-sizes-compared-bit-bigger-than-a17-built-on-tsmc-n3e-node/index.html). That averages 183 million per mm². A grain 0.5 mm wide covers about 0.2 mm², so about 36 million.

## Corrected after the independent fact-check (31 December 2026)
- 0:20 "Melt" is now "Smelt".
- 2:02 to 2:21: the strip between the two hills is now filled with electrons from the start. Caption added that each ball stands for many electrons, slowed down.
- 3:06: "In the newest ones" is now "In this chip", with a caption on the newest chips.
