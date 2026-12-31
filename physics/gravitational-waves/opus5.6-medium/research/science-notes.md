# Gravitational waves video: sources and derivations

31 December 2026

Every number spoken in the film comes from a published source or a
calculation below. The orbits, ripples and signal are computed from
those equations, and each place where the picture departs from reality
is listed at the end.

## What the narration claims, and why it holds

| Line in the film                                      | Basis                                                                                                                                                                                                                            |
|-------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| The opening is the sound of two black holes colliding | The last 0.17 s of the published waveform for GW150914, slowed about 11 times and raised in pitch ([LIGO Figure 1 data](https://github.com/gwastro/gw150914_investigation), [discovery paper](https://arxiv.org/abs/1602.03837)) |
| More than a billion years, before animals             | Redshift 0.09 (+0.03, −0.04) gives a light travel time of 1.2 billion years, using the cosmology in the [properties paper](https://arxiv.org/abs/1602.03840). The low end of the range is 0.7 billion                            |
| A fifth of a second                                   | The signal swept from 35 to 250 Hz in 0.2 s ([discovery paper](https://arxiv.org/abs/1602.03837))                                                                                                                                |
| A human hair over 40 trillion km                      | Peak strain 1.0 × 10⁻²¹ times 4.02 × 10¹³ km to Proxima Centauri is 0.04 mm                                                                                                                                                      |
| Each about 30 Suns, and three Suns of mass gone       | 36 and 29 solar masses before, 62 after, 3.0 ± 0.5 radiated ([discovery paper](https://arxiv.org/abs/1602.03837))                                                                                                                |
| More power than the light of all the stars            | Peak 3.6 × 10⁴⁹ W. LIGO’s [science summary](https://www.ligo.org/science/Publication-GW150914/) says more than ten times all starlight in the observable universe; other estimates reach 50 times. The film draws 12             |
| Louisiana first, Washington 0.007 s later             | Measured delay 6.9 ms (+0.5, −0.4) ([discovery paper](https://arxiv.org/abs/1602.03837))                                                                                                                                         |
| Hundreds caught since                                 | 390 events in the GWTC-5.0 catalog; 267 pass the stricter cut in its [population study](https://arxiv.org/abs/2605.27226)                                                                                                        |
| Two black holes have just collided somewhere          | 27 to 49 mergers per cubic gigaparsec per year ([population study](https://arxiv.org/abs/2605.27226)). Extrapolated to redshift 1.5, that is roughly one every 20 minutes                                                        |

## How the orbits and ripples are computed

Units are G = c = 1, with lengths and times in total mass M. For 65
Suns, one M is 96 km or 0.32 ms.

1.  A ripple comes from the changing mass quadrupole, not from a single
    shaken mass, because momentum is conserved. That is why the film
    shows two stars passing each other.

$$h_{ij} = \frac{2}{r}\text{ }{\ddot{Q}}_{ij}(t - r)$$

2.  On the flat sheet, the drawn ripple is the stretch around the source
    minus the stretch up and down. For two bodies in a circle it gives a
    two-armed spiral at twice the orbital frequency.

$$h_{+} \propto \frac{{\ddot{Q}}_{\phi\phi} - {\ddot{Q}}_{zz}}{r} \propto \frac{1}{s\text{ }r}\cos 2(\phi - \varphi_{orb})$$

3.  The energy carried away shrinks the orbit. With η = m₁m₂/M² = 0.247,
    separation s and time to merger τ:

$$\frac{ds}{dt} = - \frac{64}{5}\frac{\eta}{s^{3}},\text{\quad}s = \left( \frac{256}{5}\eta\tau \right)^{1/4},\text{\quad}\omega = s^{- 3/2},\text{\quad}\varphi = - \frac{s^{5/2}}{32\text{ }\eta}$$

4.  After the merger, the ripple rings down at the final black hole’s
    own tone. For spin 0.67 that is Mω = 0.53 with damping 0.08 ([Berti,
    Cardoso and Will](https://arxiv.org/abs/gr-qc/0512160), Table II).

5.  The two passing stars follow a Newtonian hyperbolic orbit,
    integrated step by step, and their ripple uses formula 1 with the
    delay r/c.

The [basic physics paper](https://arxiv.org/abs/1608.01940) from the
LIGO and Virgo collaborations derives formulas 1 to 3 the same way.

## Checks against published results

| Check                                                                    | Computed here | Published           |
|--------------------------------------------------------------------------|---------------|---------------------|
| Wave frequency 60 to 90 ms before the peak                               | 47 Hz         | 45 Hz               |
| Wave frequency 10 to 20 ms before the peak                               | 82 Hz         | 67 Hz               |
| Arrival delay for a source in the southern sky (RA 7.4 h, Dec −73°)      | 7.0 ms        | 6.9 ms (+0.5, −0.4) |
| Size of a single black hole’s shadow (impact parameter in horizon radii) | 2.55 to 2.56  | 2.598, exact        |
| Mass equivalent of 3 Suns                                                | 5.4 × 10⁴⁷ J  | 5.3 × 10⁴⁷ J        |

The orbit formula is the leading approximation, so it runs fast close to
the merger. The opening sound and the signal scenes therefore use the
published waveform, not the formula. All other sounds, including the
chirp in the final plunge, are sound design.

## Where the picture departs from reality

- **Stretching is hugely exaggerated**, by about 4 × 10²⁰ for the ring
  of beads. The film says so and counts down to actual size.

- **Black hole images bend light as two separate, non-spinning black
  holes added together**, frozen at each instant. An exact image needs a
  full computer solution of Einstein’s equations, as in [Bohn et al.
  2015](https://arxiv.org/abs/1410.7775). The film shows the same main
  features: two shadows, thin “eyebrow” shadows and rings.

- **The colored ripples around the black holes are added** so they can
  be seen. Amber is stretch, cyan is squeeze.

- **The sheet is a flat slice of three-dimensional space.** Its dips and
  ripple heights are exaggerated, and ripples fade slightly slower than
  1/r near the center so they stay visible. The two-star scene is not to
  scale.

- **Black hole scenes are slowed**, by 28 times in the spiral scene and
  by other amounts elsewhere.

- **The LIGO drawing is simplified.** The laser is infrared, the arms
  are 4 km, and the real mirrors moved by a few thousandths of a
  proton’s width. The light bounces about 300 times in the real arms.

- **“Stretches space” is one valid way to say it.** The laser’s own
  wavelength does not cancel the effect, because each trip of the light
  is far shorter than the gravitational wave, so its wavelength barely
  changes ([Faraoni 2007](https://arxiv.org/abs/gr-qc/0702079) does the
  calculation).

- **Galaxies, stars and the human figure are illustrations**, not
  catalog data.
