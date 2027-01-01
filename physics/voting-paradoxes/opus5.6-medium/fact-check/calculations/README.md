# Fact-check calculations: Voting Paradoxes

Written by the fact-checker (Claude, Opus 5.6), separate from the film's own code. Needs Python 3; `arrow.py` also needs `python-sat`.

- `recount.py`: the three friends' votes in every order, the 55 ballots under five rules, the 2021 Minneapolis Ward 2 ballots and the 2022 Oakland District 4 ballots, each counted pair by pair and by knock-out. Run `python3 -I recount.py PATH_TO_THIS_FOLDER`. Result: every count in the film agrees with the ballots, and Oakland 2022 is a second loop. The official recount in Minneapolis later changed the margin of 19 to 13. Output in `recount-result.txt`.
- `arrow.py`: tests Arrow's theorem on small groups, by trying all 531,441 rules for two voters and three dishes, and by a logic solver for up to five voters or four dishes. Run `python3 -I arrow.py` (about two seconds). Result: no rule keeps all four promises, and any three can be kept. Output in `arrow-result.txt`.
- `minneapolis-ward2-2021.txt`: number of ballots for each ranking, typed from the public listing at abif.electorama.com. Totals match the city's first count.
- `oakland-district4-2022.txt`: number of ballots for each ranking of the three candidates, from McCune, arXiv 2303.05985.
