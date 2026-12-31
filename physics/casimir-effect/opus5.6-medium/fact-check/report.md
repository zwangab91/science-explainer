# Fact-check: The Casimir Effect

**Film:** `casimir-effect` (4:43). Checked 31 December 2026 by a fresh Claude that did not make the film.

## Verdict

**Needs a small correction: one on-screen readout.** The narration is right, including its two numbers and its honest warning. The "push" label beside the plates changes at the wrong moments, so for about a second it gives a value up to 40 times too large.

## Real errors

### 1. The "push" readout doesn't match the "gap" readout (2:41.5 to 2:49.7)

- **Shown at 2:48.7 to 2:49.6:** "gap 31 nm", then 22, 15 and 12 nm, each with "push ≈ 1/7 atmosphere, calculated for smooth, real gold".
- **Shown at 2:41.7 to 2:43.3:** "gap 100 nm, push practically nothing", just before the same gap reads "≈ 8 sheets of paper".
- **Shown at 2:47.7 to 2:48.5:** "≈ 8 sheets of paper" while the gap falls from 97 to 46 nm.
- **Why it is wrong:** I calculated the push for real gold with Lifshitz theory:

| Gap | Push | In the film's units |
|---|---|---|
| 100 nm | 6.0 pascals | 7.7 sheets of 80-gram paper |
| 31 nm | 355 pascals | 1/285 of an atmosphere |
| 15 nm | 4,100 pascals | 1/25 of an atmosphere |
| 10 nm | 15,600 pascals | 1/6.5 of an atmosphere |

  The 1/7 belongs to 10 nm only. The caption "calculated" makes the mismatch worse.
- **Fix:** show the new value only once the gap has stopped at 100 nm and at 10 nm, and leave the push blank or counting while the gap is moving. The switch times are set in `source/main.js`, line 223 (`C('e3')+4.2` and `C('e4')+.45`). Narration unchanged.

## Optional polish

1. **1:41, "any wave too long to fit across the gap is shut out completely".** True for waves bouncing between the plates. Waves that travel along the gap with their electric field pointing from plate to plate still fit at any length. "Any wave too long to fit across the gap can't bounce there" is exact.
2. **0:52 to 1:08, the string that "never quite stops" and space that is "gently trembling".** The Quantum Fluctuations film calls this picture a common mistake: the lowest state is steady, and only the measured answers vary. This film's own warning at 3:34 and the words "in the simplest picture" at 4:12 cover it. If the film is re-voiced for any reason, "A tiny uncertainty always remains" would bring the two into line.
3. **3:21, "Later experiments tightened the match to about one percent."** Such claims were published, but a review says that some of the finer ones have been disputed ([Milton, hep-th/0406024](https://arxiv.org/abs/hep-th/0406024)). "To about one percent, by their makers' account" is more than a viewer needs, so I would leave it.

## Acceptable simplifications (no change needed)

- **1:51 to 2:12, waves pushing from both sides.** A known and correct way to get the answer.
- **3:17, "close to the prediction".** Lamoreaux claimed 5%. Others later questioned how the gold's properties were handled, so "close" is the right strength.
- **3:55, the hollow metal ball.** Right for an ideal shell, as the film says.

## Could not verify

- Nothing that matters to a viewer.

## What I checked and recalculated

| Claim | Result |
|---|---|
| Half the gap, sixteen times the push, for perfect mirrors | Right: one over the fourth power |
| 100 nm, about eight sheets of paper | Right: 7.7 sheets |
| 10 nm, "roughly a seventh" of the atmosphere | Right: 1/6.5 |
| At a hair's width, practically nothing | Right: under a billionth of a pascal at 70 micrometers |
| Predicted in 1948, tested in 1997 by Lamoreaux | Right |
| Plate hung from a thin wire, curved lens brought toward it, under a thousandth of a millimeter | Right: the flat plate was on the torsion wire, closest gap about 0.6 micrometers, gold over copper ([1997 paper](https://www.mit.edu/%7Ekardar/research/seminars/Casimir/PRL-Lamoreaux.pdf)) |
| Same force from jiggling electrons, so it can't prove which story is true | Right ([Jaffe, hep-th/0503158](https://arxiv.org/abs/hep-th/0503158)) |
| A metal ball is pushed outward | Right: Boyer 1968, as reviewed by Milton |
| Makes tiny machine parts stick | Right ([2024 review](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11278474/)) |
| Not free energy | Right |
