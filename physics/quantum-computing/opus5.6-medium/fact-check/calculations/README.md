# Quantum Computing: check scripts

Python 3, standard library only. Split from one longer script used on five films. The arithmetic is unchanged, and the results match the original run.

| File | What it checks | Run | Result |
|---|---|---|---|
| `numbers.py` | The 64-box search round by round, wave heights after round one, rounds for a million boxes, and the rhythm and spikes for the number 21 | `python3 numbers.py` | 99.7% at round 6, 90.7% at round 7, 0.007% at round 12; 2.94 and 0.94; 785 rounds; remainders repeat every six, with six spikes |
| `numbers.results.txt` | Output of the script | | |

**Checked by hand, so no script exists:** the two coin flips that cancel tails.
