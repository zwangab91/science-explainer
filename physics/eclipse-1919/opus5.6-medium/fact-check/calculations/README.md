# The 1919 Eclipse: check scripts

Python 3, standard library only.

| File | What it checks | Run | Result |
|---|---|---|---|
| `sky.py` | Heights and directions of the Sun, bright stars and planets at totality, seen from Sobral and Principe | `python3 sky.py` | Sun 44 degrees up at Sobral, 45 at Principe |
| `sky2.py` | The same sky with 1919 star positions, and how far a north-up star field must be turned | `python3 sky2.py` | 118 degrees anticlockwise at Sobral, 250 at Principe |
| `ecl.py` | Places of five of the measured stars around the Sun, predicted and observed shifts, the coin comparison, the size of the shift on the glass. Uses `sky.py`. | `python3 ecl.py` | 1.751 arcseconds at the edge, half is 0.876; a 24 mm coin at 2.8 km; 0.029 mm |
| `sky.results.txt`, `sky2.results.txt`, `ecl.results.txt` | Outputs of the scripts | | |

The turned sky is the picture error in the report, found on the first cut of the film.
