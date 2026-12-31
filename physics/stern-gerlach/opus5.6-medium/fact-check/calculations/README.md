# Quantum Spin (Stern-Gerlach): calculations behind the fact-check

Needs Python 3 only.

- `check_stern_gerlach.py`: how fast the iron wire turns, how fast a spinning ball's surface would move, and how far the silver beam splits. Typed into the shell during the check and saved here afterwards with the same numbers.
  - Run: `python3 check_stern_gerlach.py`
  - Result: 13.1 degrees a second; 171 (solid) and 103 (hollow) times the speed of light; split 0.16 to 0.21 mm.
- `measure_plate.py`: gap between the two lines on the film's plate at 1:26.6. Also typed into the shell. It now reads the brightness from a text file instead of from the video frame.
  - Run: `python3 measure_plate.py`
  - Result: dark rows 497 and 601, gap 0.123 mm.
- `plate_profile.txt`: the measured brightness down the middle of that plate, 700 rows, used by `measure_plate.py`.

The history corrections in the report rest on reading the sources, not on a calculation.
