# Casimir effect film: derivation and claim check

31 December 2026

The film’s central result, a pressure of π²ħc/240a⁴ between perfect
mirrors, was re-derived and checked numerically. Each factual claim was
compared with published papers. The first cut had four weak points,
listed below and corrected.

## Derivation

Between perfect mirrors a distance a apart, the wavenumber across the
gap must be nπ/a. Outside, it can take any value. The energy per area is
the sum over allowed waves minus the same count with no restriction:

$$\frac{E(a)}{A} = \frac{\hslash c\text{ }\pi^{2}}{4a^{3}}\left\lbrack \frac{1}{2}F(0) + \sum_{n = 1}^{\infty}F(n) - \int_{0}^{\infty}F(n)\text{ }dn \right\rbrack,\text{\quad\quad}F(n) = \int_{n^{2}}^{\infty}\sqrt{u}\text{\;}f(u)\text{ }du$$

Here f is any smooth cutoff at very high frequency, where real metal
turns transparent. The Euler–Maclaurin formula with F′′′(0) = −4 makes
the bracket −1/180, whatever the cutoff:

$$\frac{E}{A} = - \frac{\pi^{2}\hslash c}{720\text{ }a^{3}}\text{\quad} \Rightarrow \text{\quad}P = \frac{\pi^{2}\hslash c}{240\text{ }a^{4}}$$

Three different cutoff shapes were summed numerically. Each approached
the exact value, to within 0.5% at the finest setting.

## Why the outside wins

The common line “fewer waves inside, so less push” is incomplete. In a
mirror cavity, waves that fit push harder than their outside partners,
and the sizes in between push less. [Genet, Lambrecht and
Reynaud](https://arxiv.org/abs/quant-ph/0210174v2) describe the force as
the balance of these two.

For mirrors with 90% amplitude reflectivity and waves straight across
the gap, the inside push is 9.5 times the outside push at a perfect fit.
It is 0.1 times midway between fits, and the average over a full cycle
is exactly 1. Weighting by energy leaves a small net push inward. The
film now says this.

## Numbers shown for gold

Pressures use the Lifshitz formula at zero temperature with published
optical data for gold.

| Gap    | Perfect mirrors | Smooth gold  | Gold ÷ perfect | Shown in the film               |
|--------|-----------------|--------------|----------------|---------------------------------|
| 100 µm | 1.3 × 10⁻¹¹ Pa  | not computed |                | practically nothing             |
| 100 nm | 13.0 Pa         | 6.0 Pa       | 0.46           | about 8 sheets of 80 g/m² paper |
| 10 nm  | 130,000 Pa      | 15,500 Pa    | 0.12           | about 1/7 of an atmosphere      |

[Lambrecht and
Reynaud](https://ar5iv.labs.arxiv.org/html/quant-ph/9907105) give 0.48
for gold at 100 nm and 0.81 at 500 nm. This calculation gives 0.46 and
0.79. The 10 nm value was not checked against a published figure, and it
ignores surface roughness.

## What changed after the check

| First cut                                         | Problem                                                     | Now                                                                 |
|---------------------------------------------------|-------------------------------------------------------------|---------------------------------------------------------------------|
| The outside wins because waves are missing inside | Ignores that waves that fit push harder                     | Two sides almost cancel; the outside wins by a whisker              |
| 17 sheets of paper, one full atmosphere           | True only for perfect mirrors                               | Values for real gold                                                |
| The 1997 experiment matched theory to 5%          | Two errors were later found, and the 5% figure was disputed | “A clear force, close to the prediction”; 1% credited to later work |
| Wave speeds chosen for looks                      | Light’s frequency is proportional to its wavenumber         | Animations follow that rule                                         |

## Claims and sources

| Claim                                                                                                      | Source                                                                                        |
|------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------|
| Flat plate on a torsion pendulum, curved lens brought to about 0.6 µm                                      | [Lamoreaux 1997](https://www.mit.edu/%7Ekardar/research/seminars/Casimir/PRL-Lamoreaux.pdf)   |
| Later corrections to that experiment                                                                       | [Bordag, Mohideen and Mostepanenko 2001, section 6.3](https://arxiv.org/pdf/quant-ph/0106045) |
| Agreement of about 1%, at the closest separation                                                           | [Harris, Chen and Mohideen 2000](https://arxiv.org/abs/quant-ph/0005088)                      |
| The same force follows from charges and currents in the plates, so it does not prove vacuum energy is real | [Jaffe 2005](https://arxiv.org/abs/hep-th/0503158)                                            |
| An ideal thin hollow sphere is pushed outward (Boyer 1968)                                                 | [Kenneth and Klich 2006](https://arxiv.org/pdf/quant-ph/0601011)                              |
| Tiny machine parts can stick together                                                                      | [Buks and Roukes 2001](https://ar5iv.labs.arxiv.org/html/cond-mat/0008051)                    |

Kenneth and Klich also prove that two mirror-image halves of a sphere
attract. The outward push applies to the whole sphere only.

## Simplifications that remain

- The side view shows only waves running straight across the gap. Real
  waves travel at every angle, and the derivation includes them.

- Wave heights are not to scale, and the film says so on screen.

- “Trembling” is the usual picture of quantum uncertainty in the field,
  not motion you could film.

- The torsion pendulum is shown turning. In the experiment, feedback
  held it still and the correction voltage gave the force.

- The gold values assume zero temperature. Warmth matters more at gaps
  of several micrometers.
