# Check script: Nuclear Clocks

Written for the independent fact-check. The report is `fact-checks/nuclear-clocks.md`.

| File | What it checks | Command | Result |
|---|---|---|---|
| `check_numbers.py` | The step and tower heights, the 2019 search range, stadium and pea, pendulum, afterglow, years until one second of error for nine clocks, and the Vienna crystal's shifts and photon noise | `python3 check_numbers.py` | Every spoken number holds as calculated. The best atomic clock of 2026 has an estimated error of one second in about 260 billion years, so "tens of billions" fits only measured agreement between two clocks |

Saved output is in `check_numbers.results.txt`. The script needs only Python 3.
