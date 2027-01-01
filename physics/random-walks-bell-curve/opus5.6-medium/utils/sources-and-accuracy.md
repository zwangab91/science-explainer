# Random Walks and the Bell Curve: sources and accuracy

Every picture is calculated. No video or image generator was used. Numbers were checked with `verify.py` (in the rebuild package, with its output).

## What is simulated or exact
- **Peg board.** 3,000 steel balls (1.1 mm) fall through 28 rows of pegs (3.6 mm apart, 0.7 mm radius). Each ball feels gravity, bounces off pegs, walls and other balls (it keeps 35% of its speed in a head-on hit), rubs and spins. Nothing in the program knows about bell curves or 50-50 choices. Four separate pours are shown near the start. The gold curve is fitted to the first pour (centre 0.3 mm, spread 16.0 mm) and then reused, unchanged, over the other three. The last scene is a replay of pour 3, a little faster than real time, with the curve drawn before it starts. The spreads of the four pours are 16.0, 15.7, 15.4 and 15.8 mm.
  - Real boards are not perfect 50-50 machines: balls skip pegs and keep some sideways speed (see "Galton Board", arXiv nlin/0503024). With bouncy balls and few rows the pile can be far from a bell. In our own first test (18 rows, bouncier balls) it was nearly flat. This board has enough rows and dull enough bounces for the steps to be close to separate. The side walls push a few extra balls into the last slot on each side.
- **Ten-row board.** An idealized board: exactly one peg per row, left or right equally likely. 1,024 routes in all, 252 to the middle, 1 to each edge, 672 to the middle three slots.
- **Random walk.** 2,400 simulated walkers, 100 fair coin tosses each. The gold curve is the calculated one (spread 10 steps), not a fit.
- **Dice.** Tumbling is rigid-body physics (MuJoCo). The columns are exact chances, not counts of the dice on the table. Ten dice: 1 way to total 60, 4,395,456 ways to total 35. The crooked die has faces 1, 1, 1, 2, 6, 6.
- **Coin tosses, 10 to a million.** 90 simulated people. 95 to 96% fall within the ranges spoken ("usually").

## Real data
- **Heights.** 240 women drawn at random, with survey weights, from the 5,765 women aged 20 and over measured in the US National Health and Nutrition Examination Survey 2009 to 2012 (R package NHANES). Mean 161.9 cm. Men and women have different averages, so one sex is shown.
- **DNA.** 12,111 places linked to height: Yengo and others, Nature 610, 704 (2022). They were found in 5.4 million people, mostly of European ancestry. The climbing line beside the woman is an illustration, not her genes.
- **Michelson 1879.** His 100 published determinations (data set `morley`; Stigler, Annals of Statistics 5, 1055, 1977). Mean 299,852 km/s in air, against a true value of about 299,734.5 on the same scale. So the scatter is bell-shaped, but the average is about 120 km/s too high: an error shared by every measurement does not average out. The film says so on screen. Heat in the air, vibration and tired eyes are named as kinds of small error, not measured shares.
- **Roulette.** American wheel (0 and 00), $1 on red: the house keeps 2/38 on average. A million separate bets: $52,632, with a spread of $999, so "give or take $2,000" covers about 19 in 20 cases. Averaging alone earns nothing: the profit comes from the small lean of each bet toward the house, about 5 cents per dollar, and the film says so on screen.
- **Tallest person.** Robert Wadlow, 2.72 m (Guinness World Records). He is an exception to the bell, not an example of it: an overgrown pituitary gland gave him far too much growth hormone, one big push instead of many small ones (Time, 1 March 1937; Beckers and others, Nature Reviews Endocrinology 2018). He stood about 13 spreads above the average man. The film says he had a growth disorder and labels it. Average US man 1.75 m (CDC, NHANES 2015 to 2018). The two figures shown are stock characters, not portraits.
- **Wealth.** Median US family net worth $215,900 (Federal Reserve, Survey of Consumer Finances 2025, released October 2026). Richest person about $945 billion (Forbes real-time list as copied by billionairetracker.us, 30 December 2026; another list gave $905 billion in early December). One centimetre against 43.8 km, or 41.9 km. This number moves daily.

## The claim itself
Adding many small, independent contributions, none of which dominates, gives a bell curve (the central limit theorem: de Moivre 1733 for coins, Laplace 1810 more generally, Lindeberg 1922). The film states the three conditions and shows a case that breaks them.
- "Probably" in the last part is deliberate: other mechanisms can also give a bell shape, and many real curves only look like one near the middle.
- Money that multiplies tends to give lopsided curves with long tails. The doubling-and-halving game is a toy with one chosen run: with 12 players, somebody doubles five times running in about 1 run out of 3. Coins are rounded to whole ones on screen.
- "The less luck matters" means as a share of the total. The absolute spread still grows, as the square root of the number of steps.
- Specks in still water: simulated random walks from one spot. The Brownian Motion film explains why they move.

## Links
- https://arxiv.org/abs/nlin/0503024 (Galton board mechanics), https://arxiv.org/abs/2603.07742 (150 years of the Galton board)
- https://statgen.bwh.harvard.edu/?p=736 (Yengo and others)
- https://cran.r-project.org/web/packages/NHANES/refman/NHANES.html
- https://randomservices.org/random/data/Michelson.html and https://gutenberg.org/ebooks/11753 (Michelson's own report)
- https://www.guinnessworldrecords.com/world-records/tallest-man-ever
- https://content.time.com/time/subscriber/article/0,33009,757337-2,00.html and https://orbi.uliege.be/bitstream/2268/228890/1/Nature%20reviews%20Endocrinology%20Gigantism%20Final%20Print%20PDF.pdf (the cause of his height)
- https://stacks.cdc.gov/view/cdc/100478 (US body measurements 2015 to 2018)
- https://www.federalreserve.gov/newsevents/pressreleases/other20261009a.htm
- https://billionairetracker.us/billionaires and https://beinsure.com/world-richest-people/

Voice: Kokoro, a synthetic voice. Music and effects: synthesized; the clicks of balls and dice are timed from the simulations. People: Microsoft Rocketbox avatars (MIT licence).
