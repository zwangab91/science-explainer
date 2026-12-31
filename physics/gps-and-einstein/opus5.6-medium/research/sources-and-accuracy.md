# GPS and Einstein: sources and accuracy

## Main finding
The popular claim says that without relativity your phone would drift about 10 km a day. The clock error behind it is real, but the drift is not. An ordinary receiver solves for its own clock error along with its position, so an error shared by every satellite goes into the time, not the place.

## Numbers derived for the film (`phys/sim.py`, output in `phys/results.txt`)
| On screen | Computed | How |
|---|---|---|
| Speed effect, −7.2 µs a day | −7.21 | v²/2c² at 3.874 km/s |
| Gravity effect, +45.8 µs a day | +45.79 | Potential difference between the orbit and sea level. Earth's spin is included in this figure |
| Net, +38.6 µs a day | +38.57 | Sum. This gives a factory setting of 10.229 999 995 43 MHz, which matches the GPS specification |
| 11.6 km | 11.56 km | 38.57 µs × speed of light |
| 12 cm after one day | 12 cm sideways, 21 cm in height | Full position fix with 32 real orbits, phone in New York, shared error left in |
| Five or six meters, sometimes more than ten | average 5.6 m, maximum 13.3 m (sideways) | Same fix over 24 hours, leaving out only the orbit-shape correction. Height errors reach 32 m |
| Just over a minute | 67 s | 30 ns divided by 38.57 µs a day |

If the phone did trust its own clock, the same simulation puts it about 16 km away, mostly in height. The famous claim is true only for a receiver that does not solve for time.

The orbits are the GPS almanac for week 2413 (April 2026), from the FAA archive. All 256 orbit numbers used (8 for each of 32 satellites) were compared by script with the original file and match exactly.

The 12 cm figure is for one moment. At other times of day the same one-day clock error moves the dot between about 2 and 30 cm, 13 cm on average.

## Which way a stretched orbit moves the clock
Near Earth a satellite moves faster and sits deeper in gravity, and both slow its clock. Conserving energy, the clock rate differs from its average by −(2GM/c²)(1/r − 1/a). Added up along the orbit this is −(2√(GMa)/c²)·e·sin E, so the clock is behind just after its closest point. This matches the negative constant F in the GPS specification. The simulation checks the sign by adding up the clock rate step by step.

The first cut of the film (31 December 2026) had this sign reversed in the pictures from 2:53 to 3:22: the clock hand, the plus and minus labels, and the direction of the dot's track. The narration and all distances were right. This cut corrects it.

## Sources
- Neil Ashby, "Relativity in the Global Positioning System," Living Reviews in Relativity 6, 1 (2003): the rate offset, the orbit-shape correction made by the receiver, constancy of light speed as the basis of GPS, and the NTS-2 test. https://link.springer.com/article/10.12942/lrr-2003-1
- "Inside the box: GPS and relativity," GPS World: a shared clock error is lumped into the receiver clock and "the position estimate would be unaffected." https://www.gpsworld.com/inside-the-box-gps-and-relativity/
- GPS interface specification IS-GPS-200: clock setting and the formula Δt = F·e·√A·sin E. https://www.gps.gov/sites/default/files/2026-01/PCN_IS-200N-RFC544_20251006_PubRev_20250930%20-%20NAVSTAR%20GPS%20Space%20SegmentNavigation%20User%20Segment%20Interfaces_0.pdf
- GPS performance standard, time within 30 ns, 95% of the time. https://gps.gov/systems/gps/performance
- FAA almanac archive. https://www.nstb.tc.faa.gov/api/archive/ALMANACS/ACY2413_2.TXT
- NTS-2 history and the on/off switch: American Institute of Physics, summary of David Kaiser's work on GPS and general relativity. https://www.aip.org/history/kaiser-gps-gr

## The 1977 test
Ashby gives 446.5 predicted and 442.5 measured, in parts per trillion. That is 38.6 and 38.2 µs a day, agreeing to about 1%. A 1978 conference paper by the satellite team gives slightly different figures (445.0 predicted, 443.1 measured), also within 1%.

## Simplifications
- The 1977 console is a reconstruction. The graph shows a steady rise at the measured average, not daily readings.
- "Rings" are exact circles of equal distance on a round Earth. The real calculation uses three dimensions.
- Clock hands, the stretched orbit and the satellite's speed in the light scene are hugely exaggerated, and labelled so where numbers could mislead.
- The street is invented. The dot's track on it is computed.
- "A phone's crystal can drift that much in about a minute" assumes an error of about 0.6 parts per million.
- In practice, ground stations measure and update the satellite clocks, so a missing correction would have been noticed and steered out. The film describes what happens if it is left alone.
