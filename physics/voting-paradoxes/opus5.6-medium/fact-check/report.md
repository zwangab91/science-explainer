# Fact-check: Voting Paradoxes

Film: `<project files>/voting-paradoxes/Voting Paradoxes.mp4` (4:01). Checked 2027-01-01 against the captions, frames taken from the film, the film's own source code and accuracy sheet, my own recounts from the ballots, and the sources listed at the end.

## Second check: the corrected film (2027-01-01)

**Both corrections are right, in the voice and on screen. Nothing more needs to change.** I checked only the two corrected lines. The film's source code shows only one other change to its words or numbers, "9,527 ballots counted", and that is right too.

**3:09 to 3:15, "Out of more than four hundred American elections with ranked ballots, just two are known to have had one."**

- **Were loops really looked for in all 400?** Yes. FairVote writes: "Of the over 400 single-winner RCV elections in the United States since 2004 in which we have sufficient ballot data to assess the Condorcet criterion" [7]. That criterion asks whether one candidate beats each of the others, so the 400 are exactly the elections that were tested. FairVote then names the two where nobody does: Minneapolis Ward 2 in 2021 and Oakland School Board District 4 in 2022.
- **Is there a check from outside FairVote?** Yes. FairVote campaigns for ranked ballots, so I looked for one. University researchers ran their own programs on the same ballot collection, 522 American elections with three or more candidates, and reported in September 2026 [14]. They do not print a count of loops or name them there, but their Table 2 gives the number away. Minimax, ranked pairs and the Smith methods each show exactly two elections with a "compromise" flaw. For these methods, the flaw can only occur where nobody beats everyone else, and in the 10,000 simulated loops of their Table 19 it shows up 99% to 100% of the time. So their own count is almost certainly two as well. Their 2025 report on the same collection also says that a candidate who beats all others exists in at least 99% of American elections [15].
- **Is the wording fair?** Yes. "Known to have had one" is the right strength, because FairVote has enough ballot data for about 400 of the roughly 500 American elections with three or more candidates. "2 with a loop at the top" is exact, since loops among losing candidates are not counted. The labels "Minneapolis 2021" and "Oakland 2022" are right.
- **One thing to know:** in about 40% of American ranked elections someone wins a majority of first choices, and then a loop at the top is impossible. FairVote has full data for more than 200 elections that went to further rounds [7]. Two loops among those is still about 1%, so "rarely" holds.

**3:25 to 3:30, "And the third beat the first... by thirteen votes."**

- Right. The voice says thirteen (a speech recognizer also picks thirteen over the other numbers I offered it). The label reads "4,055 to 4,042", the arrow points from Worlobah to Arab, and the note "4,055 to 4,042 is the final result, after a recount" is on screen long enough to read. It matches the city's final certified totals [1].

**Optional, only if the film is rendered again:** "More than 400 American elections with public ballot records, since 2004" would fit the source slightly better than "with ranked ballots, 2004–2024". It says which elections were counted, and FairVote's sentence about loops gives no end year. The years 2004 to 2024 come from another sentence on the same page, about 400 elections with full ballot data.

**For the accuracy sheet:** add the university report [14] as the independent check. The other fixes listed below have been made.

# First check: the original film

## Verdict: one number to correct, and one sentence that newer evidence has overtaken

The dinner loop, the staircase, the 55 ballots with five winners and Arrow's theorem are all right. The Minneapolis loop is real, but its closest margin is 13 votes, not 19: an official recount changed it. And it is no longer the only known American loop. A second one happened in Oakland in November 2022.

## Real error

**3:25 to 3:31, "And the third beat the first... by nineteen votes", with "4,056 to 4,037" on screen. The final certified result is 4,055 to 4,042, a margin of 13.**

- **Why it is wrong:** 19 was the first count, certified on November 12, 2021. The runner-up was 19 votes behind, and the city then recounted the ballots for these two finalists. The city's own page gives the "final certified vote total" as Robin Wonsley Worlobah 4,055 and Yusra Arab 4,042 [1]. Two newspapers report the same 13 votes [2, 3]. The film and the papers it cites use the first count, which is what the public ballot files contain [4, 5].
- **Does the loop survive?** Yes. The other two margins are 225 and 73 votes, and the recount moved neither finalist by more than 5 votes. Those two pairs were never recounted.
- **Fix:** say "by thirteen votes" and change the label to "4,055 to 4,042, after a recount". The other two labels can stay. Add to the accuracy sheet that they come from the first count.
- **Weight:** small, but it is a plain number that anyone can look up, and the film pauses on it. Worth correcting.

## Recommended correction

**3:09 to 3:16, "They found exactly one", with "182 American elections with ranked ballots, 2004–2022" and "1 with a loop at the top".**

- **What is right:** it is exactly what that study reports [4]. All 182 are elections where nobody had a majority of first choices.
- **What is newer:** in the Oakland school board election of November 8, 2022 (District 4), Hutchinson beat Resnick 12,421 to 12,165, Resnick beat Manigo 12,352 to 11,753, and Manigo beat Hutchinson 11,370 to 11,322 [6]. I recounted it from the published ballot table and got the same loop. It lies inside the years shown on screen, but the study's Oakland data stop in 2020. FairVote, a group that campaigns for ranked ballots and collects the files, now counts more than 400 American elections since 2004 with enough ballot data, and names exactly these two loops [7].
- **Anything after that?** I found no third American loop in sources up to the end of 2026. A study from August 2026 finds a candidate who beats all others in more than 99% of its real elections, from Australia, Scotland and the United States [8].
- **Cheapest fix:** keep the voice and add a caption: "A second has turned up since: Oakland school board, November 2022".
- **Better fix, if the voice is redone anyway for the 13 votes:** "Out of more than four hundred American elections with ranked ballots, two had a loop. One was Minneapolis, twenty twenty-one." The screen then reads "400+ American elections with ranked ballots, since 2004" and "2 with a loop at the top", with FairVote as the source.
- **Weight:** medium. The sentence is true of the study, but a viewer will hear "it happened once". "Yes, but rarely" stays right either way.

## Arrow's theorem

**The film states it correctly, conditions included.** The standard statement is: with more than two alternatives and a finite number of people, no rule that turns ranked lists into a group ranking can accept every set of lists, always give a tidy ranking, follow a unanimous group, decide each pair from that pair alone, and avoid a dictator [9]. The film's four tiles are the last four. The voice says "with three or more choices" and "works from ranked lists", and the caption at 3:02 adds that score ballots sit outside this proof.

The phrase "no ranking rule escapes every flaw" is not in the film. What it says is more exact: "no rule that works from ranked lists can keep all four promises."

The film says that Arrow proved it and does not show the proof. I tested the claim in two ways of my own:

- **Every possible rule, one by one.** For two voters and three dishes, there are 531,441 rules that decide each pair from that pair alone. Only 485 never loop. Of these, only 2 also follow a unanimous group, and both are dictators: voter one decides, or voter two decides.
- **A logic solver.** All four promises together are impossible for 2 to 5 voters with three dishes, and for 2 and 3 voters with four dishes. With only two dishes they are possible.

**"Any three will fit" is right.** Dropping the loop promise, the unanimity promise or the dictator promise makes the rest possible in every case I tried, and dropping "only those two" is settled by the points rule. The four rules shown on screen each break exactly one promise, over all 216 sets of lists for three voters.

## What was checked and held up

| Time | Claim or picture | Result |
|---|---|---|
| 0:03 to 0:31 | Pizza beats sushi, sushi beats tacos, tacos beat pizza, each 2 to 1 | Right. The pairs of friends on each side match the three lists. |
| 0:33 to 0:55 | The impossible staircase | Right. It is a real 3D shape whose two ends only meet from one direction. The order of the dishes around it matches the votes. |
| 0:59 to 1:23 | Three tidy lists make a loop, a different pair wins each time; described in 1785 | Right: credited to Condorcet, 1785 [10]. Three voters choosing at random loop 1 time in 18. |
| 1:24 to 1:45 | Whoever sets the order picks dinner | Right. In all three orders, the dish that waits wins. |
| 1:46 to 2:25 | 55 ballots, five rules, five winners | Right, every number on screen. Most first choices: pizza, 18. Runoff: burger, 37 to 18. Knock-out: sushi, 37 to 18 in the last round. Points: tacos, 191 against 189, 162, 156 and 127. One on one: noodles, 37–18, 33–22, 36–19 and 28–27. A university lecture has the same ballots and the same five winners [11]. |
| 2:27 to 2:33 | Arrow, a young economist, around 1950 | Right. He was 28 or 29. Proof in 1950 and 1951, Nobel Prize in 1972 [9, 12]. |
| 2:31 to 3:05 | Four promises, any three fit, never all four | Right, see above. |
| 3:16 to 3:22 | One council seat, about nine and a half thousand ballots | Right: 9,527 ballots in the first round. |
| 3:22 to 3:28 | First beats second, second beats third | Right for the first count: 4,324 to 4,099 and 3,708 to 3,635. |
| 3:29 to 3:33 | The city's rule still named a winner | Right. My recount under the city's rule elects Worlobah. |
| 3:35 to 3:38 | With two choices, a simple majority works | Right, apart from ties. |
| 3:38 to 3:42 | With more, there is usually one that beats all the rest | Right: more than 99% of real elections in one study [8]. Surveys after 253 elections in 59 countries show no firm case of a loop [13]. |

## Acceptable simplifications

- **"Arrow asked for just four things."** A fifth condition, that the rule must accept any set of lists, goes unspoken. This four-promise form, with unanimity, also settled only in the second edition of his book, in 1963. The first version reached the same result from a slightly different set of conditions [9].
- **"Can keep all four"** means for every possible set of lists. On many sets of lists, a rule keeps them all.
- **Ballots that rank only some candidates.** Anyone ranked counts as preferred to anyone left off. This is the usual way to count, and the papers do the same.

## Fixes for the accuracy sheet

- **"9,527 is every ballot" is not right.** 9,799 ballots were cast in this race. 272 left it blank, so 9,527 counted in the first round [1].
- Add the recount (4,055 to 4,042) and its source, and say that the other two pairs come from the first count.
- Add Oakland 2022 and FairVote's count, whichever fix is chosen.
- Say that the 182 elections are only those without a first-choice majority.
- Say that the "253 elections in 59 countries" are surveys taken after elections, not ballots.
- Say that the four-promise form of the theorem dates from 1963.

## Could not verify

- **The city's raw ballot file.** I did not download it. I recounted from a public listing of the same ballots, and its first choices and final round match the totals the city published.
- **The published version of the 182-election study** (*Representation*, 2025) would not open. A later paper by one of its authors says it covers 185 elections, so its count of loops may differ from the free version that the film cites.
- **The ballot table in the American Mathematical Society column.** Its text confirms five different winners, but the table could not be read. The lecture was used instead.
- **The original texts of Condorcet (1785) and Arrow (1950, 1951).** I relied on the Stanford Encyclopedia for both.

## Sources opened

1. City of Minneapolis, [Council Ward 2 results and recount, 2021](https://vote.minneapolismn.gov/results-data/election-results/2021/council-ward-2)
2. Minnesota Daily, [report on the recount](https://mndaily.com/?p=270076)
3. Star Tribune, articles 600122660 and 600119774 on the recount (read through a page reader)
4. Graham-Squire and McCune, [An Examination of Ranked Choice Voting in the United States, 2004–2022](https://arxiv.org/abs/2301.12075)
5. McCune and McCune, [The Curious Case of the 2021 Minneapolis Ward 2 City Council Election](https://arxiv.org/abs/2111.09846), and the [ballot listing](https://abif.electorama.com/id/2021-11-02_Minneapolis-2021-Ward-2-Cast-Vote-Record/pairwise)
6. McCune, [Ranked Choice Bedlam in a 2022 Oakland School Director Election](https://arxiv.org/abs/2303.05985), and a [separate recount](https://abif.electorama.com/id/2022-11-08_AlamedaCounty-School_Director_Dist._4_-_Oakland/pairwise) that keeps write-in votes and finds the same loop
7. FairVote, [Data on ranked choice voting](https://fairvote.org/resources/data-on-rcv/)
8. McCune and Wilson, [arXiv 2602.21504](https://arxiv.org/abs/2602.21504), version of August 2026
9. Stanford Encyclopedia of Philosophy, [Arrow's Theorem](https://plato.stanford.edu/entries/arrows-theorem/)
10. Stanford Encyclopedia of Philosophy, [Voting Methods](https://plato.stanford.edu/entries/voting-methods/)
11. University of Wisconsin, [Math 141, lecture 28](https://people.math.wisc.edu/~gemeyer/math141/L28.html), and the American Mathematical Society column [Voting and Elections](https://www.ams.org/featurecolumn/archive/voting-decision.html)
12. Nobel Prize, [Kenneth Arrow, biographical](https://www.nobelprize.org/prizes/economic-sciences/1972/arrow/biographical)
13. Public Choice, [cycles in 253 election surveys from 59 countries](https://link.springer.com/article/10.1007/s11127-025-01353-7)
14. Institute for Mathematics and Democracy, *Condorcet Methods and Strategic Voting*, September 2026, Table 2 ([both reports are linked here](https://mathematics-democracy-institute.org/empirical-analysis-of-ranked-choice-voting-methods/))
15. Institute for Mathematics and Democracy, *Empirical Investigation of Ranked Voting Methods*, September 2025, section 5.3 (same page)

Also read: McCune and Naber, [arXiv 2605.12676](https://arxiv.org/abs/2605.12676) (the figure of 185 elections), and [arXiv 2502.05185](https://arxiv.org/abs/2502.05185).

The calculations are in `scripts/voting-paradoxes/`.
