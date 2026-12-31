# Fact-check: GPS and Einstein

Film: `<project files>/gps-and-einstein/GPS and Einstein.mp4` (4:06). Checked 2026-12-31 against the captions, frames from the film, the film's own code, my own simulation of 32 real satellite orbits and the sources below.

## Verdict: needs a correction. The narration is right. Two pictures, back to back, show the opposite of what is being said.

## Real error 1: the clock speeds up when it should slow down
**About 2:53 to 3:00**

- **Said:** "When a satellite dips closer to Earth, its clock slows down. When it climbs away, its clock speeds up."
- **Shown:** the labels agree with the words, but the clock's hand does the reverse. Measured from the film's frames:

| Moment | Label on screen | Speed of the long hand |
|---|---|---|
| 2:54, far from Earth | | 70 to 80 degrees a second |
| 2:56.4, closest to Earth | "clock slows down" | about 350 degrees a second, the fastest in the scene |
| 3:00, far away again | "clock speeds up" | 60 to 70 degrees a second |

- **Why it is wrong:** closer to Earth the satellite moves faster and sits deeper in gravity. Both slow its clock [1, 2].
- **Cause:** a sign in `web/film.js`, scene `ecc`: `q.d.set(l*2.4+4.5*e*Math.sin(E)*1.0)`.
- **Fix:** `q.d.set(l*2.4-2.0*e*Math.sin(E))`. By my arithmetic the hand then turns at about 43 degrees a second near Earth and 170 far away. Keep the number below about 2.9, or the hand runs backwards near Earth.

## Real error 2: every plus and minus is swapped
**About 3:01 to 3:08**

- **Shown:** each satellite carries a number, with the caption "Billionths of a second each clock is ahead or behind. Computed from the real orbits."
- **Why it is wrong:** the sizes are right but every sign is reversed. Clocks marked ahead are behind, and the other way round. I recomputed them from the same orbit data for 3:03:

| Satellite | Film | Correct |
|---|---|---|
| 7 | +46 | -46 |
| 16 | -22 | +22 |
| 27 | -33 | +33 |
| 25 | +24 | -24 |
| 17 | -28 | +28 |
| 22 | -25 | +25 |
| 24 | +16 | -16 |
| 26 | +3 | -3 |

- **Reason:** a clock runs slow near its closest point, so just afterwards it has fallen behind. Adding up the clock rate step by step around one orbit gives 45.8 billionths behind a quarter of the way round, for an orbit 2 percent off a circle. The GPS specification uses a negative constant here, F = -4.4428e-10 [3].
- **Cause:** a sign in `web/util.js`, line 13: `wob:2*Math.sqrt(GM*a)/c0**2*e*Math.sin(E)*1e9`.
- **Fix:** put a minus in front (`wob:-2*...`). The gold and blue colours and the direction of the bars follow from it. `phys/sim.py`, function `fix()`, has the same sign and should be changed too, but the distances it gives (5.6 m on average) do not depend on it.

## What was checked and held up
| Time | Claim or picture | Result |
|---|---|---|
| 0:34 | 30 cm every billionth of a second | Correct. |
| 0:52 | A millionth of a second is 300 metres | Correct. |
| 1:05 | Speed costs 7 a day, height gains 46, net nearly 39 | Correct. I get -7.2, +45.8 and +38.6. |
| 1:25 | 1977 clock, switched on later, about 20 days | Correct [1, 2]. |
| 1:40 | Predicted 38.6, measured 38.2 | Correct. 446.5 and 442.5 parts in 10^12 [1]. |
| 1:50 | More than 11 km | Correct, 11.6 km. |
| 0:08, 1:57, 2:18 | The dot would not move 10 km | Correct. A shared error goes into the receiver's own clock; GPS World says the same [4]. |
| 2:30 | After a day the dot moves about a hand's width | Correct as an average. I get 12 cm at the film's moment, and 0.7 to 30 cm over the day. |
| 2:41 | Promises time to 30 billionths of a second | Correct, the 2020 standard [5]. An older standard said 40. |
| 2:45 | Broken in just over a minute | Correct, 67 seconds. |
| 3:08 | Five or six metres, sometimes more than ten | Correct. For New York I get 5.6 m on average, over 10 m about 4 percent of the time, 13.2 m at most. |
| 3:15 | Receivers correct each satellite | Correct: "must be made by the receiver" [1]. |
| 3:26 | Each clock set slightly slow before launch | Correct [2, 3]. |

## Acceptable simplifications
- The graph axis "days in orbit" really counts from when the clock was switched on.
- 2:30. "The width of your hand" varies through the day.
- The stretched orbit at 2:53 is hugely exaggerated, and the film says so.
- Ashby's articles say ignoring relativity would cause errors of more than 11 km in a day [2]. That is the error in each distance, not in the dot. My simulation and GPS World [4] both support the film.

## Could not verify
- 2:04, "The little crystal in a phone can drift that much in about a minute." This needs a clock wrong by about 0.6 parts in a million, which is normal for a phone's crystal from general knowledge. I found no source that states it for phones, and one course page gives a smaller figure for better receivers.

## Sources opened
1. Ashby, "Relativity in the Global Positioning System": https://pmc.ncbi.nlm.nih.gov/articles/PMC5253894 (same article with readable formulas: https://emis.dsd.sztaki.hu/journals/LRG/Articles/lrr-2003-1/articlese5.html)
2. Ashby, Physics Today, May 2002: https://courses.washington.edu/ega/more_papers/GPS_relativity.pdf
3. GPS interface specification IS-GPS-200 (2026 change notice): https://www.gps.gov/sites/default/files/2026-05/PCN_IS-200N-RFC544_20260507.pdf
4. GPS World, "GPS and relativity": https://www.gpsworld.com/inside-the-box-gps-and-relativity/
5. GPS.gov performance page: https://gps.gov/systems/gps/performance
