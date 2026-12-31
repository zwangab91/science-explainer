# Fact-check calculations: photographing a black hole
Written by the fact-checker (Claude, Opus 5.6), separate from the film's own code. Needs Python 3 with numpy (run with Python 3.13, numpy 2.5).
- `ring.py`: measures the ring in the film's saved picture reconstructions. Run `python3 ring.py PATH/runs 101_blob 101_disc 101_two` (the `runs` folder from the film's source). Result for 11 April 2017, three starting guesses: 40.5, 39.6 and 39.1 microarcseconds across. No ring in the fake-disc runs, except an uneven patch in the retried one (`sdisc_two2`).
- `result.txt`: output for those runs and six others.

As first run; only the folder and the list of runs were turned into arguments. The short sums in the report's table (size of the edge, the doughnut on the Moon, the 38 from Einstein's theory) were typed into the shell and were not kept.
