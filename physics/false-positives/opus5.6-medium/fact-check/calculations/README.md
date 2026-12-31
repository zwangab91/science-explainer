# Check scripts: False Positives

Plain Python 3, no packages needed. Run from this folder.

| File | What it checks | Command | Result |
|---|---|---|---|
| `numbers.py` | Every number in the film, from exact fractions: the 110 positives, 9%, 90 times, 1 in 100,000, the second test (91%), the symptoms case (92%), the 1978 puzzle (2%), the equal steps on the line, and the mammogram counts. It also draws 300 random crowds of 10,000 people, and shows what happens if a second test repeats some of the first one's mistakes. | `python3 -I numbers.py` | All match the film after rounding |
| `results.txt` | Output of the script above | | |

Inputs from the literature are typed in at the top of each block: Lehman and colleagues, Radiology 2017 (11.6% called back, 5.1 cancers found and 0.8 missed per 1,000).
