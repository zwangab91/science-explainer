# Twin paradox video: science notes

31 December 2026

Ada ages 6 years while Ben ages 10. That follows from special relativity
alone, and two independent routes (path length and counted light
signals) give the same answer. Every number in the film was recomputed
from the equations below.

## The trip

Ada flies D = 4 light-years at v = 0.8c, turns, and returns at the same
speed. Units: years and light-years, so c = 1.

$$\gamma = \frac{1}{\sqrt{1 - {0.8}^{2}}} = \frac{5}{3},\text{\quad\quad}T_{Ben} = \frac{2D}{v} = 10,\text{\quad\quad}\tau_{Ada} = \int_{}^{}\sqrt{1 - v^{2}}\text{ }dt = 10 \times 0.6 = 6$$

## Why a moving clock ticks slower

A light clock with mirrors a distance h apart ticks in time h/c at rest.
When it moves sideways, light covers a slant, so in Earth’s frame:

$$\left( c\text{ }\Delta t \right)^{2} = h^{2} + \left( v\text{ }\Delta t \right)^{2}\text{\;} \Rightarrow \text{\;}\Delta t = \gamma\text{ }\frac{h}{c}$$

At 0.8c this is a 3-4-5 triangle: 3 years for Ada, 4 light-years
travelled, 5 years for Ben. The film draws the slant at that exact angle
and shortens the moving ship to 60% of its length.

## Counting the flashes

Each twin sends one flash per birthday. The received rate is the
relativistic Doppler factor:

$$k = \sqrt{\frac{1 - v}{1 + v}} = \frac{1}{3}\text{~}\text{(apart)},\text{\quad\quad}\frac{1}{k} = 3\text{~}\text{(together)}$$

| Flashes                | Arrival times, by the receiver’s own clock (years) | Total |
|------------------------|----------------------------------------------------|-------|
| Ben’s, received by Ada | 3, 3⅓, 3⅔, 4, 4⅓, 4⅔, 5, 5⅓, 5⅔, 6                 | 10    |
| Ada’s, received by Ben | 3, 6, 9, 9⅓, 9⅔, 10                                | 6     |

The animation’s own arrival times match these to four decimal places,
and every flash on the map travels at exactly light speed.

The two effects are different. Each twin *measures* the other’s clock at
60% while they coast apart. Each *receives* flashes at one third of the
normal rate, because the light also has a growing distance to cover.

## What breaks the symmetry

Ben stays in one inertial frame. Ada does not: she switches frames at
the turn. Her worldline is bent, and in flat spacetime the straight
worldline between two events has the longest proper time.

The film says the turn bent her path and did not disturb her clock.
CERN’s muons support that. They circulate under enormous acceleration,
yet their lifetime matches the prediction from speed alone. How much
weight to give acceleration in the explanation is still argued over
([Gamboa and co-authors, 2018](https://arxiv.org/pdf/1807.02148v1)), but
the predicted ages are not in dispute.

## Why the map cannot simply be redrawn around Ada

No inertial frame makes Ada’s whole path straight, because she uses two
of them. A Lorentz transformation of the same three events (departure,
turn, reunion) gives this:

| Frame           | Ada’s speed, out then home | Ada’s age | Ben’s speed     | Ben’s age |
|-----------------|----------------------------|-----------|-----------------|-----------|
| Earth           | 0.8c, then 0.8c back       | 6         | 0               | 10        |
| Ada’s outbound  | 0, then 0.976c             | 6         | 0.8c throughout | 10        |
| Ada’s homebound | 0.976c, then 0             | 6         | 0.8c throughout | 10        |

Ben’s path is straight in every row and Ada’s always has a corner. The
flash counts are arrivals, so every frame agrees on them too. The film
morphs the map with this exact transformation.

Drawing Ada as one straight line means gluing her two frames together at
the turn. They disagree about what Ben is doing at that moment: 1.8
years into the trip in one, 8.2 in the other. The seam skips 6.4 years.
Counting only what the halves show gives 1.8 + 1.8 = 3.6 years, and
adding the skipped 6.4 restores 10.

A single accelerating coordinate system can also keep Ada at the center.
In those coordinates a straight-looking line is no longer the one with
the most time, and most of Ben’s aging is assigned to her turn.

## Evidence shown in the film

| Experiment                     | Measured                            | Predicted          | Source                                                                                                   |
|--------------------------------|-------------------------------------|--------------------|----------------------------------------------------------------------------------------------------------|
| Airliner clocks 1971, eastward | lost 59 ± 10 ns                     | lost 40 ± 23 ns    | [Hafele and Keating, summarized by HyperPhysics](https://hyperphysics.gsu.edu/hbase/Relativ/airtim.html) |
| Airliner clocks 1971, westward | gained 273 ± 7 ns                   | gained 275 ± 21 ns | same                                                                                                     |
| CERN muons, γ = 29.327         | 64.4 µs in the ring, 2.2 µs at rest | agrees to 0.1%     | [arXiv:1508.02339](https://arxiv.org/pdf/1508.02339)                                                     |

The airliner numbers combine speed and gravity, and they are relative to
clocks on the rotating Earth. That is how the westward clocks could gain
time.

## Idealizations

| In the film                                | In reality                                                                                                                                                                       |
|--------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Near-instant turn                          | A one-day turn takes about 780 g and gives 10.001 and 6.001 years. A 30-day turn takes about 26 g and gives 10.04 and 6.05 years.                                                |
| Constant 80% of light speed                | A gentle 1 g trip to the same star and back, speeding up and braking throughout, gives 11.2 years for Ben and 6.9 for Ada. Ada is still younger.                                 |
| Earth treated as inertial, gravity ignored | Earth’s motion and gravity shift the result by a tiny fraction of a year.                                                                                                        |
| Normal-colored Earth in Ada’s window       | Light would arrive at one third of its frequency, so visible light would have left Earth as ultraviolet. Earth would look far dimmer. The film labels this shot an illustration. |
| Sizes, distances, muon speed               | Not to scale. The film says so.                                                                                                                                                  |

## Sources

- [Einstein 1905, English
  translation](https://theory.tifr.res.in/~amol/ed18/lecnotes/On_the_Electrodynamics_of_Moving_Bodies.html):
  section 4 predicts that a clock carried around a closed curve returns
  behind; section 7 gives the Doppler formula.

- [HyperPhysics on Hafele and
  Keating](https://hyperphysics.gsu.edu/hbase/Relativ/airtim.html):
  predictions, measurements and uncertainties, from Science 177, 166
  (1972).

- [arXiv:1508.02339](https://arxiv.org/pdf/1508.02339): the CERN muon
  figures. The original papers are Bailey et al., Nature 268, 301
  (1977), and Nuclear Physics B 150, 1 (1979).

- [Botermann et al. 2014](https://arxiv.org/pdf/1409.7951): time
  dilation holds to about 2 parts in a billion for lithium ions at 33.8%
  of light speed. Not shown in the film.

The original Science and Nature papers were not accessible to me, so
those numbers come from the linked secondary sources.
