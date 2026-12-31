# Calculations: Moving at the Speed of Light

Written for the fact-check. The six relativity films were first checked by one script; `calc.py` is this film's part of it, split out unchanged. The split parts give the same output as the original.

- `calc.py`: where Orion, the Big Dipper and Scorpius appear at each speed, the backs of passed buildings, travel times, temperatures, and the total brightness of stars, dust and Big Bang afterglow. Run: `python3 calc.py` (needs numpy). Result: agrees with the film, including the order stars, dust, afterglow.
- `calc-output.txt`: the output.
- `spectrum_strip.py`: where a Sun-like star dead ahead peaks at each speed. Run: `python3 spectrum_strip.py`. Result: 35 nm at 99%, 11 nm at 99.9%. This shows the error at 2:38. It was first typed into the shell and saved afterwards.

The brightness figures are rough. They assume that all starlight is like a 5,800 K star, adds up to magnitude -6.5 at rest and comes evenly from every direction, and that the dust is spread evenly too (reddening 0.1 magnitude, 19.7 K).
