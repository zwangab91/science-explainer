# Twin paradox video: science notes

31 December 2026

Ada ages 6 years while Ben ages 10. That follows from special relativity alone, and two independent routes (path length and counted light signals) give the same answer. Every number in the film was recomputed from the equations below.

## The film, part by part

The Twin Paradox runs 11:44 and explains everything in one film. These notes also hold the longer arithmetic that the film leaves out: Map 2, the steps to 3.2, and the 1⅓ and 12 years. An earlier companion film, The Numbers (15:38), shows that arithmetic.

| Starts at | Part | The idea |
| --- | --- | --- |
| 0:04 | The twins, the trip, two questions | Ten birthdays and six, and why it isn’t the other way round |
| 0:57 | Two facts | Coasting can’t be felt, and light has one speed for everyone |
| 1:15 | The light clock | A slant is longer than a straight line, so ticks take longer: five against three |
| 3:04 | The ball and the light | Any other clock slows by the same amount |
| 4:12 | Ten and six | The ages, and the distance that shrinks for Ada |
| 5:00 | Both are right, then counting birthdays | While they coast apart, each finds the other’s clock slow. The flashes received are ten and six |
| 6:43 | The turn, two roads, CERN’s muons | Turning isn’t relative. The straight path takes the most time |
| 7:59 | Ada’s side and the word “now” | Two clocks and one flash give 1.8 before the turn and 8.2 after it |
| 10:58 | What she sees, and what to tell a friend | One birthday seen on the way out, nine on the way home |

## The trip

Ada flies D = 4 light-years at v = 0.8c, turns, and returns at the same speed. Units: years and light-years, so c = 1.

```latex
\gamma=\frac{1}{\sqrt{1-0.8^2}}=\frac{5}{3},\qquad T_{Ben}=\frac{2D}{v}=10,\qquad \tau_{Ada}=\int\sqrt{1-v^2}\,dt=10\times 0.6=6
```

## Why a moving clock ticks slower

A light clock with mirrors a distance h apart ticks in time h/c at rest. When it moves sideways, light covers a slant, so in Earth’s frame:

```latex
(c\,\Delta t)^2=h^2+(v\,\Delta t)^2\;\Rightarrow\;\Delta t=\gamma\,\frac{h}{c}
```

At 0.8c this is a 3-4-5 triangle: 3 years for Ada, 4 light-years travelled, 5 years for Ben. The film draws the slant at that exact angle and shortens the moving ship to 60% of its length.

**Why the times fit Pythagoras.** The triangle is made of distances, not times. The film counts them in steps of five, four and three. In light-years, imagine a light clock 3 light-years tall, so that its flash crosses exactly once on the way out.

- **Slanted side:** the flash’s path for Ben, 5 light-years in his 5 years.
- **Bottom:** the ship’s path for Ben, 0.8 × 5 = 4 light-years.
- **Upright side:** the distance between the mirrors, √(5² − 4²) = 3 light-years.

On the ship the mirrors stand still, so the same flash goes straight up that 3 light-years. Light has the same speed for Ada, so the trip takes her 3 years.

The height is the same for both twins. If motion shortened lengths across its direction, two equal upright poles flying past each other would each have to be the shorter one as they passed, which is impossible.

A real clock is small and ticks many times. Each tick makes a triangle with the same 3-4-5 shape, so the totals keep the same ratio.

**Why a ball clock slows too.** This is Feynman’s argument ([Lectures on Physics, vol. I, section 16-3, Fig. 16-1](https://www.feynmanlectures.caltech.edu/I_16.html)). A ball bounces in the light clock at half the speed of light. On the ship, light makes two round trips while the ball makes one, and they are back together at one spot. A meeting at one place and moment happens in every frame, so it happens for Ben too. Each light trip takes 5/3 as long for him, so the ball’s trip does as well. The height is the same for both twins, so the ball’s up-and-down speed for Ben is 60% of what Ada measures. The Lorentz transformation gives the same result: t = γt′ at x′ = 0, and y = y′.

## Counting the flashes

Each twin sends one flash per birthday. The received rate is the relativistic Doppler factor:

```latex
k=\sqrt{\frac{1-v}{1+v}}=\frac13\ \text{(apart)},\qquad \frac1k=3\ \text{(together)}
```

| Flashes | Arrival times, by the receiver’s own clock (years) | Total |
| --- | --- | --- |
| Ben’s, received by Ada | 3, 3⅓, 3⅔, 4, 4⅓, 4⅔, 5, 5⅓, 5⅔, 6 | 10 |
| Ada’s, received by Ben | 3, 6, 9, 9⅓, 9⅔, 10 | 6 |

The animation’s own arrival times match these to four decimal places, and every flash on the map travels at exactly light speed.

The two effects are different. Each twin *measures* the other’s clock at 60% while they coast apart. Each *receives* flashes at one third of the normal rate, because the light also has a growing distance to cover.

## What breaks the symmetry

Ben stays in one inertial frame. Ada does not: she switches frames at the turn. Her worldline is bent, and in flat spacetime the straight worldline between two events has the longest proper time.

The film says the turn bent her path and did not disturb her clock. CERN’s muons support that. They circulate under enormous acceleration, yet their lifetime matches the prediction from speed alone. How much weight to give acceleration in the explanation is still argued over ([Gamboa and co-authors, 2018](https://arxiv.org/pdf/1807.02148v1)), but the predicted ages are not in dispute.

## Why the map cannot simply be redrawn around Ada

No inertial frame makes Ada’s whole path straight, because she uses two of them. A Lorentz transformation of the same three events (departure, turn, reunion) gives this:

| Frame | Ada’s speed, out then home | Ada’s age | Ben’s speed | Ben’s age |
| --- | --- | --- | --- | --- |
| Earth | 0.8c, then 0.8c back | 6 | 0 | 10 |
| Ada’s outbound | 0, then 0.976c | 6 | 0.8c throughout | 10 |
| Ada’s homebound | 0.976c, then 0 | 6 | 0.8c throughout | 10 |

Ben’s path is straight in every row and Ada’s always has a corner. The flash counts are arrivals, so every frame agrees on them too. The Numbers draws the map that coasts with Ada’s outbound motion and never turns (Map 2 in these notes), with this exact transformation.

Drawing Ada as one straight line means gluing her two frames together at the turn. They disagree about what Ben is doing at that moment: 1.8 years into the trip in one, 8.2 in the other. The film calls these Ada’s map going out and Ada’s map coming home (together, Map 3 in these notes), and it shows the 6.4 years between the two values. Leaving them out would give only 1.8 + 1.8 = 3.6 years for Ben, which is the usual mistake.

A single accelerating coordinate system can also keep Ada at the center. In those coordinates a straight-looking line is no longer the one with the most time, and most of Ben’s aging is assigned to her turn.

## The three maps, number by number

Every age in the film follows from two facts: Ada flies 4 light-years at 0.8c, and a clock moving at 0.8c runs at 60%. Speeds are in units of c, distances in light-years, times in years.

| Number | Where it comes from |
| --- | --- |
| 5 | Ben’s years while Ada flies out: 4 ÷ 0.8 |
| 3 | Ada’s years on the way out: √(5² − 4²), the side left over in the light-clock triangle |
| 60% | 3 ÷ 5, the same as √(1 − 0.8²) |
| 10 and 6 | On Ben’s map, two equal legs: 5 + 5 for Ben, 3 + 3 for Ada. Maps 2 and 3 reach the same totals on their own. |
| 1.8 | Ben’s years when Ada turns, on the map that moves with her: 3 × 0.6 |
| 8.2 | Ben’s years just after the turn, on her homebound map: 5 + 0.8 × 4, worked out below without using the final 10 |

Ada can work out both “now” values at the turn itself, before she knows how the trip ends. On Ben’s map the turn happens at year 5, 4 light-years away. A line of equal time for a traveller at speed v is tilted by v, so it meets Ben at:

```latex
t_{Ben}=5\mp 0.8\times 4=1.8\ \text{(outbound)},\quad 8.2\ \text{(homebound)}
```

**Why “now” is off by 0.8 × 4.** The film puts one clock with Ben and one at the star, 4 light-years apart on Ben’s map, and starts both with a flash from halfway. On Ben’s map the flash goes off 2 years before Ada leaves, both clocks start at 0 as she leaves, and both read 5 when she arrives. On Ada’s outbound map both clocks move at 0.8c, 4 × 0.6 = 2.4 light-years apart, so the flash starts 1.2 light-years from each. That is only the starting distance: the clocks move while the light travels, so the light itself covers 0.67 light-years to the star’s clock and 6 light-years to Ben’s.

- The star’s clock runs into the light and starts after 1.2 ÷ (1 + 0.8) = 0.67 years.
- Ben’s clock runs away from the light and starts after 1.2 ÷ (1 − 0.8) = 6 years.
- In the 5.33 years between, the star’s clock ticks at 60% and reaches 5.33 × 0.6 = 3.2. That equals speed × distance on Ben’s map, 0.8 × 4, and the two always agree: for speed v and distance D the head start works out to exactly v × D.

The gap then stays at 3.2. When Ada reaches the star, the clock there reads 5. She is right beside it, so every map agrees on that reading. Ben’s clock is 3.2 behind it on her outbound map. On her homebound map both clocks move the other way, so Ben’s is the one that runs into the flash and starts early, and it is 3.2 ahead. The flash goes off 2 years before the goodbye on Ben’s map and 6 years before it on her outbound map. Both are right, because each map keeps its own time.

**Why Ada’s 3 years look the same from her side.** On her outbound map she stands still and the star comes to her at 0.8c. It arrives when her clock reads 3, which every map agrees on because the star and her clock are side by side. So the star has come only 3 × 0.8 = 2.4 light-years, and the whole distance has shrunk to 2.4 ÷ 4 = 60%. Ben is the one moving on this map, so his clock is the slow one: 3 × 0.6 = 1.8. Before the turn the two maps treat the twins alike.

**Map 2 keeps coasting.** When Ada turns, Ben is 0.8 × 3 = 2.4 light-years away on this map and still leaving at 0.8c. Adding velocities gives Ada’s new speed, and the gap gives the length of the chase:

```latex
w=\frac{0.8+0.8}{1+0.8^2}=0.9756,\qquad \Delta t=\frac{2.4}{w-0.8}=13.67
```

During the chase Ben’s clock runs at 0.6 and Ada’s at √(1 − w²) = 0.2195. Ben ages 13.67 × 0.6 = 8.2 and Ada ages 13.67 × 0.2195 = 3. The totals are again 1.8 + 8.2 = 10 and 3 + 3 = 6.

Her speed has to be 0.9756 here and not 0.976, because the difference from 0.8 is small: 2.4 ÷ 0.1756 = 13.67, while the rounded speed would give 13.6. The companion film, The Numbers, borrows Einstein’s rule for combining speeds and says so. It then tests the rule: light still comes out at speed 1, and the ages come out as 10 and 6 again. The rule is explained in the [Physics FAQ](https://www.desy.de/user/projects/Physics/Relativity/SR/velocity.html).

**Map 3 turns with Ada.** The jump at the turn is 2 × 0.8 × 4 = 6.4 years, from 1.8 to 8.2. On the way home Ben is moving on her map again, so he ages 3 × 0.6 = 1.8 more. The sum is 1.8 + 6.4 + 1.8 = 10, which is a result and not an assumption, and it agrees with Ben’s map. The jump is a change in which moment on Earth her map calls “now”. Nothing happens to Ben, and she does not see it happen: at the turn, the light reaching her left Earth in Ben’s year 1. If the turn takes time, the “now” line sweeps through those years smoothly.

**What she sees is a third number.** At the turn, the newest light from Earth shows Ben at age 1. It left at year 1 and took 4 years to cross 4 light-years. Both maps start from that same picture and add the time Ben has aged since:

- Both maps put Ben 2.4 light-years away at the turn. On her outbound map he moves away from his own light, so the gap grows by 1 + 0.8 = 1.8 each year. The light travelled for 2.4 ÷ 1.8 = 1.33 years, and Ben aged 1.33 × 0.6 = 0.8. So “now” he is 1.8.
- On her homebound map he follows his own light, so the gap grows by only 1 − 0.8 = 0.2 each year. The light travelled for 2.4 ÷ 0.2 = 12 years, and Ben aged 12 × 0.6 = 7.2. So “now” he is 8.2.

A gap that grows by 1.8 light-years a year does not break the light-speed limit. Ben moves at 0.8 and his light at 1, in opposite directions, and neither passes light. Ada’s own clock counts only 12 × 0.2195 = 2.6 of the twelve years, because on her homebound map she was moving at 0.9756c before the turn.

**How the faces age in the film.** Ages are years since the goodbye. The rates apply within each part of the trip.

| Portrait | Out | At the turn | Home |
| --- | --- | --- | --- |
| Ben, on Ada’s map (Map 3) | 0 to 1.8 | jumps to 8.2 | 8.2 to 10 |
| Ben, in Ada’s telescope | 0 to 1 | stays at 1 | 1 to 10 |
| Ben, on Map 2 | 0 to 1.8 | no change | 1.8 to 10, at 60% |
| Ada, on Map 2 | 0 to 3 | no change | 3 to 6, at 22% |
| Ben and Ada, on Ben’s map | Ben 0 to 5, Ada 0 to 3 | no change | Ben 5 to 10, Ada 3 to 6 |

In Ben’s telescope, Ada goes from 0 to 3 over his first 9 years, then from 3 to 6 in his last year.

## Evidence

The film shows the CERN muons. The airliner clocks are a second test, not shown.

| Experiment | Measured | Predicted | Source |
| --- | --- | --- | --- |
| Airliner clocks 1971, eastward | lost 59 ± 10 ns | lost 40 ± 23 ns | [Hafele and Keating, summarized by HyperPhysics](https://hyperphysics.gsu.edu/hbase/Relativ/airtim.html) |
| Airliner clocks 1971, westward | gained 273 ± 7 ns | gained 275 ± 21 ns | same |
| CERN muons, γ = 29.327 | 64.4 µs in the ring, 2.2 µs at rest | agrees to 0.1% | [arXiv:1508.02339](https://arxiv.org/pdf/1508.02339) |

The airliner numbers combine speed and gravity, and they are relative to clocks on the rotating Earth. That is how the westward clocks could gain time.

## Idealizations

| In the film | In reality |
| --- | --- |
| Ada already at full speed when she and Ben part | A real ship would need time to speed up. Before the goodbye, the film shows only Ada’s place on her outbound map, in faded color. |
| Near-instant turn | A one-day turn takes about 780 g and gives 10.001 and 6.001 years. A 30-day turn takes about 26 g and gives 10.04 and 6.05 years. |
| Constant 80% of light speed | A gentle 1 g trip to the same star and back, speeding up and braking throughout, gives 11.2 years for Ben and 6.9 for Ada. Ada is still younger. |
| Earth treated as inertial, gravity ignored | Earth’s motion and gravity shift the result by a tiny fraction of a year. |
| Normal-colored Earth in Ada’s window | Light would arrive at one third of its frequency, so visible light would have left Earth as ultraviolet. Earth would look far dimmer. The film labels this shot an illustration. |
| Sizes, distances and faces | Not to scale. Beards and hair show the aging more strongly than real faces would. The telescope views also leave out the change in color and brightness. The film notes the color change and the faster-aging faces. |

## Sources

- [Einstein 1905, English translation](https://theory.tifr.res.in/~amol/ed18/lecnotes/On_the_Electrodynamics_of_Moving_Bodies.html): section 4 predicts that a clock carried around a closed curve returns behind; section 7 gives the Doppler formula.
- [HyperPhysics on Hafele and Keating](https://hyperphysics.gsu.edu/hbase/Relativ/airtim.html): predictions, measurements and uncertainties, from Science 177, 166 (1972).
- [arXiv:1508.02339](https://arxiv.org/pdf/1508.02339): the CERN muon figures. The original papers are Bailey et al., Nature 268, 301 (1977), and Nuclear Physics B 150, 1 (1979).
- [Botermann et al. 2014](https://arxiv.org/pdf/1409.7951): time dilation holds to about 2 parts in a billion for lithium ions at 33.8% of light speed. Not shown in the film.
- [Feynman, Lectures on Physics, vol. I, chapters 15 and 16](https://www.feynmanlectures.caltech.edu/I_16.html): the light clock (15-4), two clocks started by one flash from the middle (15-6), the twins (16-2), and the particle bouncing inside the light clock (16-3, Fig. 16-1).

The original Science and Nature papers were not accessible to me, so those numbers come from the linked secondary sources.
