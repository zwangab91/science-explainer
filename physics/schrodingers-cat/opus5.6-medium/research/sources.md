# Schrödinger's Cat: sources, derivations and simplifications

Numbers come from `source/phys/verify.py`; its output is in `source/phys/results.txt`.

| In the film | Basis |
|---|---|
| Steel box, radioactive speck, detector, hammer, poison, one hour, equal odds, 1935 | Schrödinger, *Naturwissenschaften* 23, 807 (1935); English translation by J. D. Trimmer, *Proc. Am. Philos. Soc.* 124, 323 (1980). He introduces it as one of the "quite ridiculous cases". |
| Atom's blend moving from 100/0 to 50/50 over an hour | P(not decayed) = 2^(-t/1 h), which follows from equal odds at one hour. The green rings are the outgoing spherical wave that Schrödinger's paper describes for the emitted particle. |
| Stripes for two paths, one smooth smear for one or the other | Every dot is drawn at random from the computed pattern: abs(ψ1+ψ2)² for both paths, abs(ψ1)²+abs(ψ2)² for one or the other. The formula was checked against a direct numerical Fresnel integral (difference about 1e-15). |
| Gas makes the stripes fade | Contrast falls as exp(-p/p0): Hornberger et al., *Phys. Rev. Lett.* 90, 160401 (2003), arXiv:quant-ph/0303093. C70 molecules. One collision is enough to destroy the coherence. |
| Hundreds of millions of billions of air hits per billionth of a second | Kinetic theory: n·v/4 = 2.9e27 per m² per second at 20 °C. A 4 kg cat has about 0.25 m² of skin (Meeh's formula), giving 7e17 hits per nanosecond. |
| Body heat alone gives the cat away | Black-body photon rate near 305 K: about 1e22 infrared photons per second from the cat, peak wavelength 9.5 µm. |
| Decoherence solves half the puzzle | Schlosshauer, *Rev. Mod. Phys.* 76, 1267 (2005), arXiv:quant-ph/0312059, and *Phys. Rep.* 831, 1 (2019), arXiv:1911.06282: it removes interference but does not explain why a single outcome occurs. |
| More than 7,000 metal atoms, 2026 | Pedalino et al., "Probing quantum mechanics with nanoparticle matter-wave interferometry", *Nature* 649, 866 (2026), doi 10.1038/s41586-025-09917-9. Details were read in the preprint, arXiv:2507.21211: sodium clusters about 8 nm wide, over 170,000 daltons, spread over more than ten times their diameter, light gratings of 133 nm period. |

## Simplifications
- The two see-through cats and their moving stripes are a drawing of "equal parts of both". Nobody could see this.
- "The cat is both" is what the equations say if nothing disturbs the box. The last third of the film explains why a real box is never undisturbed.
- "Both paths play a part" is worded so that it holds in every mainstream interpretation of quantum theory.
- The two-opening wall stands in for the Vienna experiment, which used three gratings. The wavelength is exaggerated so that the stripes are visible.
- Air molecules are drawn hugely enlarged, slowed down and far fewer than in reality.
- The film shows two answers to the open question, collapse and many worlds. Others exist, such as pilot-wave theory.
