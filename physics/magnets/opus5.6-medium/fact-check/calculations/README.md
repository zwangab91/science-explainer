# Fact-check calculations: magnets and phase transitions
Written by the fact-checker (Claude, Opus 5.6), separate from the film's own code. Needs Python 3 only.

**Rewritten.** The first version was typed straight into the shell and not kept. This one was written again from the formulas in the report and gives the same numbers.

- `magnetization.py`: exact critical temperature and magnetization of the flat Ising model. Run `python3 magnetization.py`. Result: 2.269, so the frozen frame at 2.16 is about 5% below it; 0.90, 0.78 and 0.69 at 90, 97 and 99%. Output in `magnetization-result.txt`.

The frame-by-frame comparison that found the frozen scene was not kept.
