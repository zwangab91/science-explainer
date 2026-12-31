# Nash equilibrium film: sources and derivation

Dec 31, 2026

Every number in the film comes from a small model that can be solved
exactly. Every historical claim is listed below with its source and how
far that source goes.

## The definition used

A set of choices is a Nash equilibrium if no player can do strictly
better by changing only their own choice while everyone else keeps
theirs. The definition says nothing about the outcome being fair or good
for the group, and the film says so twice.

## The traffic model

There are 4,000 drivers. Each narrow bridge takes (number of cars) ÷ 100
minutes. Each highway takes 45 minutes at any load. The shortcut is
counted as 0 minutes. This is the standard textbook version of Braess’s
paradox. It is a toy model, and the narration calls it one.

Let N, S and X be the numbers of drivers on the north route, the south
route and the shortcut.

- North takes (N + X)/100 + 45.

- South takes (S + X)/100 + 45.

- The shortcut takes (N + X)/100 + (S + X)/100.

| Moment in the film                    | Calculation         | Minutes             |
|---------------------------------------|---------------------|---------------------|
| Everybody goes north                  | 4000/100 + 45       | 85                  |
| Balanced, 2,000 on each route         | 2000/100 + 45       | 65                  |
| One driver switches from that balance | 2001/100 + 45       | 65.01               |
| First driver on the shortcut          | 2000/100 + 2001/100 | 40.01, spoken as 40 |
| Everybody on the shortcut             | 40 + 0 + 40         | 80                  |
| One driver goes back alone            | 4000/100 + 45       | 85                  |

**Why 2,000 and 2,000 is the only balance without the shortcut.** If one
route has at least two more cars than the other, a driver on the busier
route gains by switching. With 4,000 drivers the difference is always
even, so only an equal split is stable.

**Why everyone takes the shortcut.** Using it swaps a 45-minute highway
for the other bridge, which can never take more than 40 minutes. The
shortcut is therefore better for each driver whatever the others do.

**Computer check.** A script tested every possible split of the 4,000
drivers in exact integer arithmetic. It found one equilibrium split
without the shortcut (2,000 and 2,000) and one with it (all 4,000 on the
shortcut). Starting from everybody north and letting drivers switch one
at a time whenever they gain, it stops at 2,000 and 2,000.

The traffic in the film is animated from the same formulas. Cars on a
bridge move at a speed set by its load, but the time scale is compressed
and the car count is reduced.

## Claims and sources

| Claim in the film                                                                                 | Source                                                                                                                                                                                                                                                                                                                                                                                     | Limits                                                                                                                                                                                                        |
|---------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| New York closed 42nd Street on Earth Day 1990, many predicted gridlock, and traffic flow improved | Gina Kolata, [What if They Closed 42d Street and Nobody Noticed?](http://www.nytimes.com/1990/12/25/health/what-if-they-closed-42d-street-and-nobody-noticed.html), New York Times, 25 December 1990. Read through quotations in [this Ursinus College teaching paper](https://digitalcommons.ursinus.edu/cgi/viewcontent.cgi?article=1010&context=triumphs_calculus), not in the original | A single day reported by a newspaper, not a controlled study. The film says it may be Braess’s paradox and that one day isn’t proof                                                                           |
| Adding a road can slow everyone down                                                              | Dietrich Braess, Über ein Paradoxon aus der Verkehrsplanung, Unternehmensforschung 12, 258–268 (1968). [Summary and translation details](https://supernet.isenberg.umass.edu/facts/braess.html)                                                                                                                                                                                            | Braess used other numbers: 83 before the new road and 92 after                                                                                                                                                |
| Drivers switching one by one settle into balance                                                  | Rosenthal’s potential argument for congestion games, as stated in [Milchtaich (1996)](https://ratio.huji.ac.il/files/dp15.pdf)                                                                                                                                                                                                                                                             | Holds for games of this kind, not for every game                                                                                                                                                              |
| Sweden changed sides in 1967                                                                      | [Dagen H](https://en.wikipedia.org/wiki/Dagen_H): vehicles stopped at 4:50 am on 3 September, changed sides, and moved off at 5:00                                                                                                                                                                                                                                                         | Secondary source. Non-essential traffic was banned from 1 to 6 am, which the film shows on screen                                                                                                             |
| A penalty kick is balanced only by mixing                                                         | Follows from the payoffs: the keeper gains by matching the kicker, and the kicker gains by not being matched, so no fixed pair of choices is stable                                                                                                                                                                                                                                        | The film simplifies to left and right only                                                                                                                                                                    |
| Professionals behave this way                                                                     | Not claimed in the film. Evidence for it: [Palacios-Huerta (2003)](https://eprints.lse.ac.uk/26561/), Review of Economic Studies 70, 395–415                                                                                                                                                                                                                                               | Abstract only was read                                                                                                                                                                                        |
| Nash proved in 1950 that every finite game has an equilibrium if mixing is allowed                | John F. Nash Jr., [Equilibrium points in n-person games](https://pmc.ncbi.nlm.nih.gov/articles/PMC1063129), PNAS 36, 48–49 (January 1950)                                                                                                                                                                                                                                                  | Needs finitely many players and choices, as the narration says. Statement checked through [Holt and Roth’s review](https://gtl.csa.iisc.ac.in/gametheory/pop/ne.pdf), because the original is a scanned image |
| Nash was 21                                                                                       | [Born 13 June 1928](https://en.wikipedia.org/wiki/John_F._Nash_Jr.), paper published January 1950                                                                                                                                                                                                                                                                                          | None                                                                                                                                                                                                          |

## Artistic choices

- The New York street scene is set at dusk, and the buildings and crowd
  are invented.

- The gas prices are invented to illustrate a price war.

- The city, the forest road and the stadium are not real places.
