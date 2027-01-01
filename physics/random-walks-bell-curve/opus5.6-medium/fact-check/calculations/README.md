# Random walks and the bell curve: calculation behind the fact-check

Needs Python 3 with numpy.

- `check_random_walks.py`: every count, chance and scale named in the report. Written afterwards as one clean script; the report's numbers were first worked out in separate steps, and this script gives the same ones.
  - Run: `python3 check_random_walks.py morley.csv`. The file is optional. It is R's public `morley` data set of Michelson's 1879 measurements (columns Expt, Run, Speed).
  - Result: 252, 1 and 1,024 routes; 6 ways to make 7 and 1 way to make 12; 1 way to make 60 and 4,395,456 ways to make 35 with ten dice; 96.5% and 95.5% for the two coin ranges; casino $52,632 with a spread of $999; coin stack 43.8 km; tallest man 1.55 times the average but 12.9 spreads above it, where a bell curve would give about one man in 10^38; Michelson's mean 299,852.4 km/s, 118 too high.
  - US men's heights are from the CDC report *Anthropometric Reference Data, 2015 to 2018*, Table 11. The spread is worked out from its 5th and 95th percentiles.
