# Calculations: Feynman diagrams

Written for the fact-check.

- `count_and_series.py`: counts the diagrams with a method of its own (a theory in which every diagram is worth exactly 1), without using the film's generator. It also adds up the electron's magnetism term by term and compares the paper with a basketball court. Run: `python3 count_and_series.py` (needs mpmath). Result: 1, 9, 89, 1018 for two electrons and 1, 1, 7, 72, 891, 12672 for the electron's magnetism; the full sum is 1.0011596521802 with the Paris value of the fine-structure constant; the sheets cover 94% of an international court. All agree with the film.
- `scattering_check.py`: checks the formula for how two electrons scatter against one worked out from the two diagrams. Run: `python3 scattering_check.py` (needs numpy). Result: the ratio is exactly 4 at every angle, so the shape is right.
- `distinct_diagrams.py`: checks that the film's stored list holds no diagram twice. Run: `python3 distinct_diagrams.py <folder>`, where the folder is `app/cache` from the film's own source archive. Result: all 12,672 are different.
- `*-output.txt`: the outputs.

The path in `distinct_diagrams.py` was fixed in the original and is now an argument. Nothing else changed.
