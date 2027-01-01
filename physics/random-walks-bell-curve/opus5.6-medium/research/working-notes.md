# Working notes for "Random Walks and the Bell Curve"

What the film-maker noted for later films: the story, reusable code, and traps in the physics and the pictures.


**Story.** One steel ball falls through pegs, bouncing left or right by chance. Then 3,000 fall and pile into a hill, and the same hill returns every time. Heights, measurements and dust do the same. A ten-row board explains it: 252 routes lead to the middle slot and one to the edge. Turned on its side, the board is a random walk. Dice follow, then a crooked die (1, 1, 1, 2, 6, 6) whose added rolls still end in a bell. Heights are thousands of tiny nudges. More chances make the outcome more predictable. The film ends with where the curve fails (wealth), and draws the curve before the first ball drops.

**Maths traps**
- A real peg board is not automatically bell-shaped. With bouncy balls and few rows the pile came out nearly flat. Twenty-eight rows, closely spaced pegs and 35% bounce gave a true bell.
- Michelson's 100 measurements scatter in a bell, but their average is about 120 km/s too high. Errors shared by all measurements do not cancel.
- The tallest person ever measured (2.72 m) is not an example of the bell. An overgrown pituitary gland gave him one big push, and he stood about 13 spreads above average. Found by the fact-check and corrected.
- "More chances, more predictable" is about the share of heads. The absolute spread still grows, as the square root of the number of tosses.
- Wealth figures change daily, so name the date.

**Code traps**
- Taking every second route from a list ordered by binary number keeps only routes with the same first bounce, which draws a lopsided picture. Take all of them, or a random sample.
- Cormorant numerals look like letters unless the font feature `lnum` is on.

**Reusable**
- `rt.cpp` and `rl.py`: a path tracer on Embree 4 with meshes, thousands of balls, motion blur, wood, felt, brass, dice and cut-out people.
- `galton.cpp`: full ball mechanics on a peg board.
- `dice.py`: tumbling dice in MuJoCo.
- `women.py`: a living bar chart of 240 women with measured heights.
