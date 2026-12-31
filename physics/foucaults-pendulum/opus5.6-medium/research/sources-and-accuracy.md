# Foucault's Pendulum: sources and accuracy

## What was calculated, not drawn
The swing was worked out from the equations of motion of a ball on a wire above a turning Earth (`phys.py`), without assuming the textbook answer. The turning it gives was then compared with the known rule, 15.04° an hour times the sine of the latitude.

| Pendulum | Turning per hour, calculated | Rule | One swing, there and back |
|---|---|---|---|
| Panthéon, 67 m wire, latitude 48.85° | 11.32° | 11.33° | 16.42 s |
| North Pole | 15.03° | 15.04° | 16.40 s |
| Equator | 0° | 0° | 16.45 s |
| South Pole 2001, 33 m wire | 15.04° | 15.04° | 11.52 s (11.5 s measured) |

The car picture was checked the same way. Driving once around a circle of latitude, the steering adds up to 0° on the equator, 271° at the latitude of Paris and 355° at latitude 80°. That is exactly the turning of the pendulum in one turn of the Earth. It is a real equivalence (parallel transport), not only a comparison.

## The numbers
| In the film | Exact | Where from |
|---|---|---|
| Paris moves at 1,100 km/h | 1,104 km/h | radius of the latitude circle times one turn in 23 h 56 min |
| wire 67 m, year 1851 | 67 m, ball 28 kg | [Sommeria 2017, Comptes Rendus Physique](https://doi.org/10.1016/j.crhy.2017.11.003) |
| one swing, 16 seconds | 16.4 s | calculated; [Linda Hall Library](https://www.lindahall.org/about/news/scientist-of-the-day/leon-foucault/) also gives 16 s |
| 2.7 mm further each time | 2.7 mm for a ball that swings 3 m to each side | calculated; Sommeria gives about 2.3 mm, which fits a 2.5 m swing |
| 11° after an hour | 11.3° | calculated |
| a full turn in Paris, almost 32 hours | 31 h 47 min | calculated |
| a full turn at the pole, 24 hours | 23 h 56 min | one turn of the Earth against the stars |
| South Pole 2001, 24 hours ± 50 minutes | as measured | [South Pole Station account](https://www.southpolestation.com/trivia/00s/southpolefoucault.html) |
| three quarters of a full turn | 271° of 360° | calculated |
| 11.3° an hour means 49° from the equator | 48.8° | calculated |

## History
- Foucault first tried a 2 m pendulum in his cellar, then an 11 m one at the Observatory, then the Panthéon at the end of March 1851. The film shows only the last.
- He held the ball aside with an organic thread and burned it, so that the release gave no sideways push: his own account, in [English translation](https://todayinsci.com/F/Foucault_Jean/FoucaultJean-Pendulum.htm). The candle is from [a later retelling](https://www.todayifoundout.com/index.php/2024/02/the-fascinating-story-of-one-of-the-most-elegant-and-powerful-experiments-in-the-history-of-science/).
- A pin under the ball cut a ridge of sand: [Linda Hall Library](https://www.lindahall.org/about/news/scientist-of-the-day/leon-foucault/). General check: [American Physical Society](https://aps.org/apsnews/2007/02/foucault-earth-rotates).
- Foucault himself noticed that twisting the wire does not turn the swing; the turntable scene shows his argument.
- The South Pole pendulum hung in a stairwell of the new station while it was being built.

## Simplifications
- The hall is a simplified model of the Panthéon, not a copy of it. The daylight in it is calculated. The visitors are figures.
- "Nothing pushes the ball out of its line" is the view from outside the turning Earth. Someone who counts the floor as standing still adds a sideways Coriolis force and gets the same answer.
- "The building is turning around the swing": in Paris it is the twisting part of the floor's motion that is shown. The floor is also carried along to the east. The car scene explains the difference.
- The ball's size is not known for certain (sources give 17 and 38 cm). 28 kg of lead fits 17 cm, and that is what is drawn. The film gives no size.
- While the voice says "The floor makes that turn. The ball doesn't", the camera keeps the swing's line level, so the floor and the ground are seen to turn, by 271° in one lap.
- The film calls the Panthéon "a church". It was built as one, but in the spring of 1851 it was officially a secular monument; it became a church again that December.
- Speeded-up views say so or show a clock. Where time runs fast, the ball is drawn as a blurred bar, like a long exposure.
- The hall clock in the building scene shows sun time in Paris at the end of March.
- The drawing of a day's tracks assumes that the swing keeps its full width. A free pendulum slows down over some hours, as the narration says. It shows one swing every 20 minutes, 73 of the roughly 5,300 swings in a day.
- The pendulums at the poles, the car and the floor on the globe are hugely enlarged ("not to scale"). The force arrows are not to scale either.
- The three small pendulums side by side swing much faster than they should compared with the hours shown.
- A real pendulum started from rest beside the floor misses the exact center by about 0.4 mm. The film does not show this.

## Credits
People: Microsoft Rocketbox (MIT licence). Earth pictures: the three-globe and three.js packages (NASA imagery). Fonts: Cormorant Garamond and Inter (Open Font License). Narration: Kokoro, a synthetic voice. Music and sounds were synthesized for this film.
