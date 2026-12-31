# Fact-check calculations: superfluid helium
Written by the fact-checker (Claude, Opus 5.6), separate from the film's own code. Needs Python 3 with numpy (run with Python 3.13, numpy 2.5).

- `flow_past_bump.py`: superfluid flowing past one soft bump at the film's gentle and fast speeds (Gross-Pitaevskii equation). Run `python3 flow_past_bump.py`. Result: average push -0.0001 at 0.2 of the speed of sound, 1.22 with whirlpools at 0.92. Output in `flow_past_bump-result.txt`. As first run, unchanged.
- `cup.py`: **rewritten** from the inputs in the report, because the first version was typed into the shell and not kept. Time to empty the cup, film speed, drop interval. Run `python3 cup.py`. Result: 2.50 hours, 25 cm a second, a drop every 9 seconds. Output in `cup-result.txt`.
