# Entropy and the Arrow of Time: sources and accuracy notes

## What was calculated or simulated
| On screen | How it was obtained |
|---|---|
| Falling and breaking egg | Rolling off the edge and free fall solved from Newton's laws (24 cm bench, impact near 2.2 m/s). The break is a fluid and solid simulation (material point method, 72,000 particles): white as a viscous fluid, yolk as a soft gel, shell as rigid pieces. The backward shots are the same frames in reverse order. |
| Two atoms colliding | Equal masses, repulsive force, energy conserved to 0.003%. The "backward" film is the same path reversed. |
| Four and 100 atoms in a box | Molecular dynamics of soft disks with the Levesque-Verlet integer method, which can be reversed exactly. |
| "They all go home" | Reversing every velocity returned all 100 atoms to the exact starting integers, with no rounding error. |
| One nudged atom | One atom was moved by one millionth of its width at the reversal. After about 3 simulated seconds two thirds of the atoms were off course by more than their own radius, and after 5 seconds all were. |
| Dots turning red | Measured distance from the exact rewind path. |
| Blue arrows on the egg | Velocities from the egg simulation, reversed. |
| Galaxies forming | Gravity simulation of 2.1 million particles in an expanding box 110 Mpc/h wide. Backward shots play it in reverse. |

## Numbers
- Four atoms, left or right: 2^4 = 16 arrangements, grouped 1, 4, 6, 4, 1. In a 3,000 second test run the four atoms were all on the left 5.9% of the time (1 in 16 is 6.25%).
- 100 atoms split evenly: C(100,50) = 100,891,344,545,564,193,334,812,497,256, about 10^29.
- Chance that all 100 are on the left: 1 in 2^100, about 1 in 1.27 x 10^30. A billion checks a second for 13.8 billion years is about 4.4 x 10^26 checks, so the expected count is about 0.0003. This treats each check as independent and ignores the atoms' size, which would make crowding rarer still.

## Simplifications to know about
- Entropy is the logarithm of the number of ways (S = k log W). The narration says entropy "measures" that count; the formula is on screen.
- Left or right counts position only. A full count also includes speeds.
- The rule that the laws work equally well backward has a known exception in the weak nuclear force (seen directly by BaBar in 2012). It does not explain the everyday arrow of time. The film says so on screen.
- The egg simulation treats egg white and yolk as continuous material, not atoms. The crack pattern was laid out beforehand, with smaller pieces near the impact.
- "Smooth is the rare way to begin" is the standard view (Penrose, Lebowitz). How to define the entropy of gravity itself is still debated; see Wallace. Most of the entropy gain comes from the heat released and, above all, from black holes.
- Why the universe began in such a state is an open question, as the film says.
- The hen, wheat field, Sun, gas cloud and the "tidy and mess" dot map are illustrations, not simulations.

## Sources
- J. Lebowitz, review of how irreversible behavior arises from reversible laws (1996): https://arxiv.org/pdf/cond-mat/9605183
- D. Levesque and L. Verlet, Molecular dynamics and time reversibility, J. Stat. Phys. 72, 519 (1993): https://link.springer.com/article/10.1007/BF01048022
- D. Wallace, Gravity, Entropy, and Cosmology: in Search of Clarity: https://arxiv.org/abs/0907.0659
- C. Egan and C. Lineweaver, A Larger Estimate of the Entropy of the Universe: https://arxiv.org/abs/0909.3983
- S. Carroll, Time-Reversal Violation Is Not the "Arrow of Time": https://www.discovermagazine.com/time-reversal-violation-is-not-the-arrow-of-time-27059
- BaBar result summary, Physics (APS): https://physics.aps.org/articles/pdf/10.1103/Physics.5.129
