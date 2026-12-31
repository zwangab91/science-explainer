# What you would see near light speed: the physics behind the film

31 December 2026

The sky crowds forward and turns blue. Then starlight gives way to
glowing interstellar dust, and finally to the afterglow of the Big Bang,
which dominates above about 99.9998% of light speed.

## Derivation from special relativity

Four results follow from boosting a photon’s energy and momentum into
the ship’s frame. Here β = v/c, γ = 1/√(1 − β²), and θ is the angle of a
star from the direction of flight, seen at rest.

**1. The sky crowds forward (aberration).** A photon arriving from angle
θ has momentum components −E cos θ along the flight direction and −E sin
θ across it. The Lorentz transformation mixes energy with the first and
leaves the second alone, so the ship sees the star at θ′:

$$\cos\theta^{\prime} = \frac{\cos\theta + \beta}{1 + \beta\cos\theta}$$

A star directly off the side (θ = 90°) appears at 60° at 50% of light
speed, 26° at 90%, and 2.6° at 99.9%.

**2. Colors shift (Doppler).** The same transformation of the energy
gives the factor D by which every frequency is multiplied:

$$D = \gamma\text{ }(1 + \beta\cos\theta)$$

Straight ahead D approaches 2γ. Straight behind it approaches 1/(2γ).

**3. Brightness changes.** The number of photons per unit of phase space
is the same for all observers, so spectral radiance divided by frequency
cubed is invariant:

$$I_{\nu^{\prime}}^{\prime}(\nu^{\prime}) = D^{3}\text{ }I_{\nu}(\nu^{\prime}/D),\text{\quad\quad}d\Omega^{\prime} = d\Omega/D^{2}$$

**4. Heat glow stays heat glow.** Put a blackbody spectrum into result 3
and it comes out as a blackbody at temperature D × T. For the cosmic
background, seen at angle θ′ from dead ahead:

$$T(\theta^{\prime}) = \frac{2.725\text{~}K}{\gamma\text{ }(1 - \beta\cos\theta^{\prime})}$$

At γ = 1,000 (99.99995% of light speed) the center reaches 5,451 K. The
Sun’s surface is about 5,770 K.

## What is visible at each speed

Three sources take turns dominating the view ahead. Each figure is the
total visible brightness of that source over the whole sky, as an
astronomical magnitude: lower is brighter, and 5 steps is a factor of
100. For scale, the full Moon is −12.7 and the Sun from Earth is −26.7.

| Speed (% of light speed) | γ     | Starlight | Interstellar dust | Big Bang afterglow | Naked-eye stars |
|--------------------------|-------|-----------|-------------------|--------------------|-----------------|
| 0                        | 1     | −6.5      | invisible         | invisible          | 8,834           |
| 97.0                     | 4.1   | −7.6      | invisible         | invisible          | 29,083          |
| 99.90                    | 22    | −7.0      | 2.8               | invisible          | 17,639          |
| 99.98                    | 50    | −6.4      | −11.1             | invisible          | 10,851          |
| 99.995                   | 100   | −5.9      | −16.0             | invisible          | 6,535           |
| 99.9998                  | 500   | −4.5      | −18.0             | −17.1              | 1,703           |
| 99.99995                 | 1,000 | −3.9      | −17.7             | −21.4              | 935             |

Naked-eye stars are those brighter than magnitude 6.5, over the whole
sky. The count ignores glare.

The dust result is robust. Varying the assumed dust temperature from 17
K to 22 K moves the speed at which dust overtakes starlight only between
99.95% and 99.98%. Dust passes the full Moon between 99.981% and
99.991%. The afterglow passes the dust at about 99.9998% in every case.

## Claims in the film

| Claim                                                              | Basis                                                                                              | Limit                                                                       |
|--------------------------------------------------------------------|----------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------|
| Stars do not streak past; the sky slides forward                   | Result 1                                                                                           | Nearby stars would drift over years of travel, which the film does not show |
| Orion shrinks as you speed up toward it                            | Result 1: angles ahead shrink by 1/D                                                               | A snapshot at each speed from the Sun’s position                            |
| At 90% the Big Dipper swings into view; at 99.9% the Scorpion does | Result 1 applied to catalogue positions                                                            | True for a ship aimed at Orion                                              |
| Running into rain is like flying into starlight                    | Analogy                                                                                            | Rain follows ordinary velocity addition; light follows result 1             |
| You see the backs of buildings already passed                      | Result 1 applied to every light ray                                                                | Light is imagined slow, and color and brightness changes are switched off   |
| Ahead turns blue-white; behind reddens, then goes black            | Results 2 to 4                                                                                     | Stars are treated as blackbodies                                            |
| Dust glow takes over from starlight                                | Table above                                                                                        | Uses one average dust temperature                                           |
| The afterglow lights up almost as hot as the Sun’s surface         | Result 4                                                                                           | At 99.99995% of light speed                                                 |
| A 1,000-year trip takes 436, 141 or 1 year on your watch           | Earth time ÷ γ at 90%, 99% and 99.99995%                                                           | Constant speed, with speeding up and slowing down ignored                   |
| At light speed there is no view                                    | Elapsed time on the traveler’s clock tends to zero, and relativity defines no rest frame for light | A statement about the limit, since nothing with mass can reach it           |

## Tests of the simulation

All checks of the rendering code against independent calculations pass.

| Check                                                                                        | Error found | Limit set  |
|----------------------------------------------------------------------------------------------|-------------|------------|
| Position of 75 random stars, against an explicit Lorentz matrix                              | 0.001 pixel | 0.15 pixel |
| Solid angle shrinks as 1/D²                                                                  | 9 × 10⁻¹⁰   | 10⁻⁵       |
| Shifted blackbody brightness, against direct integration                                     | 0.13%       | 3%         |
| Afterglow and infrared background brightness                                                 | 0.8%        | 5%         |
| City light rays, against a street moving past a ship at rest with light travel time included | 2 × 10⁻¹³   | 10⁻⁹       |
| Finished city image at 60%, against the resting image remapped (1 − correlation)             | 0.004       | 0.05       |

Two results also match published work. The number of naked-eye stars
peaks at 97% of light speed here and in [Oikofuge’s
simulation](https://oikofuge.com/celestial-view-from-relativistic-starship-4/),
which uses a different star catalogue. The afterglow’s spectrum peaks
near 530 nm at γ ≈ 1,000, the value given in a [University of Leicester
student
paper](https://journals.le.ac.uk/ojs1/index.php/pst/article/view/2074).

One published figure does not match. Oikofuge puts the afterglow at
about magnitude −26, while this calculation gives −21.4 at γ = 1,000 and
−23.3 at γ = 2,000. The film quotes no magnitude, so nothing in it
depends on this.

## Assumptions and omissions

- **Brightness on screen is compressed.** The real range spans more than
  a factor of a million, so relative brightness between shots is not to
  scale. Positions and sizes are. Hues are lightly saturated, and the
  glare around bright points is drawn for effect.

- **Color is switched off in two sections.** The constellation and city
  scenes isolate geometry. The constellation scene says so on screen;
  the city scene is labeled only as a slow-light simulation.

- **Stars are blackbodies.** Their temperatures come from catalogue
  colors. Real spectra have lines and edges that this skips.

- **The Milky Way’s starlight is a model.** Its shape is approximated,
  then dimmed using the measured dust map. Individual stars down to
  magnitude 9.5 are real catalogue entries.

- **Dust has one temperature.** It uses the all-sky average of 19.7 K.
  Warmer dust exists, which would make the glow appear slightly earlier.

- **The microwave map is false color.** Real variations are about one
  part in 100,000, so contrast is boosted enormously. The map is NASA
  WMAP’s 94 GHz band at coarse resolution, and its bright band is our
  own galaxy.

- **Hazards are left out.** At these speeds, thin interstellar gas and
  dust would strike the ship as intense radiation. The film shows only
  what light would look like.

## Sources

**Read for this film**

- [McKinley and Doherty 1979, American Journal of
  Physics](https://aipp.silverchair-cdn.com/article-minimal/1051077):
  the starfield from a relativistic spaceship. Abstract only. It finds
  no “starbow”, which agrees with the simulation.

- [Yurtsever and Wilkinson 2015](https://arxiv.org/pdf/1503.05845): the
  cosmic background seen from a relativistic spacecraft, visible in red
  near γ ≈ 700, and the hazards of interstellar matter.

- [Fixsen 2009](https://ar5iv.labs.arxiv.org/html/0911.1955): cosmic
  background temperature, 2.72548 ± 0.00057 K.

- [Planck 2013 results XI](https://arxiv.org/pdf/1312.1300v5): average
  dust temperature 19.7 K, spectral index 1.62, and the conversion from
  dust reddening to emission.

- [Fixsen and others 1998](https://arxiv.org/abs/astro-ph/9803021): the
  far-infrared background.

- [Physics FAQ, UC
  Riverside](https://math.ucr.edu/home/baez/physics/Relativity/SR/Spaceship/spaceship.html):
  the view from a relativistic ship.

- [Relativistic Optics, University of
  Leicester](https://journals.le.ac.uk/ojs1/index.php/pst/article/view/2074):
  student journal, abstract only.

- [The Celestial View From A Relativistic Starship,
  Oikofuge](https://oikofuge.com/celestial-view-from-relativistic-starship-4/):
  an independent simulation. It notes that dust would become visible
  before the cosmic background.

**Data**

- Stars: [HYG
  Database](https://raw.githubusercontent.com/astronexus/HYG-Database/main/hyg/CURRENT/hygdata_v41.csv),
  99,049 stars used, CC BY-SA 4.0.

- Dust: Schlegel, Finkbeiner and Davis 1998 [reddening
  maps](https://github.com/kbarbary/sfddata).

- Microwaves: NASA WMAP seven-year W-band map, from the [healpy
  project’s copy](https://github.com/healpy/healpy).

**Relevant papers that could not be opened**

- [Terrell
  1959](https://www.semanticscholar.org/paper/Invisibility-of-the-Lorentz-Contraction-Terrell/61aaa191b76d5a803c0b3554719fd9ea2184b5fc)
  and Penrose 1959, on how fast objects look.

- [Weiskopf, Kraus and
  Ruder](https://dl.acm.org/doi/pdf/10.1145/336414.336459), on
  transforming brightness.

- [A trip to the end of the universe and the twin
  “paradox”](https://arxiv.org/html/physics/0612126.pdf).

The results these papers cover were derived and tested directly instead.
