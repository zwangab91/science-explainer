# Quantum Computing: sources and accuracy notes

## What was calculated, not drawn by eye
- **The 64-box search.** Six qubits were simulated gate by gate (`phys.py`). Every wave height and percentage on screen comes from that run. The chance of finding the prize goes 1.6%, 13%, 34%, 59%, 82%, 96%, 99.7% over six rounds, and falls to 0.007% after twelve (shown as 0.01%). The right wave grows 2.94 times in the first round ("almost three times taller").
- **One by one.** Opening boxes in random order takes 32.5 tries on average for 64 boxes, and about 500,000 for a million.
- **A million boxes.** The best number of rounds is 785. 735 already gives more than 99%.
- **Quantum coins.** Each flip is the Hadamard step used in real machines. One flip gives 50/50. Two flips with no look in between give heads with certainty, because the two routes to tails are +1/2 and -1/2. Looking in between brings back 50/50.
- **The rhythm.** The remainders of 1, 2, 4, 8... after dividing by 21 repeat every 6 steps (1, 2, 4, 8, 16, 11). The final spikes are the exact output probabilities for a 128-value register. From the rhythm 6: 2x2x2 = 8, and 8-1 = 7 and 8+1 = 9 share the factors 7 and 3 with 21.

## Sources
- The search method: Grover 1996 (arXiv quant-ph/9605043). Success after any number of rounds: Boyer, Brassard, Hoyer and Tapp (quant-ph/9605034).
- No quantum method can beat this square-root speed-up when all you can do is check: Bennett, Bernstein, Brassard and Vazirani (quant-ph/9701001).
- Splitting numbers into factors: Shor (quant-ph/9508027).
- Google 2024 error correction: "Quantum error correction below the surface code threshold" (arXiv 2408.13687; Nature). 101 qubits, 0.143% error per cycle, errors cut by 2.14 with each step up in size, on a 105-qubit chip.
- Error per step: Quantinuum's 98-qubit Helios (arXiv 2511.05465) has two-qubit fidelity of about 99.92%, roughly one slip per 1,000 steps. Some small systems report better.
- Size of a code-breaking machine: Gidney 2025 (arXiv 2505.15917), under a million qubits, under a week, with billions of basic steps. 2026 estimates range from about 100,000 qubits (arXiv 2602.11457) down to about 23,000 of a special type (Alice & Bob, October 2026). All are estimates for machines that do not exist yet.

## Checked on 31 December 2026
- News in November and December 2026 included rumours that AI had found a fast ordinary way to factor. Nothing public shows this. An 896-bit number was factored in September 2026 with known methods; 2048-bit numbers remain out of reach. The film therefore says only that security "relies on that problem being hard".

## Simplifications to know about
- "Wave height" is the quantum amplitude. The chance is the height squared.
- The spreading ripples during "mix" are an illustration. The heights before and after are exact.
- A spinning coin in a glass-like bubble stands for a qubit in a blend. A real qubit is not a coin that is secretly heads or tails.
- "Every single time" describes a perfect machine. Real ones slip occasionally, as the film says later.
- "Six checks" counts uses of the check. The film's machine needs a check it can run on a blend. It cannot open 64 physical boxes.
- The refrigerator is a generic model of the type used for superconducting chips. Other quantum computers use trapped ions, atoms or light.
- The error bar for the smallest team (17 qubits) is drawn by applying the same factor of 2.14 again. The other two come from the paper's own numbers. The film's largest grid shows 97 qubits; Google used 101, four of them for clean-up.
- The digits behind the padlock are a 617-digit number made for the film, not a real key.
- The film does not settle what the waves "really are". Physicists still disagree on that.
