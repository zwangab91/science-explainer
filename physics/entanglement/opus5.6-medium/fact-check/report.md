# Fact-check: Entanglement and Bell's theorem

**Film:** `entanglement/entanglement-bells-theorem.mp4` (4:26). Checked 31 December 2026 by a fresh Claude that did not make the film.

## Verdict

**One correction needed.** The game, the proof, the angles, the experiments and every number are right. One step of the argument is misleading: the film asks whether the particles send each other messages, and answers with an argument that only shows that *people* can't use them to send messages.

## Real errors

### 1. "Not a secret message" claims more than the argument shows

- **Where:** 3:11 to 3:25 (narration), and the caption at about 4:07 to 4:09.
- **What is said and shown:** "Then are they sending each other messages? Look at Bob's answers alone. They're coin tosses, no matter what Alice does. (...) So nobody can use it to send even a single word." The recap then shows two captions one after the other: "Not a secret plan" and "Not a secret message".
- **Why it is misleading:** That Bob's answers stay 50/50 proves that Alice can't *use* the pair to signal. It does not prove that nothing hidden passes between the particles. There is a working counterexample: in the de Broglie-Bohm theory, one particle is influenced instantly by what happens to the other, all the quantum predictions come out the same, and still nobody can send a signal. Bell's theorem excludes the secret plan. It does not exclude a hidden faster-than-light influence, and some physicists think it points to one. A viewer will leave thinking that both have been ruled out equally firmly. This also clashes with the film's own line at 4:13, "What that says about reality, physicists still debate."
- **Sources (opened):** Stanford Encyclopedia of Philosophy, [Bell's Theorem](https://plato.stanford.edu/entries/bell-theorem/): the de Broglie-Bohm theory "violates PI but does not permit superluminal signalling" (PI means that one side's results do not depend on the other side's setting). Same encyclopedia, [Bohmian Mechanics](https://plato.stanford.edu/entries/qm-bohm/): the theory is "manifestly nonlocal", yet "we can't use them to send instantaneous messages".
- **Suggested fix:**
  - Caption at 4:07: change "Not a secret message" to **"Can't send a message"**. The narration there ("they can't be used to send messages") is already right.
  - Narration at 3:11: change the question to **"Then could Alice use hers to send Bob a message?"** The rest of the passage then answers exactly what was asked.
  - Optional, if there is room after 3:25: "Whether something hidden links them is still argued about."

## Acceptable simplifications (no change needed)

- **3:05, "That is Bell's theorem. John Bell found the first version in 1964."** The 75% game is the 1969 version by Clauser, Horne, Shimony and Holt. "First version" covers this honestly.
- **4:20, "Nature wins eighty-five."** This is the quantum limit. The two experiments shown scored 80% and 75.9%, as the film says. A photon experiment has got within a hair of the limit: S = 2.82759 ± 0.00051, which is a score of 85.34% ([Poh et al. 2015](https://arxiv.org/abs/1506.01865v2)). That test was not loophole-free.
- **3:45 and 3:52, "Could that be luck? About a four percent chance."** Strictly, it is the chance that the best plan would do this well. The on-screen text at 3:46 says it correctly.
- **2:02, answers match every time in the same direction.** True for the pair used here, for all directions in the plane of the dial.
- **0:13 and 3:03, "no plan beats seventy-five".** True as a long-run average, which "expect to win" conveys. The proof assumes that the questions are random, and the film says so.

## Could not verify

Nothing of substance.

## What I checked and recalculated

| Claim | Result |
|---|---|
| Best plan 75%, no plan wins all four | Right. Checked all 16 plans and every tick on screen: 8 win three of four, 8 win one of four. |
| Quantum best, 85% | cos²(π/8) = 85.36%. Matches [Cleve et al.](https://arxiv.org/abs/quant-ph/0404076), which also gives the 3/4. |
| Match rates 85% at 45°, 15% at 135°; dial readouts 96% at 23°, 16% at 132° | cos²(angle/2) gives 85.4, 14.6, 96.0 and 16.5%. |
| Detector directions | Three pairs 45° apart, red and red 135° apart. |
| Light needs more than a second to the Moon | About 1.26 s from surface to surface. |
| Sample list at 3:18 to 3:25 | 13 wins of 15, every mark correct. |
| Delft 2015: over 1 km, 245 rounds, 196 wins, 4% | Paper: 1,280 m, 245 trials, k = 196, p = 0.039 ([Hensen et al.](https://arxiv.org/abs/1508.05949)). My own binomial tail: 0.0391. |
| "Finished each round before light could cross" | 0.48 + 3.7 = 4.18 µs, against 4.27 µs for light. The on-screen bars are right. |
| Zurich 2023: 1,048,576 rounds, 75.9%, more than a hundred zeros | Paper: 2²⁰ trials, S = 2.0747 ± 0.0033, p below 10⁻¹⁰⁸ ([Storz et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC10172133/)). 1/2 + S/8 = 75.93%. My own tail estimate: 10⁻¹⁰⁸·⁵. The number on screen has 107 zeros after the point and ends in a 1, which is right. |
