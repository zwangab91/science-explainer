# The Relativity of Simultaneity: sources and accuracy notes

## What the film shows, and how it was computed
Every moving part of the station scenes follows from the Lorentz transformation (`source/phys.py`, `source/results.txt`). Nothing about the light, the train or the timing was placed by eye.

| Quantity | In Maya's frame (platform) | In Leo's frame (train) |
|---|---|---|
| Train speed | 0.6 c | train at rest, platform moves at 0.6 c |
| Train length | 24 m (contracted) | 30 m |
| Distance between the burns | 24 m | 19.2 m |
| Bolts | both at 0 | front first, back 60.04 ns later |
| Front flash meets Leo | 25.0 ns | 50.0 ns after the front bolt |
| Back flash meets Leo | 100.1 ns | 110.1 ns after the front bolt |
| Both flashes meet Maya | 40.0 ns, together | 80.1 ns after the front bolt, together |

- The order of the bolts can flip because they are too far apart for light to link them. The strike and its light reaching Maya keep their order in every frame; this was checked for 2,001 speeds up to 0.999 c.
- Airliner: v L / c² with 250 m/s and 4,000 km gives 11 ns.
- Equator: 2 ω A / c² gives 207.4 ns, matching Ashby (2003). The sign is for clocks set one after another going east: the last lags the first.
- Andromeda: 1.4 m/s over 2.5 million light years gives 4.3 days (Monday to Friday).

## Sources
- A. Einstein, *Relativity: The Special and the General Theory* (1917), chapters 8 and 9. The two bolts, the train and the embankment are his example. https://www.marxists.org/reference/archive/einstein/works/1910s/relative/ch09.htm
- N. Ashby, "Relativity in the Global Positioning System", *Living Reviews in Relativity* 6 (2003). Source for the 207.4 ns, and for the corrections in satellite navigation. https://pmc.ncbi.nlm.nih.gov/articles/PMC5253894
- "Conventionality of Simultaneity", *Stanford Encyclopedia of Philosophy*. https://plato.stanford.edu/entries/spacetime-convensimul/
- "Rietdijk-Putnam argument" (the Andromeda example, from R. Penrose, *The Emperor's New Mind*, 1989). Read in the Wikipedia summary, not in Penrose's book. https://en.wikipedia.org/wiki/Rietdijk%E2%80%93Putnam_argument

## Simplifications to know about
- The pictures are maps of where things are at one moment in one person's frame. They are not what a camera would see, because a camera also has to wait for light.
- "Now" means the standard rule: allow for light's travel time, taking light to be equally fast in every direction. Philosophers still debate how much of that rule is a convention.
- Light from both bolts is drawn as one thin, brief flash. A real lightning flash lasts far longer than the 100 or so billionths of a second shown.
- Maya and Leo stand about a meter to either side of the line joining the strikes. That changes the timings by less than one percent and not the conclusion.
- In the baseball scene, relativity's own effect on an ordinary train is about 7 millionths of a billionth of a second, so "thrown together" is right for any real clock.
- The equator result is about a rotating Earth, which is not one steadily moving frame. It is a real consequence of the same rule for setting clocks: local "nows" laid end to end around the planet do not join up.
- The Andromeda example compares two people whose only difference is walking speed. It ignores the expansion of space and gravity. It is a statement about labels for far-away events; neither person sees anything different.
- Andromeda is drawn much larger and brighter than it looks to the eye.

## Assets
Characters: Microsoft Rocketbox avatars (MIT license; the brand logo on one jacket was painted out). Earth images: from the three-globe package. Narration: Kokoro, a synthetic voice. Music and sound effects were synthesized for this film.
