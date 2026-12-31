# Life as a molecule: science note

Dec 31, 2026

The molecules in the film move the way physics says they should: every
shake, collision, escape and catch comes from a molecular dynamics
simulation, not from an animator. The colours, lighting and glow are
invented, because a molecule is far too small to be seen with light.

## What is simulated and what is drawn

| On screen                                        | Status                                                                                                                                                       |
|--------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Motion inside the tea                            | Simulated: 1,769 water molecules at 90 °C                                                                                                                    |
| The escape from the surface                      | Simulated: one molecule evaporated on its own during the run. Nothing pushed it                                                                              |
| Flight through air and the bounce                | Simulated: 555 nitrogen, oxygen and water molecules at 1 atmosphere and 17 °C                                                                                |
| Landing on ice, and the shaking crystal          | Simulated: 1,287 water molecules at −23 °C. The arriving molecules were launched at the surface at about 500 m/s                                             |
| Colours, light, glow, “grip” lines               | Drawn. In the crowd and in ice, the lines appear only where the simulation has a hydrogen bond. The close-up that introduces the molecule is an illustration |
| Tea cup, steam, window, snow crystal, light wave | Drawn to illustrate scale and setting                                                                                                                        |

## Simulations and checks

The simulated water matches theory and measurement closely enough to
support every number spoken in the film.

All runs used the open-source engine OpenMM. Liquid water used the
[TIP4P/2005](https://docta.ucm.es/entities/publication/761987a4-bdd9-480b-82f2-b4e8b618b782)
force field and ice used its companion TIP4P/Ice, both rigid four-point
water models. The liquid sequence shown was recorded with no thermostat,
so energy was conserved and nothing but neighbours pushed the escaping
molecule.

| Quantity                               | In the simulation | Expected                                                                                                       |
|----------------------------------------|-------------------|----------------------------------------------------------------------------------------------------------------|
| Mean speed in the liquid, 90 °C        | 652 m/s           | 653 m/s from the Maxwell–Boltzmann formula                                                                     |
| Mean speed of water vapour, 17 °C      | 583 m/s           | 584 m/s from the same formula                                                                                  |
| Density of the liquid                  | 0.950 g/cm³       | about 0.965 g/cm³ for real water                                                                               |
| Distance to nearest neighbours, liquid | 0.278 nm          | about 0.28 nm                                                                                                  |
| Hydrogen bonds per molecule, liquid    | 3.3               | between 3 and 4                                                                                                |
| Time a hydrogen bond survives unbroken | 0.4 ps            | about 0.1 ps at 100 °C to 1 ps at 0 °C ([Chaplin](https://water.lsbu.ac.uk/water/water_hydrogen_bonding.html)) |
| Angle between neighbours in ice        | 109.0°            | 109.5° for a perfect tetrahedron                                                                               |
| Vibration of molecules in ice          | 0.047 nm          | not zero, and far below the 0.28 nm spacing                                                                    |

One picosecond (ps) is a trillionth of a second.

These checks caught a real error. The first water run had one charge
site in the wrong place, which made the water too sticky. That run was
thrown away, and the liquid and ice were simulated again. The molecule’s
dipole moment now comes out at 2.305 debye, the published value for the
model.

## Spoken claims and where they come from

Each number in the narration follows from a short calculation, a
simulation result or a published paper.

| Narration                                           | Basis                                                                                                                                                                                                       |
|-----------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| “Trillions of times, every second”                  | A molecule in liquid water is always within reach of about four neighbours and is jostled on a sub-picosecond timescale, so more than 10¹² times a second                                                   |
| “Ten times closer … eight times over”               | This is the camera’s zoom. The view narrows from about 24 cm across to about 1.9 nm across: 0.24 m ÷ 1.9 nm ≈ 1.3 × 10⁸. A 1.7 m person shrinking to 0.28 nm would need almost ten steps of ten (6 × 10⁹)   |
| One light wave is “about two thousand times longer” | 550 nm (green light) ÷ 0.28 nm ≈ 1,960                                                                                                                                                                      |
| “About six hundred and fifty metres a second”       | Mean thermal speed √(8kT/πm) for water at 90 °C = 653 m/s. It depends on temperature and mass only, so it is the same in liquid and vapour                                                                  |
| “Nearly twice the speed of sound in air”            | 653 ÷ 343 ≈ 1.9                                                                                                                                                                                             |
| Grips break “within about a trillionth of a second” | 0.4 ps here. Published lifetimes run from about 0.1 to 1 ps between 100 °C and 0 °C                                                                                                                         |
| “A single molecule is never hot or cold”            | Temperature is defined by the spread of energies over many molecules                                                                                                                                        |
| “A fast neighbour gives you exactly the right kick” | [Nagata and colleagues, 2015](https://mpip-mainz.mpg.de/50198/PM2015-26) found this collision mechanism. The molecule in our run shows it too                                                               |
| Evaporation “cools your tea”                        | Leaving costs energy, so molecules handed more than average leave, and the rest keep less                                                                                                                   |
| “About ten body lengths away” in air                | One molecule per 40 nm³ at 1 atmosphere gives a typical spacing of 3.4 nm ≈ 12 widths                                                                                                                       |
| “A few hundred body lengths” between hits           | Kinetic theory gives 98–126 nm ≈ 350–450 widths                                                                                                                                                             |
| “Billions of times a second”                        | 583 m/s ÷ about 100 nm ≈ 6 billion per second                                                                                                                                                               |
| Ice has a “loose, restless skin”                    | [Sánchez and colleagues, 2017](https://pmc.ncbi.nlm.nih.gov/articles/PMC5240679/): the outer layer is already molten well below 0 °C. In our run about 58% of the top layer moved, and none of the interior |
| “Rings of six”                                      | The crystal structure of ordinary ice (ice Ih)                                                                                                                                                              |

## Simplifications

None of these changes the explanation, but a careful viewer may ask
about them.

- **Classical molecules.** The models are rigid and follow Newton’s
  laws. Quantum blurring of the hydrogens is left out.

- **“Same molecule, every time.”** In real water, hydrogens hop between
  neighbours about every thousandth of a second. That is billions of
  times longer than the moments shown, but over a whole journey from cup
  to window you would swap hydrogens many times.

- **One character, several simulations.** Tea, air and ice are separate
  runs. Inside the tea, one molecule plays “you” in the crowd and
  another plays the one that escapes.

- **Atoms are drawn smaller than their real size**, so that you can see
  past the nearest neighbours.

- **Speeds are slowed by different amounts.** The slowdown is written on
  screen: between 3 and 6 trillion times in liquid and ice, 280 billion
  times in air.

- **A jump in time.** Growing a crystal around you takes far longer than
  a simulation can cover. The film cuts from the surface to deep inside
  the ice, and says so on screen.

- **The bounce in air was chosen.** It comes from the simulation, but a
  nearly head-on hit was picked because it reads clearly.

- **Steam and snow crystal.** Both are stylised, and the crystal is
  larger than a typical one.

## Sources

- Abascal and Vega, 2005: [the TIP4P/2005 water
  model](https://docta.ucm.es/entities/publication/761987a4-bdd9-480b-82f2-b4e8b618b782)

- Varilly and Chandler, 2012: [Water evaporation, a transition path
  sampling study](https://arxiv.org/abs/1210.3158). Escaping needs no
  extra barrier beyond the grip itself

- Nagata and colleagues, Physical Review Letters 115, 236102, 2015: [how
  a fast neighbour ejects a
  molecule](https://mpip-mainz.mpg.de/50198/PM2015-26) (institute
  summary)

- Starr, Nielsen and Stanley, 1998: [Fast and slow dynamics of hydrogen
  bonds in liquid water](https://arxiv.org/abs/cond-mat/9811120)

- Chaplin: [Hydrogen bonding in
  water](https://water.lsbu.ac.uk/water/water_hydrogen_bonding.html)

- Sánchez and colleagues, PNAS, 2017: [melting of the outer layers of
  ice](https://pmc.ncbi.nlm.nih.gov/articles/PMC5240679/)

- [Mean free path of
  air](https://ar.copernicus.org/articles/3/231/2025), Aerosol Research,
  2025
