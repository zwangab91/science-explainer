# "Chaos": sources and accuracy

## What is calculated, not drawn
- **Double pendulum.** Two uniform steel arms, 30 cm and 60 g each, with a 250 g weight at the elbow and at the tip. Full Lagrangian equations, no friction, 4th-order Runge-Kutta in extended precision (energy kept to about 1 part in 10^12). Released from rest with both arms 120° from hanging straight down.
- **"They part"** means the tips are 10 cm apart. From this release the times are 3.97 s (start gap 0.07 mm, a hair), 7.29 s (70 nm, a small virus), 11.0 s (0.1 nm, an atom), and 14.2 s (1.7 fm, a proton's width). The last figure was checked with four step sizes: the two finest agree on 14.175 s. The voice says "about fourteen".
- **"Ten times better, about one more second."** Mean over 60 nearby releases: 0.93 s per factor of ten (range 0.6 to 1.4 s).
- **Same start, same motion.** The two runs in that scene are computed separately and checked to be identical.
- **Ordinary pendulum.** A rigid 60 cm pendulum, 26° swing. The hair of 0.07 mm grows to about 0.13 mm in ten swings. The graph shows the largest gap so far.
- **The crowd.** 1,000 double pendulums released within 1 mm. The orange outline is their average between 21 and 62 s.
- **Eclipse of 16 July 2186.** Shadow path computed from Sun and Moon positions; checked against the 21 August 2017 eclipse to 0.01°. Greatest eclipse 7.4° N near 47° W, 7 min 29 s (Espenak). The east-west position depends on the Earth's slowing spin, so it is uncertain by roughly a degree. The orange ring only marks the spot.
- **Twin Earths.** NeuralGCM (Google Research; Kochkov et al., Nature 2024), 2.8° version, started from the ERA5 weather record of 1 January 2026, 00 UTC. The twin starts from the same data plus a smooth random temperature error (typical size 0.3 °C, largest 1.1 °C, patches of roughly 1,000 to 4,000 km). Difference in 500 hPa height over the northern middle latitudes, compared with two unrelated days: 4% on day 5, 32% on day 12, 74% on day 19. Around day 19.5 the air at the 850 hPa level (about 1.5 km up) above New York is −15 °C in one run and +4 °C in the other. These numbers are one example, not a forecast skill score, and the sea temperature is held at its starting value. Gaps grew tenfold in 8 to 9 days in this coarse model. The planet scene says "about 5 days" for weather because Zhang et al. (2019) found, with much finer models, that a tenfold better start buys up to about 5 more days.

## Simplifications to know about
- The pendulums are frictionless. Real ones slow down, but part in the same way.
- The Lorenz curves and the printed table are recalculated with his simpler three-variable equations of 1963, as the caption says. His 1961 run used a twelve-variable weather model.
- The fifty small worlds are an illustration, not output from a forecast. Real centres also correct such raw counts before they publish a chance of rain.
- A coarse model like this one makes very tiny errors grow too slowly. We tested a thousandth of a degree over one patch of the Amazon: after ten days the twins still agreed. Finer models and theory give much faster growth from small scales (Selz & Craig 2023; Zhang et al. 2019). That is why the film changes the start by a realistic measuring error instead.
- "Two of the best weather maps disagree by about that much": we compared the ECMWF operational analysis with ERA5 on four dates in 2022. Typical temperature difference: 0.7 °C at about 1.5 km height, 0.3 °C at about 5.5 km.
- The two-week wall is an estimate for day-to-day weather at middle latitudes, not a law. Thunderstorms are lost within hours, while slow patterns such as El Niño can be followed for months, as averages.

## Sources
- Lorenz, "Deterministic nonperiodic flow", J. Atmos. Sci. 20, 130 (1963); "The predictability of a flow which possesses many scales of motion", Tellus 21, 289 (1969).
- The 1961 rounding (0.506127 to 0.506) and the coffee: MIT Technology Review, "When the Butterfly Effect Took Flight" (2011); Motter & Campbell, "Chaos at fifty", Physics Today 66(5), 27 (2013), https://arxiv.org/abs/1306.5777
- Zhang et al., "What is the predictability limit of midlatitude weather?", J. Atmos. Sci. 76, 1077 (2019): about 10 days today, up to 5 more with ten times smaller starting errors, a limit of about two weeks.
- Vonich & Hakim (2025), https://arxiv.org/abs/2504.20238 : with starting conditions tuned after the fact, an AI model kept some skill beyond 30 days. This is the "further out" hint.
- ECMWF fact sheet on ensemble forecasting (51 forecasts: 1 control and 50 nudged).
- Laskar, "Is the Solar System stable?", https://arxiv.org/abs/1209.5996 : errors in the inner planets grow about tenfold every 10 million years.
- Selz & Craig, Geophys. Res. Lett. 50(20) (2023), on AI weather models and the butterfly effect.
- Data and textures: ERA5 (Copernicus Climate Change Service / ECMWF, via Google's ARCO-ERA5), WeatherBench 2, NASA Blue Marble (via three-globe). NeuralGCM weights are CC BY-SA 4.0. The film contains modified Copernicus Climate Change Service information.
