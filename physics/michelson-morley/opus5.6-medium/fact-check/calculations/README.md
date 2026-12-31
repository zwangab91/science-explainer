# Calculations: Michelson-Morley

Written for the fact-check. The six relativity films were first checked by one script; `calc.py` is this film's part of it, split out unchanged. The split parts give the same output as the original.

- `calc.py`: the lag of the late beam, the expected stripe shift, New York to Boston at Earth's speed, and the distance traveled during the film. Run: `python3 calc.py` (needs numpy). Result: 0.00011 mm, 0.40 of a stripe, 10.3 seconds, about 7,400 km by 4:08. All agree with the film.
- `calc-output.txt`: the output.
- `table_residuals.py`: the 1887 paper's averaged readings with the steady drift removed. Run: `python3 table_residuals.py`. Result: largest wobble 0.023 of a stripe. **Rewritten**: this was worked out by hand during the check and turned into code afterwards.
