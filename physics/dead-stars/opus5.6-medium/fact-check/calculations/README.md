# Fact-check calculations: what holds up a dead star
Written by the fact-checker (Claude, Opus 5.6), separate from the film's own code. Needs Python 3 with numpy (run with Python 3.13, numpy 2.5).
- `dead.py`: sizes and largest mass of white dwarfs and neutron stars from their equations, gravity on Sirius B, break-up spins, the electron box and the extra gravity from pressure. Run `python3 dead.py`. Result: limits 1.46 (1.43 with general relativity), 0.71 for neutron crowding alone and 2.24 with the nuclear force; 434,000 g; 23.9 km wide at 1.4 Suns. Output in `result.txt`.
- `tone.py`: pitch of the pulsar note in the soundtrack. The first lines of the file say how to make its input. Result: 717 Hz at 3:40. Output in `tone-result.txt`.
- `late_labels.py`: finds labels in the film's code that vanish after 1:39. Run `python3 late_labels.py PATH/film.py` on the source of the first cut. Result: lines 234, 301, 318 and 331 matter; lines 90 and 124 are early enough to show, and line 224 has no effect. Output in `late-labels-result.txt`.

As first run, with file paths turned into arguments, two empty print lines removed, and `tone.py` printing only the clear readings.
