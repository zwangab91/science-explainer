# Fact-check calculations: The Repeated Prisoner's Dilemma
Written by the fact-checker (Claude, Opus 5.6), separate from the film's own code. Needs g++, gfortran, make and Python 3 with numpy.

The original 1980 programs are not included. Get them from https://github.com/Axelrod-Python/TourExec (commit 498b073) and run `make`; the library is then `bin/libstrategies.so`.

- `contest.cpp`: own rerun of Axelrod's second contest. Build `g++ -O2 -std=c++17 -o contest contest.cpp -ldl`, then `./contest LIBRARY.so 1000 11 1 a1.bin` (1,000 contests, seed 11, clean memory before every game; about one minute). The published result joins seeds 11 and 12 (clean memory) and seeds 13 and 14 (memory kept, fourth number 0).
- `who_wins.py`: who comes first, and how often, under different ways of adding up the scores. Run `python3 -I who_wins.py a1.bin`. Result: Tit for Tat wins 99.5% to 99.8% of contests when all five games are added up, as Axelrod did, and 63.4% to 63.6% when each game length counts as its own contest, which matches the 63.3% in the 2025/2026 paper by Knight and others. Output of both programs in `contest-result.txt`.
- `recalculation.py`: the seven days, the field of lights, mistakes and forgiveness, and the film's contest numbers. Run `python3 -I recalculation.py DATA.json`, where DATA.json is the film's `data/data.json` (about 10 seconds). Result: everything on screen agrees. Output in `recalculation-result.txt`.
