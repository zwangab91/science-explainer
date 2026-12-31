# Euler's Formula: sources and accuracy

Film: 3:51, 1920x1080, 24 frames a second. Question: what does an imaginary power mean?

## What the film claims, and why it is true

| In the film | Reason |
|---|---|
| "Keep your speed equal to your distance", start at 1: after t beats you are at e^t | This is the rule x' = x, x(0) = 1. Its only solution is e^t. After 1 beat 2.718, after 2 beats 7.389 = e × e |
| A minus sign means turn around | x' = −x gives e^(−t): 0.368 after 1 beat, never zero |
| The number next to t is an instruction | z' = kz, z(0) = 1 has the one solution e^(kt), for complex k too. Multiplying your position by k gives your velocity |
| i is a quarter turn | Multiplying by i sends a+bi to −b+ai, which is the same arrow turned 90° to the left. Twice gives −1. A quarter turn to the right (−i) also squares to −1; the film says so on screen |
| You never get closer or further away | With z' = iz the velocity is always at right angles to the position, so the rate of change of \|z\|² is 2 Re(z̄ · iz) = 0 |
| Halfway round takes pi beats | Distance 1 means speed 1, and half a circle of radius 1 has length pi. So e^(i pi) = −1 |
| Straight pieces drift outwards, more pieces drift less | n straight pieces multiply out to (1 + i pi/n)^n, whose distance from 0 is (1 + pi²/n²)^(n/2): 1.601 for 10, 1.0506 for 100, 1.0049 for 1,000. The limit is 1. Every path in the film is this product, piece by piece |
| Exponents add, angles add | e^(ia) e^(ib) = e^(i(a+b)): turning by a and then by b |
| Cosine and sine are how far across and how far up | Definition of the point at angle t on a circle of radius 1 |
| Circle from above, wave from the side | The path (cos t, sin t, height proportional to t), seen from far away |
| A little inwards, mostly around: a dying wave | e^((−0.17 + i)t) = e^(−0.17t)(cos t + i sin t). The label shows the number used in the picture |

## History
- Euler, *Introductio in analysin infinitorum* (1748), book 1, chapter 8, section 138: e^(+v√−1) = cos v + √−1 sin v. English translation by Ian Bruce: https://www.17centurymaths.com/contents/euler/introductiontoanalysisvolone/ch8avol1.pdf
- Roger Cotes had an equivalent statement in logarithms in 1714. The film credits Euler with publishing the formula, not with being the first to find any form of it.
- No known text by Euler contains the short form with pi written out (Robin Wilson, quoted at https://en.wikipedia.org/wiki/Euler%27s_identity). So the film dates the general formula, not e^(i pi) = −1.

## Where the idea comes from
The moving point whose velocity is at right angles to its position is the argument in Tristan Needham, *Visual Complex Analysis* (Oxford University Press). Discussion: https://www.physicsforums.com/threads/eulers-formula-moving-particle-argument-needham.880392/

## Simplifications
- "Speed equals distance" means units of distance per beat. In the picture one unit is 3.5 m and one beat is 2.6 s (4.4 s in the "turn around" scene, 1.9 s in the last scene), so the walk around the fire is at 1.35 m/s, an ordinary walking pace, and the runner reaches almost 10 m/s at e².
- The film says powers "got a wider meaning". The rule used here, z' = kz, is one of several equal ways to define it. The power series and the limit (1 + z/n)^n give the same result; the straight pieces show the limit.
- "Turn all the time" stands for the limit of ever more, ever shorter pieces.
- "2 walks at 0.693 of the speed": 2^t = e^(t ln 2), ln 2 = 0.6931.
- The guitar string is drawn with its lowest note only; a real string adds higher notes that fade faster. The faded shape between its extremes is where a string spends its time, not a photograph.
- Mains current: 50 or 60 cycles a second depending on the country. The turning arrow is about 100 times slower, and the bulb's flicker, at twice that rate, is exaggerated.
- Quantum wave: the exact solution of Schrödinger's equation for a free particle, a spreading Gaussian packet (units with ħ = m = 1, width 1.5, wave number 4.2). Real and imaginary parts are the two directions across the axis.
- The walker's shadow, the snow and the fire are for the picture only.

## Checked by calculation
src/check.py tests the numbers above, the end points of the walks and the electron wave.
