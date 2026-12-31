# Working notes for "The Repeated Prisoner's Dilemma"

What the film-maker noted for later films: the story, reusable code, and traps in the physics and the pictures.


- 4:00, 1080p, 24 frames a second.
- Story: quiet WWI trenches; one-shot game; road of days; Axelrod's contests; Tit for Tat; grid of lights where cooperation dies (meet once) or spreads (meet ten times); mistakes and forgiveness; "They just need a tomorrow."
- Colors: gold = cooperate, blue = cheat.
- Reusable (three.js, src/web): sets.js Stage() with mirror floor, pawns with lamps, coins; shots.js road of days, two-row strip of moves, 63 x 63 block city, 61 x 61 lamp field; trench.js no man's land at sunrise with sandbags, wire, smoke, shell bursts, recolored Rocketbox soldiers.
- sim/tourney.c replays Axelrod's second contest with the original Fortran programs (TourExec): two library copies, memory reset before each game.
- Figures: Tit for Tat 2.878 points a round, first; the program that outscored the most opponents (59 of 62) came 60th, 1.983. Cooperation needs a chance of meeting again of at least 2/3 with points 5, 3, 1, 0.
- Accuracy traps: Tit for Tat came first in 997 of our 1,000 contests with the five games added up, as in 1980; arXiv 2510.15438 reports 63%, which appears when each game length counts as its own contest. In the trenches the same units faced each other, not the same men (battalions rotated about every eight days). The first contest's code is lost, so its ring scene is only an illustration. No best strategy for every setting.
- Render traps: stills made with only one set loaded can time a shot wrongly, because a shot ends where the next one starts. Soft smoke sprites must fade to zero before the square's edge. In a grid update, show deaths and births on separate beats so the voice matches. One stray, extremely bright pixel can flood the glow of a whole frame: cap brightness before the glow. Blocks of zero height flicker against the floor: give them a small minimum height. Compare every frame with its neighbors to catch both.
