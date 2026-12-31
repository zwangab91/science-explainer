# What if I stood on a neutron star? Sources, derivations and simplifications

The star in the film has 1.4 times the Sun's mass and a radius of 12 km, a standard textbook case. Everything about the sky, the star seen from outside and the squeezed star is computed from the exact paths of light in Einstein's theory for a non-spinning ball (the Schwarzschild solution). The film's renderer was compared with a separate calculation (`src/physics.py`, `src/verify.py`): 19 of 19 checks agree.

| In the film | Basis |
|---|---|
| More matter than the Sun, about 24 km wide | 1.4 Suns, 12 km radius. Miller, "What We Have Learned from NICER About Neutron Star Radii", *Annu. Rev. Nucl. Part. Sci.* 76, 1 (2026), arXiv:2609.36169, collects the measurements. Central values for stars near 1.4 Suns run from about 10.3 to 14.1 km, and two analyses of the same pulsar (J0437-4715) give 11.4 and 14.1 km, so "about" matters. See also Riley et al. 2019, arXiv:1912.05705, and Choudhury et al. 2024, arXiv:2407.06789. |
| Teaspoon weighs about two billion tons | 5 ml at the star's average density, 3.8e17 kg per cubic metre, is 1.9 billion tonnes of mass. |
| Gravity 160 billion times Earth's | GM/R² divided by sqrt(1 - rs/R) = 1.6e12 m/s². |
| Coin lands in a millionth of a second, like a ton of TNT | From 1 m: 1.12 microseconds, about 1,800 km/s. A 2.5 g coin carries 4.0e9 joules, or 0.95 tons of TNT. |
| Mountains probably under a centimeter | Gittins and Andersson, *MNRAS* 507, 116 (2021), arXiv:2105.06493. |
| A star on the true horizon appears 20 degrees up | Exact light path. It arrives from 20.06 degrees above the horizontal. |
| You see three quarters of the sky | Light arrives from up to 120.6 degrees from overhead, which is 75.5% of the sky. For radii of 11.4 to 13 km the answer is 77% to 73%. The method agrees with Nemiroff, *Am. J. Phys.* 61, 619 (1993), arXiv:astro-ph/9312003. |
| Both poles visible from far away | The same light paths in reverse: 75.5% of the surface is visible. |
| Hot spot stays in view at the back; space station telescope | NASA's NICER, 2017 to 2026. The method is described in Miller 2026, section 5. NASA has ended NICER's science operations, so the narration uses the past tense: [NASA, 16 December 2026](https://www.nasa.gov/blogs/spacestation/2026/12/16/x-ray-telescope-ends-operations-crew-works-science-and-spacesuits/). |
| Ten years there, more than twelve at home | Clock ratio 1/sqrt(1 - rs/R) = 1.235, so 12.35 years. |
| Light circles the star at about half the size | Circular light orbit at 1.5 rs = 6.2 km radius, against 12 km. |
| No real star we know of is that small | Measured radii are far above this. Not letting sound outrun light inside the star also requires a radius above about 2.83 GM/c², while the light orbit is at 3 GM/c²: Lattimer and Prakash 2007; Chen and Piekarewicz 2015, arXiv:1505.07436. |
| Ground curls up like a bowl, sky shrinks to a dot, if something holds the ground still | Sky half-angle is 74, 33 and 15 degrees at 1.3, 1.05 and 1.01 rs. |

## Simplifications
- The visitor is indestructible. The film leaves out the lethal heat, X-rays and magnetic field.
- The ground's look is an artist's choice, dimmed so that the stars show, as the narration says. Gravity makes the sky bluer and brighter from down there. The colour shift is included, and it is strong in the squeezed-star shot. The extra brightness is evened out, as a camera's exposure would do.
- The sky is Earth's own night sky, borrowed so that the comparison is fair. The viewpoint is chosen so that the Milky Way lies along the horizon.
- The star turns slowly, once in 76 seconds, like the real pulsar PSR J0901-4046 (Caleb et al. 2022, arXiv:2206.01346). Most neutron stars spin much faster, which would blur the sky and slightly change the light paths. The turning is stopped while the bending is demonstrated.
- The side-on diagram uses true light paths, but the person is drawn enormously too large. Drawing curved space on a flat screen shifts the drawn arrival angle by about 2 degrees.
- The bending slider is a teaching device: it changes the strength of gravity, which no real star can do.
- The hot spot shines equally in all directions, a simplification of real hot spots.
- In the squeezed-star scene the ground is held still at each size, which is only imagined. The narration and an on-screen caption say so. A star this heavy cannot hold itself up below a radius of 9/8 rs, which is 9.3 km across (Buchdahl's limit; see arXiv:1810.07137). The sky at that size is still a circle reaching 50 degrees from overhead. A real star would then collapse in about 11 microseconds on the ground's own clock, and someone riding the ground down would still see sky out to about 82 degrees from overhead when crossing the edge of the black hole (`src/collapse.py`). So a real visitor would not see the sky close to a dot.
- Seeing the back of your own head would work only in principle, because light on that orbit is unstable.

## Credits
Sky: ESO/S. Brunier, CC BY 4.0, with two planets removed and its darkest areas smoothed in the squeezed-star and black hole shots, plus stars from the HYG catalogue. Voice: Kokoro, a synthetic voice. Music and pictures were made for this film.
