# Fact-check: The Repeated Prisoner's Dilemma

Film: `<project files>/repeated-prisoners-dilemma/The Repeated Prisoner's Dilemma.mp4` (4:00). Checked 2026-12-31 against the captions, frames taken from the film, the film's own source code and data, my own rerun of the 1980 contest, and the sources listed at the end.

## Verdict: one spoken word to correct

The game, the contests, the field of lights and the forgiveness rule are all right. The gap the maker flagged is explained, and it is not a mistake. One line about the soldiers says more than the source does.

## The flagged gap: 997 of 1,000 against 63%

**Both numbers are right. They count different things.**

In Axelrod's contest, every pair played five games, of 63, 77, 151, 156 and 308 rounds, and the scores were added up. The film's rerun does the same. I wrote my own rerun with the original programs and ran 4,000 contests. Who comes first depends on how you count:

| How a "contest" is counted | Tit for Tat first | Second program (k42) first |
|---|---|---|
| All five games added up, as Axelrod did (the film's way) | 99.5% to 99.8% | 0.2% to 0.5% |
| Each game length counted as a contest of its own | 63.4% to 63.6% | 31.5% to 31.8% |
| Published paper [1, 2] | 63.3% | 31.5% |

The second row matches the paper for the smaller winners too (2.3% against 2.3%, 1.0% against 1.0%, and so on). So the paper's figure almost certainly treats each length separately, although its text says that each run uses all five. The cause is the short games: Tit for Tat wins only about 17% of the 63-round contests and 10% of the 77-round ones, but about 97% of the longer ones.

I tested two other possible causes, and neither matters: whether programs keep their memory between games, and whether each program also plays its own twin.

**Does the film depend on it?** No. The film shows averages (2.88 and 1.98), places (1st and 60th) and opponents beaten (0 and 59). All of these came out the same in my rerun, and the averages of the top 12 programs match the paper's table to within 0.001.

**Suggested text for the sources sheet**, in place of "One open difference": "Tit for Tat came first in 997 of our 1,000 contests, with the five games added up as in 1980. The published rerun reports 63%. That figure appears when each game length is counted as a separate contest: an independent check got 63.4% that way. The averages agree." The paper has also been peer reviewed since: *Communications AI & Computing* 1, 12 (2026).

## Real error

**3:35 to 3:38, "But the same men faced each other, week after week." It was the same units, not the same men.**

- **Why it is wrong:** the film's own source says the opposite about the men: "About every eight days, a battalion would change places with another battalion billeted behind it. At longer intervals, larger units would change places." The quiet lasted because the outgoing unit told the incoming one how things worked [3]. What the source does say is that "the same small units faced each other in immobile sectors for extended periods of time."
- **Fix:** "But the same units faced each other, week after week." Change the line in the sources sheet as well.
- **Weight:** light. It is one word, and the point of the scene (they would meet again) stays true.

## Optional improvements

- **3:18, "The soldiers knew this too."** This follows the advice to forgive, but the story is about an apology, and the source says the British were swearing at the Germans just before it. "The soldiers had their own cure" would fit better.
- **3:24 to 3:32, "that damned Prussian artillery."** Viewers may wonder why a German blames Prussians. The source says that the unit opposite was Saxon, from another part of Germany. A small caption, "The speaker was from Saxony", would clear it up.
- **3:42, "So here's how to tell a friend."** Right after "Those enemies weren't friends", this can sound like "how to recognize a friend". "So here's how to explain it to a friend" is clearer.

## What was checked and held up

| Time | Claim or picture | Result |
|---|---|---|
| 0:04 to 0:23 | The astonished British officer; no truce signed; orders to fight; quiet stretches | Right. The quote is in the source, and "Our men appeared to take no notice" supports "his own side wasn't shooting" [3]. |
| 0:35 to 1:05 | Points 3, 1, 5 and 0; cheating always pays more in a single meeting | Right [4]. All four boxes on screen are correct. |
| 1:12 to 1:21 | Cheat on day one: 11 points after seven days. Cooperate: 21 | Right. |
| 1:21 to 1:32 | A known last day can make trust unravel | Right, and seen in experiments, where it creeps in with experience [5]. "Can" is the right word. |
| 1:33 to 1:51 | First contest: 14 programs plus a random one, all against all, won by the simplest | Right [4]. |
| 1:43 to 1:48 | JOSS slips in a cheat now and then; FRIEDMAN never forgives | Right [4]. JOSS cheats 10% of the time after the other cooperates. |
| 1:52 to 1:57 | Tit for Tat's two rules, and the row of moves | Right. Every move on screen follows the rule. |
| 1:58 to 2:07 | Second contest: 62 entries, six countries, all told about the first result, same winner | Right [4, 6]. |
| 2:07 to 2:17 | Tit for Tat never beats anyone | Right. In my 4,000 contests it never finished a single game ahead. |
| 2:17 to 2:25 | The program that beat the most opponents: 59 of 62, place 60, average 1.98 against 2.88 | Right. In single contests it beats 58 or 59. The next best beats 57. |
| 2:26 to 2:43 | If neighbors meet once, the gold lights go out | Right, and not only for this start. In my runs they died out from all 400 random starts I tried, with 3% to 50% gold. |
| 2:44 to 2:56 | Meeting ten times: a lone gold light dies, a pair spreads | Right. Alone: 72 points against 84 for its neighbor. In a pair: 93 against 88. My version matches the film light for light, at every step. |
| 3:03 to 3:11 | One slip starts an endless echo | Right. The moves on screen are correct. |
| 3:11 to 3:18 | Forgive about one cheat in three | Right for these points: the published formula gives exactly 1/3 [7]. With 1% slips, two Tit for Tats average 2.25 points a round, and two forgiving players 2.97. |
| 3:19 to 3:32 | The apology | Right, word for word on screen [3]. |
| 3:38 to 3:41 | Ordered raids ended the trust | Right [3]. |

## Acceptable simplifications

- **No rule is best everywhere.** With other line-ups or with mistakes, other programs win [1]. The film says only that Tit for Tat won these two contests.
- **Neighbors meeting once.** A solid block of nine gold lights on its own can survive even then, but it practically never appears in a random start. The sources sheet says so.
- **The flashing lines in the ring (1:40 to 1:48)** are decoration, because the first contest's programs are lost.
- **"Those original programs"** have had small repairs so that they run on modern computers.
- **"One cheat in three"** depends on the points 5, 3, 1 and 0.

## Could not verify

- The paper's own data files, because the archive that holds them is blocked here. The explanation of the gap rests on how closely my recount matches the paper's published figures.
- Axelrod's two 1980 articles, which are behind a paywall. I used his 1984 book and later papers instead.

## Sources opened

1. V. Knight and others, preprint with the table of winners (2025): https://arxiv.org/abs/2510.15438
2. The same paper, peer reviewed, *Communications AI & Computing* 1, 12 (2026): https://orca.cardiff.ac.uk/id/eprint/189089/1/s44488-026-00016-w.pdf
3. R. Axelrod, *The Evolution of Cooperation* (1984), chapter 4: https://gwern.net/doc/economics/1984-axelrod-theevolutionofcooperation-ch4-theliveandletlivesysteminwwi.html
4. Long extracts from the same book, on both contests: https://cse.iitk.ac.in/users/amit/books/axelrod-1984-evolution-of-cooperation.html
5. Embrey, Fréchette and Yuksel, on games with a known end: https://ideas.repec.org/p/sus/susewp/08616.html
6. "Is Tit-for-Tat the Answer?", *PLOS ONE* (2015): https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4520619/
7. Stanford Encyclopedia of Philosophy, table of strategies: https://plato.stanford.edu/ENTRiES/prisoner-dilemma/strategy-table.html
8. The original 1980 programs: https://github.com/Axelrod-Python/TourExec

The calculations are in `scripts/repeated-prisoners-dilemma/`.
