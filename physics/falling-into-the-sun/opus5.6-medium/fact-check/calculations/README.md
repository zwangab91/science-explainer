# Fact-check calculations: falling into the Sun
Written by the fact-checker (Claude, Opus 5.6), separate from the film's own code. Needs Python 3 with numpy (run with Python 3.13, numpy 2.5).
- `sun.py`: braking of a falling person by the Sun's gas, gas density and temperature by depth, fall time, speed, floating depths and the time light takes to zigzag out. Run `python3 sun.py PATH/model.npz` (the model file from the film's source). Result: about 26,000 g spread out and 17,000 g head first, half the speed gone by 442 km and 1,187 km down, 616 km/s, 31,270 years.
- `result.txt`: the full output.

As first run; only the file path was turned into an argument. The other small sums in the report were typed into the shell and were not kept.
