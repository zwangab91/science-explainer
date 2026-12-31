# Fact-check: Quantum Computing

**Film:** `quantum-computing/Quantum Computing.mp4` (4:23). Checked 31 December 2026 by a fresh Claude that did not make the film.

## Verdict

**No correction needed.** The film avoids the most common mistake ("it tries every answer at once") and explains the right idea in its place. I recalculated every percentage shown, and all are right. Two statements about the state of the field will date quickly (see below).

## Real errors

None found.

## Acceptable simplifications (no change needed)

- **2:30 to 2:35, counter during the over-running rounds.** The round number ticks up when a round starts, and the percentage changes when it ends. A paused frame can therefore show "Round 12, 6.6%" when 6.6% is the result of round 11. The sequence settles correctly on round 12, 0.01%.
- **0:06, thirty-two tries against six.** The exact average is 32.5. The six are checks, followed by one look with a 99.7% chance of success. The comparison is fair.
- **The boxes.** A real search needs a check that the quantum computer can run on the whole blend. Physical boxes would not allow that. The film says "it can check" and moves on, which is fine for a picture.
- **2:56, "just a few kinds of problem".** Researchers list more than a few algorithms, but the message (not a faster computer for everything) is right.
- **3:52, "each time the team grew, the errors fell by about half".** This was a test of storing information, not of calculating. "It's a real step" does not overclaim.
- **3:17, internet security.** Much of it now relies on a related problem, elliptic curves, which the same quantum method also breaks.

## Statements that will date

- **4:00, on screen: "latest estimates run from tens of thousands to about a million".** Correct on 31 December 2026: 22,593 special "cat" qubits (Alice & Bob, October 2026), under 100,000 (the Pinnacle design, February 2026), under a million (Gidney, May 2025).
- **3:59, "today's machines are still far too small".** Correct today. The largest gate-based machines have about 1,100 to 1,200 qubits, and Google's chip, shown for comparison, has 105.

## Could not verify

- I read the Alice & Bob estimate through [two](https://thequantuminsider.com/2026/10/29/alice-bob-22593-qubits-break-rsa-2048/) [news reports](https://thequantuminsider.com/2026/12/18/alice-bob-reduces-logical-qubits-rsa-2048-factoring/), not the paper itself.

## What I checked and recalculated

| Claim | Result |
|---|---|
| Flip quantum coins twice, all heads | Right. Two flips undo each other: the two routes to tails have opposite signs and cancel. |
| Search of 64 boxes, by round: 1.6, 13, 34, 59, 82, 96, 99.7% | Recalculated: 1.6, 13.5, 34.4, 59.1, 81.6, 96.4, 99.7%. |
| "Almost three times taller" after round one | 2.94 times. The wrong boxes shrink to 0.94. |
| Round 7: 91%. Round 12: 0.01% | 90.7% and 0.007%. At round 12 the other waves hang upside down, as drawn. |
| A million boxes: half a million tries, against fewer than eight hundred | 500,000 and 785. |
| Rhythm example: remainders for 21 and the spikes | Powers of 2 leave 1, 2, 4, 8, 16, 11 and repeat every six. The six spikes have the right positions and heights. |
| "Slips about once in a thousand steps" | Quantinuum's Helios: two-qubit errors of 7.9 in 10,000 ([paper](https://arxiv.org/abs/2511.05465)). |
| "Billions of steps" to break the codes | About 5.5 to 6.6 billion of the costliest steps in total, in current designs ([report](https://thequantuminsider.com/2026/12/18/alice-bob-reduces-logical-qubits-rsa-2048-factoring/)). |
| Google 2024, errors fall by about half | Factor of 2.14 ± 0.02 for each step up in size ([paper](https://arxiv.org/abs/2408.13687)). |
| Under a million qubits | [Gidney 2025](https://arxiv.org/abs/2505.15917). Under 100,000: [Pinnacle](https://arxiv.org/abs/2602.11457). |
| Largest machines | [Hardware tracker](https://qdaycountdown.com/trackers/quantum-hardware/), reviewed October 2026. |
| Chip colder than outer space, about 0.01 degrees above absolute zero | IBM's fridges run below 0.015 kelvin, against 2.7 kelvin for deep space ([report](https://www.engadget.com/2292950/how-quantum-computer-stays-running-extreme-cold)). |
| New codes already being rolled out | First US standards published 13 August 2024, and already in use on the web then ([Cloudflare](https://blog.cloudflare.com/nists-first-post-quantum-standards)). |
