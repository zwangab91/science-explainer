# Quantum Spin (the Stern–Gerlach experiment): sources and accuracy notes

## Sources
- W. Gerlach & O. Stern, "Der experimentelle Nachweis der Richtungsquantelung im Magnetfeld", Z. Phys. 9, 349 (1922). https://link.springer.com/article/10.1007/BF01326983 (read through the histories below, not directly)
- B. Friedrich & D. Herschbach, "Stern and Gerlach: How a Bad Cigar Helped Reorient Atomic Physics", Physics Today (2003). Set-up, cigar story and its 2002 re-enactment, and the late link to spin. https://physicstoday.aip.org/features/stern-and-gerlach-how-a-bad-cigar-helped-reorient-atomic-physics
- H. Schmidt-Böcking et al., "The Stern-Gerlach Experiment Revisited" (2016). Geometry, the original plate images. https://arxiv.org/abs/1609.09311
- S. Pakvasa, "The Stern-Gerlach Experiment and the Electron Spin" (2018). Orbit interpretation, 1925 spin proposal, 1927 recognition. https://arxiv.org/abs/1805.09412
- "Electron Spin or 'Classically Non-Describable Two-Valuedness'". Goudsmit and Uhlenbeck's own footnote that the surface speed would greatly exceed that of light. https://arxiv.org/abs/0710.3128
- Einstein–de Haas effect (1915); about 96% of iron's magnetism is electron spin. https://en.wikipedia.org/wiki/Einstein%E2%80%93de_Haas_effect

## Calculated for the film (phys.py)
| Shown | Calculation |
|---|---|
| Field lines between ridge and groove | Laplace's equation solved between two iron pole faces of the drawn shape |
| The smear and the lip-shaped split | 3 million silver atoms from a 1,050 °C oven through that field: 3.5 cm magnet, 10 T/cm at the beam, 0.8 mm wide slit. Smear: tilts spread evenly over all directions. Split: only fully up or fully down |
| Gap of the split | 0.12 mm between peaks. Histories quote about 0.1 to 0.2 mm |
| Atoms wobble about 3 billion times a second | 2 × Bohr magneton × 0.1 T / h = 2.8 GHz |
| Surface at 171 × light speed | Solid ball, spin ħ/2, radius 2.82 fm: 5ħ/(4mr). A hollow shell gives 103, and using √3/2 ħ gives 297, so "more than a hundred" holds each way |
| Iron wire turns about 13° a second | Reversing saturated iron (1.71 × 10⁶ A/m, g′ = 1.92) in a wire 0.3 mm thick. Air and thread friction left out |
| Odds in the chain of magnets | cos²(angle/2): all, half and half, half and half |

## Simplifications, and points a specialist may raise
- In 1922 the splitting was read as proof of Bohr's orbit theory. The link to electron spin was made only around 1927.
- The cigar story is Stern's own recollection, told decades later, and belongs to an early run. In it the smoke brought out only a trace of the beam, not the split, and the film shows it that way. It says "the story goes". The trace is drawn as a plain slit image. Later plates were developed with a photographic process.
- The split was first seen by Gerlach in the night of 7 to 8 February 1922, after a round opening was exchanged for a slit. Stern had moved to Rostock in October 1921. An earlier run, on 4 November 1921, showed only a broadening. The film therefore dates the start in Frankfurt to 1921 and the split to February 1922.
- "One famous clue": unexplained splittings of spectral lines came earlier, and Compton had suggested a spinning electron in 1921.
- The plate image is a calculation, not the historical photograph. The exact pole dimensions are assumed, and the calculated field at the beam (about 0.9 T for that gradient) is higher than the 0.1 T quoted in the histories. The shape is the point: lines that part in the middle, where the field is most uneven, and meet at the ends.
- The apparatus is enlarged, its vacuum vessel is left out, and the splitting is hugely exaggerated.
- "Pull on each end" is the classical picture of a small magnet. Atoms also carry angular momentum, so in a field they wobble like tops and keep their tilt, instead of swinging round like a compass needle. That is why the classical expectation is a smear.
- The chain of magnets is the standard textbook sequence and is drawn as a calculation, not as a 1922 result.
- "An atom can't hold both answers at once" is the statement of standard quantum theory. Bohm's version words this differently but predicts the same counts.
- "Nothing is actually turning" means no solid surface or little ball turns. Spin is genuine angular momentum. Some physicists (for example C. Sebens) argue that it can be pictured as a circulation in the electron's field.
- "Only two answers" holds for an electron, along any one chosen direction. Particles with larger spin have more.
- The glowing swirl is a symbol for the built-in twist.
- MRI uses the spin of hydrogen nuclei (protons), not electrons. Only a few in a million extra line up; all are drawn aligned for clarity.
