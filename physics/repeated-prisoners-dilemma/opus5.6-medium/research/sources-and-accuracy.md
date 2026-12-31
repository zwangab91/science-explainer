# The Repeated Prisoner's Dilemma: sources and accuracy

Length 4 min, 1080p, 24 frames a second. The film asks one question: how does cooperation survive among selfish players?

## The one-paragraph version

If two selfish players meet once, cheating always pays more, so both cheat and both do badly. If they will probably meet again, today's cheat costs them tomorrow's cooperation. Then a simple rule does very well: start by cooperating, copy what the other player did last, and forgive now and then. The players don't have to be good. They need a likely future together.

## Each claim, and what it rests on

| Time | Claim | Basis |
|---|---|---|
| 0:04 | A British officer was "astonished to observe German soldiers walking about within rifle range behind their own line" | Capt. G. Dugdale, 1932, quoted in Axelrod, *The Evolution of Cooperation* (1984), chapter 4 [1]. The narration shortens it. |
| 0:15 | No signed truce, orders to fight, quiet stretches of the line | Axelrod chapter 4, based on Tony Ashworth's study of diaries, letters and interviews from the British divisions, *Trench Warfare 1914-1918: The Live and Let Live System* (1980) [1] |
| 0:35 | Points 3 and 3, 1 and 1, 5 and 0 | The payoffs of Axelrod's tournaments [2, 3] |
| 0:49 | Cheating pays more whatever the other does | 5 > 3 and 1 > 0. Direct check. |
| 1:12 | Cheating on day one: 11 points after 7 days. Cooperating: 21 | 5 + 6 × 1 = 11 against 7 × 3 = 21 |
| 1:21 | A known last day lets trust unravel | Backward induction, standard since Luce and Raiffa (1957). In experiments it happens slowly and only partly [4], so the film says trust "can" unravel. |
| 1:33 | First contest: every program played every other. Tit for Tat, the simplest, won | Axelrod (1980a) [2]. 14 entries plus a random program. Tit for Tat was sent in by Anatol Rapoport, Toronto. |
| 1:58 | Second contest: 62 entries from six countries, and Tit for Tat won again | Axelrod (1980b) [3] |
| 2:07 | Tit for Tat never beats anyone | Proof: it only cheats straight after being cheated, so it can never be more than level. Also checked in our rerun: its best lead at the end of any game was 0. |
| 2:17 | The program that beat the most opponents came 60th | Our rerun: it outscored 59 of 62 opponents on average, more than any other program, and came 60th of 63. It was also 60th in 1980. |
| 2:21 | Average 2.88 points a round against 1.98 | Our rerun: 2.878 and 1.983 |
| 2:26 to 3:02 | Gold lights vanish if neighbors meet once, and spread if they meet ten times | Our grid simulation, in the tradition of Nowak and May (1992) [5] and Axelrod (1984), chapter 8 |
| 3:03 | Mistakes start endless feuds. Forgiving about one cheat in three ends them | Nowak and Sigmund (1992), "generous Tit for Tat" [6]. For these points the best rate is min(1 − (5−3)/(3−0), (3−1)/(5−1)) = 1/3. Our check, with 1% slips: a Tit for Tat pair averages 2.26 points a round, a forgiving pair 2.97. |
| 3:19 | The apology for the "damned Prussian artillery" | Owen Rutter (ed.), 1934, quoted in Axelrod chapter 4 [1] |
| 3:33 | The same units faced each other for weeks. Ordered raids destroyed the trust | Axelrod chapter 4, after Ashworth [1]: "the same small units faced each other in immobile sectors for extended periods of time". The men in the front line rotated about every eight days, and each battalion told the next how things stood. |
| 3:43 | "If you'll never meet again, cheating pays. If you will, start nice, hit back, forgive" | Summary of the above. With these points, cooperation holds against Tit for Tat when the chance of meeting again is at least 2 in 3 (derived below). Laboratory games show the same trend: cooperation rises with the chance of another round [7]. |

## Derivation: how likely must another meeting be?

Say each round is followed by another with probability w. Against a Tit for Tat player:

- Always cooperating earns 3/(1 − w).
- Always cheating earns 5 + w/(1 − w). Cooperating is at least as good when w ≥ 1/2.
- Cheating and cooperating in turn earns 5/(1 − w²). Cooperating is at least as good when w ≥ 2/3.

These are the two deviations that matter (Axelrod 1984, theorem 2), so the condition is w ≥ 2/3. The film stays with "if you will meet again" and gives no number.

## Our rerun of the 1980 contest

The surviving Fortran programs were compiled from the TourExec archive [8] and played with our own small harness: 1,000 full contests, five games per pair of 63, 77, 151, 156 and 308 rounds (the original lengths), with each program also playing a copy of itself. Tit for Tat averaged 2.878, the value published in an independent 2025 rerun [9].

**How often it wins depends on how you count.** Tit for Tat came first in 997 of our 1,000 contests, with the five games added up as in 1980. The published rerun reports 63%. That figure appears when each game length is counted as a separate contest: an independent check with the original programs got 63.4% that way, and 99.5% to 99.8% our way. The match is close for the smaller winners too, so this is almost certainly the cause, although the paper's text says that each run uses all five lengths. The averages agree, and the film shows only averages, places and opponents beaten, so nothing on screen depends on the choice.

## Where the film simplifies

- **No best rule for every world.** Tit for Tat won these contests, but other settings favor other rules. Changed line-ups, mistakes or long memories can beat it [9, 10].
- **The ring of players (1:33)** is an illustration. The first contest's code is lost, so the lights there are not data.
- **The city of blocks (1:58)** is data: one row and column per program, height is points per round, color is how often it cooperated.
- **The field of lights** uses one fixed rule: play the eight neighbors, then copy the best scorer nearby. Edges wrap round. The start is a random 3% of gold lights (115 of 3,721), chosen because it holds a lone light and a pair near the center. A solid 3 × 3 block of gold survives even when neighbors meet once; this start has none. With other copying rules the numbers change.
- **"Selfish"** means that each player cares only about its own points.
- **The trench** is an artist's reconstruction. Uniforms and faces are approximate. The soldiers' quiet had more causes than this game, such as shared misery and the cost of retaliation from artillery, which fits the same logic.
- **The officer's words** are shortened in the narration.
- All music and sounds are synthesized. The voice is computer-generated.

## Sources

1. R. Axelrod, *The Evolution of Cooperation* (Basic Books, 1984), chapter 4: https://gwern.net/doc/economics/1984-axelrod-theevolutionofcooperation-ch4-theliveandletlivesysteminwwi.html
2. R. Axelrod, "Effective Choice in the Prisoner's Dilemma", *Journal of Conflict Resolution* 24, 3–25 (1980)
3. R. Axelrod, "More Effective Choice in the Prisoner's Dilemma", *Journal of Conflict Resolution* 24, 379–403 (1980). See also Axelrod and Hamilton, *Science* 211, 1390 (1981)
4. M. Embrey, G. Fréchette, S. Yuksel, "Cooperation in the Finitely Repeated Prisoner's Dilemma", *Quarterly Journal of Economics* 133, 509 (2018)
5. M. Nowak, R. May, "Evolutionary games and spatial chaos", *Nature* 359, 826 (1992)
6. M. Nowak, K. Sigmund, "Tit for tat in heterogeneous populations", *Nature* 355, 250 (1992)
7. P. Dal Bó, G. Fréchette, "On the Determinants of Cooperation in Infinitely Repeated Games: A Survey", *Journal of Economic Literature* 56, 60 (2018)
8. TourExec, the second tournament's Fortran code: https://github.com/Axelrod-Python/TourExec (commit 498b073)
9. Independent rerun of the second tournament (2025): https://arxiv.org/abs/2510.15438. Peer-reviewed version: *Communications AI & Computing* 1, 12 (2026)
10. "Is Tit-for-Tat the Answer?", *PLOS ONE* (2015): https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4520619/

People models: Microsoft Rocketbox (MIT licence), uniforms recolored.

## Correction

31 December 2026: after an independent fact-check, the narration at 3:35 says "the same units" instead of "the same men". Nothing else in the film changed.
