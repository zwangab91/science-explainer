# Fact-check calculations: Hawking radiation
Written by the fact-checker (Claude, Opus 5.6), separate from the film's own code. Needs Python 3 with numpy (run with Python 3.13, numpy 2.5).
- `hr.py`: temperature, size and time left for black holes of several weights, using Page's 1976 rates. Run `python3 hr.py`. Result: 3.4e35 years for 1.2e20 kg and 7.6e19 years for 7.3e14 kg.
- `result.txt`: the full output.

The last lines of `hr.py` are **rewritten**: the final version of that sum was typed into the shell and not kept. They give the two values in the report. The earlier lines are as first run; their neutrino columns use half the right neutrino rate and were not used in the report.
