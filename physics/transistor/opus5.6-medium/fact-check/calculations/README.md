# Fact-check calculations: the transistor
Written by the fact-checker (Claude, Opus 5.6), separate from the film's own code. Needs Python 3 with numpy (run with Python 3.13, numpy 2.5).

- `transistor.py`: reads the film's saved calculation and compares it with a simpler separate one (charge-sheet model). Also checks the AND patch, transistor density and dopant numbers. Run `python3 transistor.py PATH`, where PATH is the unpacked source folder that holds `out/*.npz`. Result: on/off ratio about 3 x 10^7 in both; the patch between the AND hills sits 0.02 eV from the left lake, so it should be full of electrons. Output in `transistor-result.txt`.

As first run, with file paths turned into arguments.
