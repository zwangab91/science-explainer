# Quantum fluctuations film: science notes

31 December 2026

Every claim in the film rests on a derivation or a published source,
listed here. The last table says which pictures are computed and which
are illustration.

## The idea in one sentence

Even in its state of lowest energy, a quantum system has a spread of
possible measurement results. That spread is the quantum fluctuation.
Nothing is rattling: the state itself is steady.

## Derivations

### Why a marble in a bowl cannot be exactly still at the bottom

Position and momentum obey the uncertainty relation. For a mass m in a
bowl of frequency ω, the energy is bounded below:

$$\Delta x\text{ }\Delta p \geq \frac{\hslash}{2},\text{\quad\quad}E \geq \frac{\hslash^{2}}{8m\text{ }\Delta x^{2}} + \frac{1}{2}m\omega^{2}\Delta x^{2}$$

The minimum is not at zero spread:

$$\Delta x_{0} = \sqrt{\frac{\hslash}{2m\omega}},\text{\quad\quad}E_{0} = \frac{1}{2}\hslash\omega$$

A numerical solution of the Schrödinger equation gives energy levels
0.500, 1.500 and 2.500 ħω, and a spread of 0.7071 against the exact
1/√2. For a 5 gram marble at 1 Hz the spread is 4 × 10⁻¹⁷ m, about a
twentieth of a proton’s radius. That is why the film says a real marble
is still “as far as anyone can tell”.

### Why the cloud is steady but the answers differ

A state of definite energy changes only by an overall phase, so its
probability cloud does not move:

$$|\psi_{0}(x,t)|^{2} = |\psi_{0}(x,0)|^{2} = \frac{1}{\sqrt{2\pi}\text{ }\Delta x_{0}}\text{ }e^{- x^{2}/2\Delta x_{0}^{2}}$$

The 600 dots in the film are independent draws from this curve, from one
fixed random seed, with no selection.

### Why empty space does the same

Split the electromagnetic field into ripples of wavenumber k. Each
ripple obeys the equation of a marble in a bowl with ω = c\|k\|, so each
has its own lowest-energy spread. Adding up one component of the
electric field, averaged over a Gaussian patch of radius a, gives:

$$\langle E^{2}\rangle = \int_{}^{}\frac{d^{3}k}{(2\pi)^{3}}\text{ }\frac{\hslash ck}{2\varepsilon_{0}}\left( 1 - \frac{k_{i}^{2}}{k^{2}} \right)e^{- k^{2}a^{2}} = \frac{\hslash c}{12\pi^{2}\varepsilon_{0}a^{4}}$$

The typical field therefore grows as 1/a². It is about 5,500 volts per
meter for a 1 µm patch and 88,000 for a 0.25 µm patch. The film’s zoom
shows this growth to scale. The simulated fields match the formula
within 3% in each snapshot, and the growth over a 4× zoom came out at
16.3 against the exact 16.

## Claims and sources

| Claim in the film                                                           | Basis                                                                                                                        | Caveat kept                                                                         |
|-----------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------|
| Helium stays liquid at everyday pressure, and quantum spread is part of why | [Boninsegni and co-workers](https://arxiv.org/abs/1203.4447)                                                                 | Bose statistics also matters, so the film says the spread “helps”                   |
| Vacuum fluctuations were sampled directly in 2015                           | [Riek and co-workers, Science 350, 420](https://doi.org/10.1126/science.aac9788); [theory](https://arxiv.org/abs/1508.06953) | The scene is a schematic of the method                                              |
| Particles “borrowing energy” is a cartoon                                   | The vacuum is a state of definite, lowest energy; see also [this 2026 analysis](https://arxiv.org/abs/2603.27468)            | The analysis defends a limited version of the time and energy argument              |
| LIGO squeezes the vacuum and detects up to 65% more neutron-star collisions | [Ganapathy and co-workers, Physical Review X 13, 041021](https://doi.org/10.1103/PhysRevX.13.041021)                         | The 65% is for neutron stars at best; black-hole detections rise by up to about 40% |
| Early quantum fluctuations may have seeded galaxies                         | [Planck 2018, constraints on inflation](https://arxiv.org/abs/1807.06211)                                                    | Said as “our leading theory” and “if that theory is right”                          |
| Spots in the oldest light differ by a few parts in 100,000                  | Computed from Planck 2018 values: 3.9 × 10⁻⁵ typical variation                                                               | None                                                                                |

Related laboratory evidence, not mentioned in the film: a [silica bead
of about 10⁸ atoms cooled to its quantum ground
state](https://arxiv.org/abs/1911.04406), and [images of vacuum
fluctuations of a field in an ultracold
gas](https://arxiv.org/abs/2608.20311) (a 2026 preprint).

## What is computed and what is illustration

| Scene                                   | Status                                                                                                                                                                                               |
|-----------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Box and needle                          | Illustration. The needle’s size of swing is not to scale.                                                                                                                                            |
| Cloud, repeated looks, bell curve       | Computed ground state and random draws. The bowl is a drawing of the trap.                                                                                                                           |
| Squeezing position against motion       | Computed. The product of the two widths stays constant.                                                                                                                                              |
| Argon and helium jars                   | Illustration. Atom motion is exaggerated. Argon’s 87 K boiling and 84 K freezing points are real.                                                                                                    |
| Ripples and springs                     | Computed waves, all travelling at one speed.                                                                                                                                                         |
| Landscapes of empty space, and the zoom | Computed electric field. Height stands for field strength, not for space bending.                                                                                                                    |
| Laser sampling, LIGO signal             | Schematic. The noise reduction drawn is the measured factor of 1.9 at LIGO Livingston.                                                                                                               |
| Oldest light                            | Simulated sky from the standard model of cosmology, not the actual Planck map. Colors are stretched.                                                                                                 |
| Threads of matter                       | Gravity simulation: 2 million particles, 480 million light-years across. Large-scale growth matches theory within 2.4%. Early contrast is boosted, and the starting grid is blurred, for visibility. |
| Galaxies                                | Illustration.                                                                                                                                                                                        |
