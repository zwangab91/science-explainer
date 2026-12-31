# Synchronization: sources and accuracy

A 4 minute 6 second film: why do metronomes fall into step?

## The claims, and what they rest on

| Time | What the film says | Basis |
|---|---|---|
| 0:00 to 0:34 | 24 metronomes on a board that can roll fall into one beat in about half a minute | Our own calculation from Newton's laws (below). Agreement (1 = perfect) goes 0.21 at the start, 0.60 at 10 s, 0.96 at 20 s, 0.99 at 30 s. Eight other random starts gave 0.990 to 0.995 at 30 s. Real demonstrations: Pantaleone 2002; Goldsztein and others 2021, 2022 |
| 0:35 to 0:46 | On a board that can't roll they never fall into step | Same calculation, board held still: agreement stays at 0.07 to 0.09 ten minutes in |
| 0:47 to 1:10 | A hidden heavy weight below the pivot; the board rolls the opposite way | How a metronome is built; momentum is conserved |
| 1:11 to 1:23 | The board feeds the one in front and drains the one behind | Comes out of the calculation; explained in Goldsztein and others 2021, 2022 |
| 1:23 to 1:38 | A big swing takes longer than a small one, by a few percent | Exact pendulum formula: 50 degrees against 20 degrees takes 4% longer. In our metronome, 5 degrees of extra swing makes it 33 ms late after 60 ticks |
| 1:49 to 2:07 | The effect snowballs | Board travel in the calculation grows from about 2 mm to 6 mm as they agree. Idea of a runaway: Kuramoto model, reviewed in Pantaleone 2002 |
| 2:08 to 2:13 | One set 25% faster never joins | Same calculation: 123 ticks in 30 s, against 100 or 101 for the others |
| 2:14 to 2:33 | Huygens, 1665: kept to his room for a few days, two clocks side by side, in step within half an hour, always opposite, "an odd kind of sympathy" | His letters of February 1665 (Oeuvres completes, volume 5, at dbnl.org); Bennett and others 2002 |
| 2:34 to 2:54 | Curved plates make big and small swings take equal time; swinging together loses energy in the frame, opposite does not | Huygens' own design (Horologium Oscillatorium, 1673); Bennett and others 2002; Wiesenfeld and Borrero-Echeverry 2011. Our calculation of such clocks ends opposite from starts 5, 30 and 90 degrees apart, within 20 minutes |
| 2:55 to 3:06 | Fireflies flash together in Congaree National Park, South Carolina, for a few weeks each spring | Photuris frontalis; the Martin and others preprint and University of Colorado news below |
| 3:06 to 3:19 | Flash just before the firefly is due: it hurries. Just after: it waits longer | Martin and others, bioRxiv 2026.01.19.700439: 127 males tested one at a time in a dark tent with a blinking LED. A preprint, not yet peer reviewed when the film was made; a caption says so. It is a tendency, not a law: the fireflies did not answer every blink, and some ignored the lamp |
| 3:19 to 3:35 | 1,000 simulated fireflies with this rule fall into step, each following 7 near neighbours | Our own simulation |
| 3:35 to 3:47 | About 10,000 pacemaker cells in the heart, many able to beat alone, nudging each other | Review of the sinoatrial node, PMC8068396. Not all can: in a study of single human cells, 8 of 20 stayed silent when alone (PMC6138244); see also PMC9780451 |

## How the metronomes are calculated

Every metronome is a pendulum with a heavy bob on a board of finite mass. All 24 swings and the board are solved together from Newton's equations. Each metronome gets a small kick from its spring once per half swing, at 14 degrees, and loses energy to friction; the board has a little rolling friction. The kick pushes the board back, so momentum is conserved. Nothing in the program tells the metronomes to agree. Every click you hear is at the moment the calculation says a metronome ticks.

The one-sentence reason in the film ("the board pushes the one in front along, and its swing grows; a bigger swing takes longer, so the gap closes") is what the calculation shows for two metronomes: the leader's swing grows to about 50 degrees, the follower's falls to about 38, and they are in step after about 7 seconds.

## What is simplified

- The metronomes' numbers (weight, friction, kick) are typical values we chose, not measurements of one product. Heavier boards or more friction make it slower, or can stop it.
- The start is random, but all are set to the same speed within 0.2%.
- With other settings metronomes can also settle into opposite swings, or some can stop. The film shows the common case, a light board that rolls easily.
- Slow motion is labelled on screen (2, 3 or 5 times). Board marks, where shown, are 5 mm apart. Sound level and echo are not physical.
- The frame motion of Huygens' clocks is drawn far larger than life, and the film says so. In our calculation it is a few hundredths of a millimetre at most. The look of the clocks and the room is ours; the sizes of the beam and chairs follow his letters loosely.
- Firefly flashes are drawn longer than real ones (20 to 40 thousandths of a second) so that they can be seen. How strongly each simulated firefly reacts, and the time between its flashes (0.75 s), are our choices. The film labels it a simulation.
- In our simulation of the heart every cell can beat alone. In a real heart many stay silent by themselves.
- The glow on the heart crosses the upper chambers only. The later spread through the lower chambers is not drawn.
- The film cuts from 24 to 28 seconds after the start at 0:24; the clock on screen shows it.
- The heart picture shows 2,200 cells of about 10,000, and the strength of their nudges is our choice. Real cells pass electric current through tiny channels. The film says "something like this", because the details differ.
- Fireflies and heart cells do not use the metronomes' "big swings are slow" trick. The common part is only what the ending says: things with their own beat that can feel each other.

## What we left out on purpose

The wobble of London's Millennium Bridge is often told as a story of synchronization. Later work (Belykh and others, Nature Communications 2021) finds that walkers falling into step was not the cause, so it is not in the film.

## Main sources

- J. Pantaleone, "Synchronization of metronomes", American Journal of Physics 70, 992 (2002)
- G. H. Goldsztein, A. N. Nadeau, S. H. Strogatz, "Synchronization of clocks and metronomes: a perturbation analysis based on multiple timescales", Chaos 31, 023109 (2021), arXiv:2008.02947
- G. H. Goldsztein, L. Q. English, E. Behta, H. Finder, A. N. Nadeau, S. H. Strogatz, "Coupled metronomes on a moving platform with Coulomb friction", Chaos 32, 043119 (2022), arXiv:2201.06161
- M. Bennett, M. F. Schatz, H. Rockwood, K. Wiesenfeld, "Huygens's clocks", Proceedings of the Royal Society A 458, 563 (2002)
- K. Wiesenfeld, D. Borrero-Echeverry, "Huygens (and others) revisited", Chaos 21, 047515 (2011)
- C. Huygens, letters of February 1665, Oeuvres completes, volume 5 (dbnl.org)
- Martin and others, "Excitation-inhibition interactions mediate firefly flash synchronization", bioRxiv 2026.01.19.700439 (2026, preprint); University of Colorado news, 12 March 2026
- Sinoatrial node review: PMC8068396
- I. Belykh and others, "Emergence of the London Millennium Bridge instability without synchronisation", Nature Communications 12, 7223 (2021)

## Corrections after the independent fact-check (31 December 2026)

- 3:41, "Every one can beat on its own" is now "Many can beat on their own".
- 3:09 to 3:18, a caption now says the firefly result is from a 2026 study, not yet peer reviewed, and true on average.
- The opening now starts at the very moment the metronomes do. The hour hands of Huygens' clocks now match the minute hands. The glow on the heart no longer runs over the lower chambers and great vessels.
