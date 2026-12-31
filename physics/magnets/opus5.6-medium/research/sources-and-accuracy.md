# Magnets and Phase Transitions: sources and accuracy

## Claims and where they come from

| In the film | Evidence |
|---|---|
| Iron lets go of a magnet at about 770 °C | Curie temperature of iron 1,043 K (770 °C), quoted in [Hausoel et al., Nature Communications 2017](https://www.nature.com/articles/ncomms16062). Classroom version: [UC Santa Cruz physics demo](https://ucscphysicsdemo.sites.ucsc.edu/?p=2148) |
| The atoms are still tiny magnets after the nail falls | Same Nature Communications paper: iron's local magnetic moments survive above the Curie temperature |
| Each iron atom mostly feels its neighbors | [Igoshev et al., 2014](https://arxiv.org/abs/1411.1888): exchange in iron is mainly nearest-neighbor |
| One-axis magnets and fluids share the number 0.326 | [Pelissetto and Vicari review](https://arxiv.org/abs/cond-mat/0012164): theory 0.3265(3). Measured: 0.325(2) in a uniaxial magnet ([FeF₂](https://www.sciencedirect.com/science/article/abs/pii/0304885394904405)), 0.324(2) and 0.327(2) in fluids |
| Water belongs to the same family | [Study of fluids including water](https://arxiv.org/abs/cond-mat/0609482) |
| Iron itself follows a sister pattern, about 0.37 | Same review, Table 24: 0.367(5) measured in iron. Theory 0.3689(3), [Campostrini et al.](https://arxiv.org/abs/cond-mat/0110336) |
| Water's critical point: 374 °C, 218 atmospheres | 647.096 K and 22.064 MPa, [IAPWS-95 formulation, NIST](https://srd.nist.gov/jpcrdreprint/1.555926.pdf) |

Iron melts at 1,538 °C ([Royal Society of Chemistry](https://periodic-table.rsc.org/element/26/iron)).

## The simulations are real, and were checked

- **Heating curve** (flat Ising model, 450 × 450 atoms). Onsager and Yang's exact solution is the test. Up to 0.99 of the critical temperature the film's curve is within about 1.2% of it: for example 0.928 against 0.926, and 0.788 against 0.787. The curve crosses half height at 1.001 times the exact critical temperature.
- **Separate test runs** of the same code: energy per atom matched the exact value to about 0.1% at five temperatures.
- **The 14.7-million-atom picture** was made at the exact critical temperature. Its energy is −1.412 against −1.414 exact, and its short-range correlations match the known law to about 1%. I chose a sample with nearly equal gold and blue, which lowers its longest-range correlations.
- **3D version**: 128³ atoms at the accepted critical temperature (4.5115). The energy is within 0.6% of the literature value.

## Simplifications to know about

- The Ising model allows only up or down. Real iron atoms can point any way, so iron's own fall is a little less steep than the curve shown. The film says so on screen.
- Real magnetic domains are microscopic and shaped by stray magnetic fields as well as by neighbors. The patches on the nail are enlarged and labelled as such.
- Cooling does not always end in one color. Of the three cooling runs I finished, one reached a single color in the time shown and two still had large patches. The film shows the first one.
- When the picture is zoomed out past one atom per pixel, each pixel shows the local majority.
- The heating and cooling of the nail are sped up. The fall is slowed about four times, and labelled.
- The nail, torch and atoms are computer images, not footage. Atom sizes and jiggling are not to scale.

## Corrected after an independent fact-check (2026-12-31)

- **1:23 to 1:35, "Start hot".** The first version held a frame from the cooled simulation here, about 5% below the critical temperature. It now shows the simulated hot state (temperature 8 in model units, about 3.5 times critical), and cooling begins as the narrator says "cool it down".
- **Color of the hot nail.** It was too orange. It is now deep red, using the hue Planck's law gives for 600 to 770 °C. Its brightness is an artistic choice, like a camera exposure.
