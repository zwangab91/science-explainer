# Fact-check: Euler's Formula

**Film:** `eulers-formula/Euler's Formula.mp4` (3:51). Checked 31 December 2026 by a fresh Claude that did not make the film.

## Verdict

**No correction to the mathematics, the history or the physics is needed.** Every number I could read on screen is right, and the "walk" is a proper way to define an imaginary power, not just a picture of one. One label should be moved, because it covers a sum at the moment the viewer needs to read it (2:52). That is a layout slip, not a wrong fact.

## Real errors

None found.

## Optional polish

1. **Worth fixing: 2:52, "40° + 70° = 110°" cannot be read.** The sum appears on top of the small "40°" label, so its first number is a jumble, and it starts to fade after about half a second. This is the picture that shows "the angles add". Move the sum to the right or hide the small label first, and bring it in about a second earlier. (In `film.js`, the sum is centred at 1370, 560 and starts at `m2+1.8`.)
2. **1:43, "It points right off the number line."** The picture and the label say left, so a listener may hear "points right". "It points clean off the number line" avoids that.
3. **0:39 and 2:18, "speed 1".** The film never says what speed 1 means. It matters at 2:21, where a walk of length pi takes pi beats. A label "speed 1: one step of the number line each beat" would close the gap.

## Acceptable simplifications (no change needed)

- "Raise it to the power of pi, times the square root of minus one" (0:10) could be heard as two separate steps. The formula on screen shows what is meant.
- "Other bases follow the same line, only slower or faster" (1:04) is true for bases above 1. Bases between 0 and 1 walk towards the fire instead.
- A quarter turn to the right also gives minus one when done twice. The film says so on screen (1:42).
- The guitar string is drawn with its lowest note only, and the film says so. A real string also takes many more swings to fade than the drawn wave does.
- The bulb's flicker is stronger than in real life, and the film says so.
- The length of a beat changes between scenes (2.6, 4.4 and 1.9 seconds). Only the count of beats matters.

## Could not verify

- I read Euler's section 138 in an English translation, not in the 1748 Latin book.
- I read the narration from the subtitles and did not listen to the voice, so I can't say how "Euler" is pronounced.

## What I checked and recalculated

| Claim | Result |
|---|---|
| 0:41 to 0:57 Speed equal to distance gives e after one beat and e squared after two | Right: walked in tiny steps, 2.71828 and 7.38906 |
| 0:57 "And sprinting" | Right: about 10 metres a second in the picture |
| 1:04 "2 walks at 0.693 of the speed" | Right: 0.6931 |
| 1:09 to 1:20 Minus sign: walk in, slow down, never arrive | Right: 0.368 after one beat, 0.007 after five, never zero |
| 1:29 to 1:45 i is a quarter turn | Right |
| 1:48 to 1:59 Face away, quarter turn left, fire at the left shoulder, constant distance | Right, and the walker in the picture goes the right way round (anticlockwise from above) with the fire on the left |
| 2:04 One straight step ends 1.35 away | Right: 1.345 for the step drawn (0.9) |
| 2:06 to 2:15 10, 100 and 1,000 straight pieces end 1.60, 1.05 and 1.005 away | Right: 1.6010, 1.0506, 1.0049. Measured in the picture: 1.62 and 1.06 for the first two |
| 2:21 to 2:36 Half the circle takes pi beats and ends at minus one | Right: the walk ends at −1.000000 |
| 16 values of t with the power beside them (0:46 to 2:36), and two pairs of cosine and sine (3:00) | All right to the last digit shown |
| 2:50 40° and then 70° is 110° | Right, and drawn at the right angles |
| 3:02 Euler published it in 1748 | Right: [*Introductio*, section 138](https://www.17centurymaths.com/contents/euler/introductiontoanalysisvolone/ch8avol1.pdf). The historian [Robin Wilson](https://www.gresham.ac.uk/sites/default/files/2018-02-15_RobinWilson_Euler-T.pdf) agrees. Roger Cotes had a version with logarithms [in 1714](https://arxiv.org/pdf/2603.13755), and Euler never printed the short form with pi. The film claims neither |
| The walk as the meaning of an imaginary power | Sound: the rule "velocity = i times position, start at 1" has one solution, and it can be used as the definition ([Deane Yang's notes](https://deaneyang.github.io/blog/blog/math/exponential-function/euler-formula/2022/06/05/ExponentialFunction.html); the picture is [Tristan Needham's](https://physicsforums.com/threads/eulers-formula-moving-particle-argument-needham.880392)) |
| 3:08 to 3:12 Circle from above, wave from the side | Right |
| 3:14 to 3:23 A little inwards, mostly around: a dying wave | Right: with −0.17 the walker is at 0.34 of the distance after one lap, as drawn |
| 3:24 The same trick describes current and quantum waves | Right: see [Feynman, chapter 23](https://www.feynmanlectures.caltech.edu/I_23.html), for swings and electric circuits. The arrow turns 91 to 109 times slower than 50 to 60 a second, so "about a hundred" is fair |
| 3:28 The wave of a free electron, calculated | Right: a different method gives the same wave |

Check scripts: `fact-checks/scripts/eulers-formula/`.
