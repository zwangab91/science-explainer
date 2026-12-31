# Entanglement and Bell's Theorem: sources and accuracy

## What was derived and checked (checks/check-numbers.py)
- **75% limit.** All 16 deterministic plans were enumerated: 8 win 3 of the 4 lamp combinations, 8 win 1, none wins 4. Random strategies are mixtures of these, so they average at most 75%.
- **85% result.** Computed from the entangled state (|00> + |11>)/sqrt2 with spin detectors at 0 and 90 degrees (Alice, blue and red) and 45 and -45 degrees (Bob, blue and red). Every combination wins with probability cos^2(22.5 degrees) = 85.36%.
- **Match curve.** For this state, detectors an angle d apart (in the plane shown) agree with probability cos^2(d/2): 100% at 0, 85% at 45, 50% at 90, 15% at 135, 0% at 180 degrees.
- **85.36% is the quantum maximum** (Tsirelson's bound). A numerical search over detector angles found nothing higher.
- **No signalling.** Each player's own answers are 50/50 whatever the other player measures. This shows that people cannot use the pair to send messages. It does not show that nothing hidden passes between the particles: in the de Broglie-Bohm theory one particle is influenced instantly by the other, yet nobody can signal.
- **Light travel time.** Earth to Moon, surface to surface: 1.255 s at the average distance. The flashes in the space shots cross in real time, with Earth, the Moon and their distance to scale.

## The game simulation
Each arrow and score comes from draws with these exact probabilities. The 10,000-round run shown ended at 74.8% and 85.2%. Several random seeds were tried and a typical run was chosen in which the entangled score did not happen to land above the 85.4% limit by chance, which would have confused viewers. A one-million-round run of the same code gave 75.02% and 85.33%.

## Experiments
- **Delft, 2015.** Hensen et al., Nature 526, 682 (arXiv:1508.05949). Electron spins in diamonds 1,280 m apart; 245 trials; 196 wins; S = 2.42 +/- 0.20; p = 0.039. Light needs 4.27 microseconds. The film's 4.18 microseconds is 0.48 (maximum time from basis choice to readout) plus 3.7 (readout).
- **Zurich, 2023.** Storz et al., Nature 617, 265. Superconducting circuits about 30 m apart; 2^20 = 1,048,576 trials; S = 2.0747 +/- 0.0033; p < 10^-108. The 75.9% score is converted from S as 1/2 + S/8.

## Theory
- Bell, Physics 1, 195 (1964). The game in the film is the later version by Clauser, Horne, Shimony and Holt (1969), so the film says Bell found "the first version".
- Cleve, Hoyer, Toner and Watrous (2004), arXiv:quant-ph/0404076: the game, its 3/4 classical value and its cos^2(pi/8) quantum value.
- Stanford Encyclopedia of Philosophy, "Bell's Theorem": assumptions and open debates, including de Broglie-Bohm theory as a nonlocal theory that does not permit signalling.

## Simplifications
- The Earth and Moon game is a thought experiment. The real tests were on Earth.
- Bell's theorem assumes that the questions are independent of whatever the particles carry. The film says this as "if the questions are truly random".
- The theorem rules out explanations that rely only on a shared past plus local influences. It does not say which assumption fails, and it does not show that anything travels faster than light. The film says physicists still debate this.
- "Up" and "down" mean along or against the detector's direction. The glowing particles are symbols, not pictures of electrons.
- The Delft landscape is stylised, and the 245 dots show totals, not the order of play. The Earth and Moon in the players' skies are drawn larger than life.
- Rounds are played one pair at a time, with a fresh entangled pair each round.

## Correction after the independent fact-check (31 December 2026)
The first cut asked "Then are they sending each other messages?" and later captioned "Not a secret message". The argument shown only rules out messages between people. The corrected cut asks "Then could Alice use hers to message Bob?" (3:11), adds the on-screen line "Whether something hidden links them is still debated." (3:23) and captions the recap "Can't send a message" (4:07). Nothing else changed.
