# The Glueball: sources and accuracy

Checked against the literature on 31 December 2026. "Protons" as a unit of weight means mass divided by the proton mass, 938.27 MeV.

## How settled is it?

- **Glueballs should exist: solid theory.** Quantum chromodynamics says gluons act on each other, and large computer calculations find glueballs when quarks are left out.
- **A particle near 2.37 GeV: strong evidence.** BESIII first reported it in 2011 and measured its spin and parity in 2024. One group (Dong and colleagues) argues that one of the channels, KKπ, does not need it.
- **It is mostly a glueball: a claim, disputed.** The BESIII paper is a preprint (arXiv 2607.20366, 22 July 2026; shown at the ICHEP conference in August 2026). We found no peer-reviewed version by 31 December 2026. Two replies that disagree have been published in Physics Letters B.

The dots on the "How settled is it?" card are our own summary, not a published score.

## Numbers in the film

| In the film | Value | Source |
|---|---|---|
| J/ψ particles | (10,087 ± 44) million | BESIII, arXiv 2607.20366 |
| X(2370) weight, 2.5 protons (2.51) | 2359 +13/−14 MeV | BESIII combined value, arXiv 2605.26495 (Chinese Physics C 50, 2026) |
| Life, 4 trillionths of a trillionth of a second; light goes 0.7 proton widths | width 170 +44/−29 MeV; ħ/width = 3.9×10⁻²⁴ s; 1.16 fm (0.92 to 1.40 fm over the error range); proton width 2 × 0.841 = 1.68 fm | same; proton charge radius from CODATA |
| Predicted weight, about 2.5 to 3 protons | 2.3 to 3.0 GeV, that is 2.45 to 3.2 protons, for the lightest glueball with spin 0 and odd parity | range quoted in arXiv 2607.20366; one calculation in it: 2.395 ± 0.014 GeV, Gui and others, arXiv 1906.03666. A 2026 study with one kind of quark, arXiv 2612.14556, gives 2.59 ± 0.13 GeV. See "Predicted weights" below |
| Bar chart | counts read from the vector drawing of Fig. 1(c) of the 2024 paper; every point lands on a whole number to within 0.006 | BESIII, Phys. Rev. Lett. 132, 181901 (arXiv 2312.05324): J/ψ → γ K⁰ₛ K⁰ₛ η′ with K⁰ₛK⁰ₛ mass below 1.1 GeV |
| Clue 1: 3.6, 3.4, under 0.11 | 3.57, 3.37 and < 0.11 per million J/ψ, for breakup into light plus φ | BESIII, Phys. Rev. D 111, 052011 (2025), as used in arXiv 2607.20366 |
| Clue 2: the four busy lanes | 3.25 : 3.2 : 1.94 : 0.39 (KKπ, ππη, ππη′, KKη′) | arXiv 2607.20366, Table I |
| Clue 2: the empty lane | K*(892)K below 8.1 % of KKπ (90 % confidence), significance 0.1σ, so "under 1 for every 12" | arXiv 2607.20366 |
| Sigma pair, 2.54 protons | twice the Σ mass: 2379 to 2395 MeV, 2.54 to 2.55 protons | Particle Data Group masses |
| Far-right peak, "found in 1980" | the ηc, 2.984 GeV | Particle Data Group |

## The doubts shown

- Ben, Yang and Zou, Physics Letters B 884 (2027) 141250 (arXiv 2609.01342): a Sigma and an anti-Sigma bound together.
- Dong, Ji, Küßner and Meißner, Physics Letters B 884 (2027) 141182 (arXiv 2610.11937): overlapping bumps can weaken the K*K argument.
- Peng and Liu, arXiv 2611.24372: overlapping excited quark-antiquark particles; they urge caution. Not named in the film.
- **Predicted weights.** Most of the calculations behind the 2.3 to 3.0 GeV range leave quarks out; they give about 2.4 to 2.6 GeV. Early ones with quarks give a similar weight: 2.57 and 2.59 GeV (Sun and others, arXiv 1702.08174, heavy quarks) and 2.8 ± 0.2 GeV (Chen and others, arXiv 2111.11929, quarks at their real masses). They do not yet handle mixing fully and are not taken to an infinitely fine grid (review: Vadacchino, arXiv 2305.04869). The narration says the weight "comes from a simpler world, with no quarks in it", which is true of most of the predictions; the caption adds the rest. In the real world a glueball can mix with quark-antiquark particles of the same kind, and the share has not been measured.

## What is calculated

- **Magnetic field lines**: two uniformly magnetised bars, each end face divided into 25 magnetic charges, lines followed step by step. Lines are drawn only in five planes through the magnets.
- **Gluon field**: an SU(3) lattice calculation written for this film (`lattice.cpp`): Wilson action, β = 6.0, 24⁴ points, spacing about 0.093 fm, no quarks. Smoothed with the gradient flow to t = 1.0 (in lattice units, about 0.26 fm). The picture shows energy density in one snapshot; the movement runs through its 24 time slices. Checks: average plaquette 0.5935 (published 0.5937); t²E reaches 0.3 near t = 3.06, against about 3.1 to 3.2 expected from published values.
- **The two dying-ripple curves** are exp(−mt/ħ) for 2.5 protons and for 1 proton. The ripple in the block is a drawing on top of the real field: this film did not calculate a glueball weight. In the real method "time" is the computer's imaginary time, which makes a wave die away instead of oscillate.
- **Breakups in the detector**: J/ψ → γX, X → K⁰ₛK⁰ₛη′ down to pions and photons, with exact relativistic kinematics, evenly spread directions, and tracks bent by a 1 tesla field. Energy and momentum balance in every event. The stacked energies are as seen moving along with X, where they add up to its mass times c² exactly.

## Simplifications

- Nobody has seen the shape of a glueball. The tangle is a drawing. So are the strands for gluons, the clear shells and the colours.
- "Light ignores light": light does scatter off light very weakly through quantum effects (seen at the Large Hadron Collider). It is far too weak to matter here.
- "Made of nothing but force" and "no matter inside" mean no quarks as permanent parts. Quark pairs can appear for an instant.
- "A single gluon has no mass": true in the theory; a gluon can't be taken out and put on a scale.
- "Everything else turns into pure glue": in this kind of J/ψ breakup, the charm quark and its opposite vanish into one photon and two gluons. Most J/ψ breakups go another way (mainly three gluons).
- The magnetic lump flying apart shows that an ordinary field without magnets or currents spreads at the speed of light. Its shape is a drawing.
- Quark-built particles "usually play favorites": some, such as the η′, have almost no favorite, which is one reason the argument is not proof.
- The blinking balls in clue 1 are a drawing. On average they blink in proportion to the measured numbers, but the speed of blinking is chosen for the eye.
- Clue 1 compares breakups into light plus φ. In the other kind BESIII measured, light plus ω, η(1405) also shines (3.54 per million), but X(1835) does not show up either (under 0.11); X(2370) is under 0.04. The makeup of the two shining particles is itself debated.
- The first ideas about glueballs date from 1972 to 1975 (Fritzsch and Gell-Mann; Fritzsch and Minkowski). We know those papers from later reviews and did not open them.

## Corrections

- 1 January 2027, after an independent fact-check: the caption at 3:39 said that all the predictions come from a world of glue only. It now says most do, and that early calculations with quarks give a similar weight. Three source captions were made more exact (clue 1, and the year of the two replies). Voice and sound are unchanged.
