# Voting Paradoxes: sources and accuracy

Every count in the film was worked out from the ballots by `check_votes.py` (in the rebuild package); its printout is `results.txt`.

## What is shown, and where it comes from
| Time | Claim | Basis |
|---|---|---|
| 0:00–0:33 | Three lists (pizza-sushi-tacos, sushi-tacos-pizza, tacos-pizza-sushi): each dish beats one and loses to one, always 2 to 1 | Counted directly. The Condorcet paradox: [Stanford Encyclopedia, Voting Methods](https://plato.stanford.edu/entries/voting-methods/) |
| 0:33–0:55 | The endless staircase | A real 3D model: 14 steps that end 3 units higher and 3 units nearer in both directions than they began. Seen exactly along (1,1,1), with no perspective, the two ends line up. When the camera moves, they separate |
| 1:18 | Condorcet, 1785 | *Essai sur l'application de l'analyse*. He described cycles in majorities; his own example was larger than three voters (Stanford Encyclopedia) |
| 1:23–1:45 | The order of votes decides; the dish that waits wins | All three orders counted |
| 1:46–2:25 | 55 ballots, five rules, five winners | A textbook election (18, 12, 10, 9, 4 and 2 voters) usually credited to Joseph Malkevitch, with dishes in place of letters. Recounted: most first choices, pizza 18; runoff, burger 37 to 18; knock-out, sushi 37 to 18 in the last round; points 5-4-3-2-1, tacos 191 (noodles 189); one on one, noodles win 37–18, 33–22, 36–19, 28–27. The same ballots and the same five winners are in [this University of Wisconsin lecture](https://people.math.wisc.edu/~gemeyer/math141/L28.html); Malkevitch's column on [election methods](https://www.ams.org/featurecolumn/archive/voting-decision.html) also presents an election with five winners |
| 2:26–3:05 | Arrow's theorem | [Stanford Encyclopedia, Arrow's Theorem](https://plato.stanford.edu/entries/arrows-theorem/): more than two alternatives, a finite group, any set of ranked lists allowed. First published 1950 (J. Political Economy 58), then the 1951 book. The four-promise form shown here, with unanimity, comes from the 1963 second edition. A fifth condition, that any set of lists must be accepted, is not spoken |
| 2:49–3:05 | "Any three will fit" | Checked by computer for 3 voters and 3 dishes over all 216 sets of ballots: head-to-head majority breaks only "no loops"; points break only "only those two count"; one person's list breaks only "no dictator"; a fixed list breaks only "if all agree" |
| 3:09–3:15 | More than 400 American elections, two with a loop | [FairVote's data page](https://fairvote.org/resources/data-on-rcv/): over 400 single-winner ranked-choice elections analyzed, 2004 to 2024; the two without a candidate who beats all others are Minneapolis Ward 2 (2021) and Oakland School Board District 4 (2022). FairVote campaigns for ranked ballots, so both loops were checked in independent papers: [Minneapolis](https://arxiv.org/abs/2111.09846) and [Oakland](https://arxiv.org/abs/2303.05985) (Hutchinson over Resnick 12,421–12,165, Resnick over Manigo 12,352–11,753, Manigo over Hutchinson 11,370–11,322) |
| 3:15–3:34 | Minneapolis Ward 2, 2021 | Worlobah over Arab 4,055–4,042 is the final certified result, after an official recount of those two finalists: [City of Minneapolis](https://vote.minneapolismn.gov/results-data/election-results/2021/council-ward-2). The other two pairs come from the first count and were never recounted: Arab over Gordon 4,324–4,099, Gordon over Worlobah 3,708–3,635 ([McCune and McCune](https://arxiv.org/abs/2111.09846); [tally of the public ballot records](https://abif.electorama.com/id/2021-11-02_Minneapolis-2021-Ward-2-Cast-Vote-Record/pairwise)). 9,527 ballots counted in the first round |
| 3:34 | "Usually one that beats all the rest" | The 400 elections above, and voter surveys taken after [253 elections in 59 countries](https://link.springer.com/article/10.1007/s11127-025-01353-7) with no robust evidence of a loop |

## Simplifications to know about
- **Arrow's theorem is about promises for every possible set of ballots.** A rule can keep all four on many ballots; it cannot guarantee all four. The puzzle that ejects a block is a picture of that result, not a proof.
- **It covers ranked ballots only**, as the caption at 3:02 says. Rules based on scores or grades fall outside it, though they have other problems.
- "Only those two count" is Arrow's *independence of irrelevant alternatives*.
- "With two choices, a simple majority works" leaves out exact ties. May's theorem (1952) gives the precise sense.
- The paper prints 4,098 for Gordon against Arab; the ballot records and the paper's own table give 4,099. The film uses 4,099. The loop does not depend on it.
- In the head-to-head counts, a candidate named on a ballot is taken as preferred to one left off. That is the papers' convention.
- 9,799 ballots were cast in the race; 272 left it blank, so 9,527 were counted. 8,915 of those ranked at least one of the top three; the other 612 figures are bare wood. Which figure stands where is for show, the totals are exact.
- The first count gave Worlobah over Arab by 19 votes, 4,056 to 4,037. The recount made it 13. The other two margins are 225 and 73 votes, and the recount moved neither finalist by more than 5, so the loop stands.
- An earlier study, [Graham-Squire and McCune](https://arxiv.org/abs/2301.12075), covers 182 elections in 2004–2022 where nobody had a majority of first choices. It lists only the Minneapolis loop, because its Oakland data stop before 2022.
- The film shows 420 ballot boxes for "more than 400"; the source gives no exact count.
- The Minneapolis result was decided properly under the city's instant-runoff rule. The film makes no claim about who should have won.
- The five-winner ballots were built to make the rules disagree. Real elections usually give the same winner under most of these rules.
- For three people voting at random on three dishes, a loop turns up 1 time in 18 (calculated; not in the film).

## Made with
Pictures: our own ray tracer on Intel Embree, cleaned with Intel Open Image Denoise. Voice: Kokoro (synthetic). Music and sounds: synthesized. The rising notes on the staircase are Shepard tones, which seem to climb forever, like the stairs.
