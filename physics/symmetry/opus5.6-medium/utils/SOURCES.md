# Symmetry and generalized symmetries: sources, derivations and limits

**Friend version.** A symmetry is a change that changes nothing, and it protects something you can count. Ordinary symmetry counts dots in a bag. Generalized symmetry counts lines through a hoop. Light is the ripple you get because the line version is hidden in empty space.

## Claims and sources
| In the video | What the literature says | Source |
|---|---|---|
| Symmetries can act on lines and sheets, not only dots | "A q-form global symmetry is a global symmetry for which the charged operators are of space-time dimension q"; the charge is measured on a surface of codimension q+1. In 3D space that means a bag for dots, a hoop's film for lines, a thread for sheets | Gaiotto, Kapustin, Seiberg, Willett, [arXiv:1412.5148](https://arxiv.org/abs/1412.5148) (Dec 2014, JHEP 2015) |
| Light is the wave that goes with the hidden line symmetry | "the photon is the Goldstone boson of these two symmetries"; a broken continuous higher-form symmetry "necessarily results in a gapless mode" | [1412.5148](https://arxiv.org/abs/1412.5148) sec. 5.1; Hofman and Iqbal, [arXiv:1802.09512](https://arxiv.org/abs/1802.09512) |
| In a superconductor the symmetry is no longer hidden and the free ripple is gone | "The unbroken phase is the superconducting phase, where the photon has short-ranged correlations" | McGreevy, [arXiv:2204.03045](https://arxiv.org/abs/2204.03045) sec. 2.4 |
| Lines are squeezed into separate, equal threads | Flux is "collimated into a tensionful Abrikosov-Nielsen-Olesen vortex"; each carries one flux quantum h/2e | [1802.09512](https://arxiv.org/abs/1802.09512) |
| We have pictures of the threads | Single vortices imaged in NbSe2 at 4 K | [cond-mat/0104280](https://arxiv.org/abs/cond-mat/0104280) |
| Every smooth symmetry protects a quantity; time gives energy, place gives momentum | Noether, "Invariante Variationsprobleme" (1918), for laws that follow from an action | [English translation](https://arxiv.org/abs/physics/0503066); energy and momentum cases in [arXiv:1609.02038](https://arxiv.org/abs/1609.02038) |
| Turning every electron's dial together protects electric charge | The conserved current "is associated to the invariance of the Dirac Lagrangian under the global phase shift", and its charge "is identified with the electric charge" | Alvarez-Gaume and Vazquez-Mozo, [hep-th/0510040](https://arxiv.org/abs/hep-th/0510040) |
| As far as anyone has found, magnetic lines never end | "To date there have been no confirmed observations of exotic particles possessing magnetic charge" | [Particle Data Group review, 2024](https://ccwww.kek.jp/pdg/2024/reviews/rpp2024-rev-mag-monopole-searches.pdf) |
| Faraday, 1846 | "Thoughts on Ray-vibrations": lines of force as the seat of radiation's vibrations; "the shadow of a speculation" | [text of the letter](https://pwg.gsfc.nasa.gov/Electric/wfarad1846.html) |

## What is computed, scene by scene
- **Collisions.** Elastic, equal masses, impulse along the line of centres. Momentum and energy match before and after to 1e-13.
- **Pendulum.** Full nonlinear equation, not the small-swing shortcut. The two bars are its actual kinetic and potential energy; their sum drifts by 1e-12.
- **Bag and hoop counts.** Measured from the moving geometry, never typed in. Sampled every 0.35 s: bag 8 in and 8 out; film 7 at every bulge and wobble, then 8 only after a line crosses the rim.
- **Magnet.** Field of a uniformly magnetized cylinder (stacked current loops, elliptic integrals). The cut magnet is two such cylinders moved apart.
- **Lines through the hoop.** Traced through a uniform field plus six weak electromagnetic waves, an exact solution of Maxwell's equations in vacuum. The extra line enters because the field strengthens and the lines crowd together.
- **Light ripple.** Uniform field B0 plus a wave b(z - ct) at right angles to it. The field lines are then exactly y = y0 + xi(z - ct), with xi' = b/B0. The numerical check of the wave equation agrees to 1e-10.
- **Compass needles.** 1,380 coupled rotors, I d2(theta)/dt2 = J sum sin(theta_j - theta_i). They start hot and random, are cooled, and choose a direction by themselves. The wave is the same equation driven from one edge. The final picture was rotated as a whole, which the symmetry allows, and playback speed varies. This run was picked from 45 random starts because it was the only one that aligned fully in the time available; the others were still partly disordered.
- **Superconductor.** London equations for a triangular vortex lattice in a slab, matched to vacuum above and below, with the penetration depth shrinking on cooling. Divergence-free to 1e-5, continuous across the surface, and flux per cell is constant at every height.
- **Snowflake.** Reiter-type crystal-growth simulation on a hexagonal grid.

## Simplifications to know about
- "Hidden" means spontaneously broken. "Dial" means a phase.
- "They never end" is worded "as far as anyone has ever found", because no magnetic monopole has been observed.
- Noether's theorem as stated applies to laws that follow from an action principle.
- The needles are a finite sheet. An infinite two-dimensional sheet cannot stay perfectly aligned at any temperature above zero (Mermin-Wagner).
- The threads need a type II superconductor in a magnetic field, which is why the line says "certain materials". The London model does not resolve the vortex core.
- Real snowflakes are only roughly six-fold symmetric.
- Sizes, speeds and colors are chosen for visibility. The soap film, the bag, the dials, the small lines in the three-part comparison and the sheets are drawings of ideas, not physical simulations.

## Script
- `0:03` Look at this snowflake.
- `0:04` Now, blink.
- `0:07` While your eyes were shut, I did something to it. Can you tell what?
- `0:11` I turned it, one sixth of the way around. And it looks exactly the same.
- `0:16` That trick is one of the deepest ideas in physics. It tells us what can never be created, or destroyed. And lately, it has given us a surprising new reason why light exists.
- `0:29` A symmetry is a change that changes nothing.
- `0:32` A snowflake has a handful. A perfect ring has endlessly many. Turn it by any amount you like.
- `0:38` But the symmetries that matter most aren't in shapes. They're in the laws of nature.
- `0:43` Crash two balls together here.
- `0:45` Or over there.
- `0:47` Or next Tuesday.
- `0:48` Same rules. Same crash.
- `0:51` In 1918, the mathematician Emmy Noether proved something astonishing. Every smooth symmetry in the laws of nature protects a quantity that never changes.
- `1:02` The laws are the same today as tomorrow, so energy is conserved.
- `1:06` They're the same here as over there, so momentum is conserved.
- `1:10` And there's a stranger one. Imagine every electron carries a hidden dial. Turn all the dials together, by the same amount, and nothing you can measure changes. That symmetry protects electric charge.
- `1:23` And that means you can count it. Put a bag around some electrons.
- `1:27` Stretch the bag. Squash it. The count stays the same.
- `1:31` Until one actually crosses the skin.
- `1:34` For most of a century, that was the picture. Symmetry was a story about dots. About particles.
- `1:40` But nature isn't only made of dots.
- `1:43` Around every magnet run magnetic lines. And as far as anyone has ever found, they never end.
- `1:50` Cut the magnet in half, and you don't get a loose end. You just get two magnets.
- `1:55` So a bag can't count them. Every line that goes in, comes back out. The total is always zero.
- `2:01` To count lines, you need a hoop. Stretch a soap film across it, and count the lines that poke through.
- `2:08` Now blow on the film. It bulges. It wobbles. And the count doesn't change.
- `2:13` It can only change if a line crosses the rim.
- `2:16` Sound familiar? It's a number protected by a symmetry. Only now, the hidden dial doesn't belong to a dot. It belongs to a whole line.
- `2:25` In 2014, four physicists gave this idea a name. Generalized symmetry.
- `2:31` Dots in a bag. Lines through a hoop. Even sheets, along a thread. A whole ladder of symmetries, and we had mostly been standing on the bottom rung.
- `2:41` So what does it buy us? Well, symmetries can hide.
- `2:44` Picture a field of tiny compass needles. The rules don't favor any direction. But the needles line up, and pick one. The symmetry is still there. It's just hidden.
- `2:55` And when a smooth symmetry hides, nature gives you a gift. A slow, rolling wave that costs almost nothing to make.
- `3:02` Now do the same with lines. In empty space, the symmetry of magnetic lines is hidden too. So there has to be a wave. A ripple, running through the lines themselves.
- `3:13` And you already know it. You're looking at it right now.
- `3:17` That ripple is light.
- `3:20` In 1846, Michael Faraday guessed that light might be a trembling in lines of force. He called it the shadow of a speculation. Now, that shadow has a shape.
- `3:32` You can even bring the symmetry out of hiding. Chill certain materials until they superconduct. Inside, that free ripple is gone. And the magnetic lines get squeezed into separate threads, each carrying exactly the same amount.
- `3:45` We have pictures of them. You can count them, one by one.
- `3:49` So here it is, for a friend. A symmetry is a change that changes nothing. And it protects something you can count.
- `3:56` Ordinary symmetry counts dots in a bag. Generalized symmetry counts lines through a hoop.
- `4:03` Now, blink.
- `4:05` Did anything change?
