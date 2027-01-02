# Rebuilding a film

The films are made by programs. The programs work out the physics, draw every frame, make the synthetic voice, compute the music and join it all with ffmpeg. **No video generation model was used**, so running the same programs gives the same film.

All 96 films have a complete rebuild package.

## How to do it

1. Open the film's `utils/` folder and download the package named there (mostly 20 to 100 MB). Check its SHA-256. Unpack it into a folder whose path has no spaces, because some packages don't handle them.
2. Use a Linux machine (Ubuntu 24.04, x86-64, 4 or more processor cores, 16 GB of memory). No graphics card is needed.
3. Follow `BUILD.md`. In most packages that means `bash setup.sh`, then `bash build.sh`. A film takes from 15 minutes to a few hours.

On an empty Ubuntu 24.04, for example a new container or virtual machine, first run [prepare-ubuntu.sh](prepare-ubuntu.sh) once as root. It installs the base tools that the cloud machines which made the films already had: Python 3.13.18, Node.js 22.24.0, ffmpeg, and the libraries that Blender, OpenGL and Chrome need. Some packages don't install these themselves.

## What "exactly" means

- **On the same type of processor with the pinned tools**, the parts that were drawn again came out identical to the originals, byte for byte, unless a film's `BUILD.md` says otherwise.
- **The last step, compressing the sound to AAC,** can come out very slightly different with Ubuntu's own ffmpeg 6.1.1, because the films were made with a slightly different build of that version. In several of the films rebuilt in full, the picture came out identical and only this differed; the measured difference was about 45 dB quieter than the sound. The uncompressed mix isn't affected. To get the exact published sound, copy it from the film: `ffmpeg -i film.mp4 -map 0:a -c copy sound.m4a`
- **On another type of processor**, some calculations round differently in the last digit. The film looks and sounds the same, but its checksum differs.
- **Compare the picture and sound streams, not the whole file.** Copying a film into storage can add a small tag to the file. This command gives comparable checksums: `ffmpeg -i film.mp4 -map 0 -c copy -f streamhash -hash md5 -`
- **The text that the AI wrote is not repeatable.** Giving the same prompts to the model again would produce a different script and different code. What is repeatable is the step from the published code to the film.

Each `BUILD.md` lists what was tested, what has not been tested yet, and, under "Known gaps", anything that is really missing. The copy of `BUILD.md` shown here on GitHub is the newest one; the copy inside a download may be older.

## What is fetched instead of shared

`setup.sh` downloads these from their own homes and checks each file:

- the Kokoro voice model (the two Twin Paradox films contain their recorded ElevenLabs takes instead, so no account is needed), and the Whisper model used only to check the narration
- Chrome for Testing, three.js, and the Python packages
- any picture or data whose licence does not allow sharing, or whose origin is not stated

## Films rebuilt from start to finish on a second machine

- **The Twin Paradox:** rebuilt in full on an empty Ubuntu 24.04 system, from the public package, on 1 and 2 January 2027, in 46 minutes. All 20,776 frames of the compressed picture came out identical, bit for bit, and so did the subtitles. The narration was put together again from the recorded takes, and the music and effects were made again: the sound mix came out identical. The last step, compressing the sound, came out very slightly different, because Ubuntu's build of ffmpeg differs a little from the one used for the film. The package includes the published compressed sound.
- **The Twin Paradox: The Numbers:** rebuilt in full on an empty Ubuntu 24.04 system, from the public package, on 2 January 2027, in 51 minutes. All 28,146 frames of the compressed picture came out identical, bit for bit, and so did the subtitles. The narration was put together again from the recorded takes, and the music and effects were made again: the sound mix came out identical. The last step, compressing the sound, came out very slightly different, because Ubuntu's build of ffmpeg differs a little from the one used for the film. The package includes the published compressed sound.
- **The Michelson–Morley Experiment:** rebuilt in full on an empty Ubuntu 24.04 system, from the public package, on 31 December 2026. The sound was made again from the text and came out identical, and so did all 6,154 frames of the compressed picture, bit for bit. The last step, compressing the sound, came out very slightly different, because Ubuntu's build of ffmpeg differs a little from the one used for the film. The package now includes the published compressed sound, and with it the picture and sound are both identical.
- **Falling Into a Black Hole:** rebuilt in full on an empty Ubuntu 24.04 system, from the public package, on 31 December 2026. All 5,976 frames, the compressed picture, the narration and the sound mix are identical, bit for bit. The last step, compressing the sound, came out very slightly different, because the published films used a slightly different build of the same ffmpeg version. The package now includes the published compressed sound, and with it the picture and sound are both identical.
- **Least Action:** rebuilt in full on an empty Ubuntu 24.04 system, from the public package, on 31 December 2026, in 27 minutes. The Blender backgrounds, narration and music were made again too, not taken from the package. The sound mix came out identical. The final compression of this film's picture doesn't repeat exactly from run to run, so 2,951 of the 5,572 finished frames are identical pixel for pixel and the others differ only as two compressions of the same picture do (PSNR 41.4 dB or more, which the eye can't see).

## Films with a package, and quick tests on an empty system

Each package was also tried on an empty Ubuntu 24.04 system: `prepare-ubuntu.sh`, then the film's own `setup.sh` with all its downloads, then `test.sh`, which draws a few frames and compares them with the published film. "As expected" means every frame matches as closely as it did for the film-maker, whose figures are in each `BUILD.md`. Thirteen older packages had no such test, so one was written for them in this round: their figures in `BUILD.md` come from it, and what differs is no more than video compression explains. Turbulence was tested on its slow-pipe scene only, because its other water flows take about four hours to compute.

| Film | Installs | Test frames |
|---|---|---|
| [Moving at the Speed of Light](../light-speed/opus5.6-medium/utils/README.md) | yes | 6 drawn, as expected |
| [Why Fast Objects Look Rotated](../rotated-objects/opus5.6-medium/utils/README.md) | yes | 6 drawn, as expected |
| [The Twin Paradox](../twin-paradox/opus5.6-medium/utils/README.md) | yes | rebuilt in full, see above |
| [The Twin Paradox: The Numbers](../twin-paradox-the-numbers/opus5.6-medium/utils/README.md) | yes | rebuilt in full, see above |
| [Time Dilation](../muon-time-dilation/opus5.6-medium/utils/README.md) | yes | 16 drawn, as expected |
| [The Relativity of Simultaneity](../simultaneity/opus5.6-medium/utils/README.md) | yes | 7 drawn, as expected |
| [The Michelson–Morley Experiment](../michelson-morley/opus5.6-medium/utils/README.md) | yes | rebuilt in full, see above |
| [E = mc²](../emc2/opus5.6-medium/utils/README.md) | yes | 6 drawn, as expected |
| [General Relativity](../general-relativity/opus5.6-medium/utils/README.md) | yes | 6 drawn, as expected |
| [Weighing the Earth](../weighing-the-earth/opus5.6-medium/utils/README.md) | yes | 6 drawn, as expected |
| [The Equivalence Principle](../equivalence-principle/opus5.6-medium/utils/README.md) | yes | 6 drawn, as expected |
| [The 1919 Eclipse](../eclipse-1919/opus5.6-medium/utils/README.md) | yes | 7 drawn, as expected |
| [GPS and Einstein](../gps-and-einstein/opus5.6-medium/utils/README.md) | yes | 6 drawn, as expected |
| [Gravitational Waves](../gravitational-waves/opus5.6-medium/utils/README.md) | yes | 6 drawn, as expected |
| [Falling Into a Black Hole](../black-hole-horizon/opus5.6-medium/utils/README.md) | yes | rebuilt in full, see above |
| [Photographing a Black Hole](../photographing-black-hole/opus5.6-medium/utils/README.md) | yes | 8 drawn, as expected |
| [Hawking Radiation](../hawking-radiation/opus5.6-medium/utils/README.md) | yes | 8 drawn, as expected |
| [The Double Slit](../double-slit/opus5.6-medium/utils/README.md) | yes | 6 drawn, as expected |
| [The Uncertainty Principle](../uncertainty-principle/opus5.6-medium/utils/README.md) | yes | 9 drawn, as expected |
| [Quantum Tunnelling](../quantum-tunnelling/opus5.6-medium/utils/README.md) | yes | 6 drawn, as expected |
| [Schrödinger's Cat](../schrodingers-cat/opus5.6-medium/utils/README.md) | yes | 6 drawn, as expected |
| [Entanglement and Bell's Theorem](../entanglement/opus5.6-medium/utils/README.md) | yes | 6 drawn, as expected |
| [The Quantum Eraser](../quantum-eraser/opus5.6-medium/utils/README.md) | yes | 6 drawn, as expected |
| [Quantum Teleportation](../quantum-teleportation/opus5.6-medium/utils/README.md) | yes | 6 drawn, as expected |
| [Quantum Computing](../quantum-computing/opus5.6-medium/utils/README.md) | yes | 8 drawn, as expected |
| [The Aharonov–Bohm Effect](../aharonov-bohm/opus5.6-medium/utils/README.md) | yes | 6 drawn, as expected |
| [Quantum Spin](../stern-gerlach/opus5.6-medium/utils/README.md) | yes | 6 drawn, as expected |
| [The Pauli Exclusion Principle](../pauli-exclusion/opus5.6-medium/utils/README.md) | yes | 7 drawn, as expected |
| [Bose–Einstein Condensate](../bose-einstein-condensate/opus5.6-medium/utils/README.md) | yes | 8 drawn, as expected |
| [Laser Cooling](../laser-cooling/opus5.6-medium/utils/README.md) | yes | 6 drawn, as expected |
| [Superconductivity](../superconductivity/opus5.6-medium/utils/README.md) | yes | 6 drawn, as expected |
| [Superfluid Helium](../superfluid-helium/opus5.6-medium/utils/README.md) | yes | 6 drawn, as expected |
| [The Photoelectric Effect](../photoelectric-effect/opus5.6-medium/utils/README.md) | yes | 6 drawn, as expected |
| [Blackbody Radiation](../blackbody-radiation/opus5.6-medium/utils/README.md) | yes | 10 drawn, as expected |
| [Atomic Spectra](../atomic-spectra/opus5.6-medium/utils/README.md) | yes | 6 drawn, as expected |
| [Lasers](../lasers/opus5.6-medium/utils/README.md) | yes | 8 drawn, as expected |
| [Rutherford's Gold Foil](../rutherford-gold-foil/opus5.6-medium/utils/README.md) | yes | 6 drawn, as expected |
| [The Standard Model](../standard-model/opus5.6-medium/utils/README.md) | yes | 8 drawn, as expected |
| [Feynman Diagrams](../feynman-diagrams/opus5.6-medium/utils/README.md) | yes | 8 drawn, as expected |
| [The Higgs Field](../higgs-field/opus5.6-medium/utils/README.md) | yes | 6 drawn, as expected |
| [Antimatter](../antimatter/opus5.6-medium/utils/README.md) | yes | 6 drawn, as expected |
| [Why Is There Something?](../why-there-is-something/opus5.6-medium/utils/README.md) | yes | 8 drawn, as expected |
| [Fission and Fusion](../fission-and-fusion/opus5.6-medium/utils/README.md) | yes | 6 drawn, as expected |
| [Asymptotic Freedom](../asymptotic-freedom/opus5.6-medium/utils/README.md) | yes | 6 drawn, as expected |
| [The Glueball](../glueball/opus5.6-medium/utils/README.md) | yes | 8 drawn, as expected |
| [Parity Violation](../parity/opus5.6-medium/utils/README.md) | yes | 6 drawn, as expected |
| [Radioactive Half-Life](../half-life/opus5.6-medium/utils/README.md) | yes | 8 drawn, as expected |
| [Nuclear Clocks](../nuclear-clocks/opus5.6-medium/utils/README.md) | yes | 12 drawn, as expected |
| [Neutrino Oscillation](../neutrino-oscillation/opus5.6-medium/utils/README.md) | yes | 6 drawn, as expected |
| [Ghost Particles in Antarctic Ice](../ghost-particles-ice/opus5.6-medium/utils/README.md) | yes | 6 drawn, as expected |
| [The First Three Minutes](../first-three-minutes/opus5.6-medium/utils/README.md) | yes | 8 drawn, as expected |
| [Cosmic Inflation](../cosmic-inflation/opus5.6-medium/utils/README.md) | yes | 8 drawn, as expected |
| [The Big Bang's Afterglow](../cmb-afterglow/opus5.6-medium/utils/README.md) | yes | 7 drawn, as expected |
| [Where Elements Come From](../where-elements-come-from/opus5.6-medium/utils/README.md) | yes | 6 drawn, as expected |
| [What Holds Up a Dead Star?](../dead-stars/opus5.6-medium/utils/README.md) | yes | 6 drawn, as expected |
| [The Expanding Universe](../expanding-universe/opus5.6-medium/utils/README.md) | yes | 6 drawn, as expected |
| [Olbers' Paradox](../olbers-paradox/opus5.6-medium/utils/README.md) | yes | 6 drawn, as expected |
| [Dark Energy](../dark-energy/opus5.6-medium/utils/README.md) | yes | 6 drawn, as expected |
| [Dark Matter](../dark-matter/opus5.6-medium/utils/README.md) | yes | 6 drawn, as expected |
| [Quantum Fluctuations](../quantum-fluctuations/opus5.6-medium/utils/README.md) | yes | 6 drawn, as expected |
| [The Casimir Effect](../casimir-effect/opus5.6-medium/utils/README.md) | yes | 7 drawn, as expected |
| [What If You Were an Atom?](../atom-film/opus5.6-medium/utils/README.md) | yes | 6 drawn, as expected |
| [What If You Were an Electron?](../electron-film/opus5.6-medium/utils/README.md) | yes | 8 drawn, as expected |
| [What If You Were a Molecule?](../molecule/opus5.6-medium/utils/README.md) | yes | 7 drawn, as expected |
| [What If You Were a Neutrino?](../neutrino/opus5.6-medium/utils/README.md) | yes | 6 drawn, as expected |
| [What If You Were a Proton in a Collider?](../collider-proton/opus5.6-medium/utils/README.md) | yes | 8 drawn, as expected |
| [Standing on a Neutron Star](../neutron-star-surface/opus5.6-medium/utils/README.md) | yes | 6 drawn, as expected |
| [What If You Fell Into the Sun?](../falling-into-the-sun/opus5.6-medium/utils/README.md) | yes | 6 drawn, as expected |
| [What If I Kept Shrinking?](../shrinking/opus5.6-medium/utils/README.md) | yes | 8 drawn, as expected |
| [Magnets and Phase Transitions](../magnets/opus5.6-medium/utils/README.md) | yes | 17 drawn, as expected |
| [Renormalization](../renormalization/opus5.6-medium/utils/README.md) | yes | 6 drawn, as expected |
| [The Quantum Hall Effect](../quantum-hall-effect/opus5.6-medium/utils/README.md) | yes | 6 drawn, as expected |
| [The Transistor](../transistor/opus5.6-medium/utils/README.md) | yes | 8 drawn, as expected |
| [Entropy and the Arrow of Time](../entropy/opus5.6-medium/utils/README.md) | yes | 6 drawn, as expected |
| [Maxwell's Demon](../maxwells-demon/opus5.6-medium/utils/README.md) | yes | 6 drawn, as expected |
| [Brownian Motion](../brownian-motion/opus5.6-medium/utils/README.md) | yes | 8 drawn, as expected |
| [Chaos](../chaos/opus5.6-medium/utils/README.md) | yes | 9 drawn, as expected |
| [Foucault's Pendulum](../foucaults-pendulum/opus5.6-medium/utils/README.md) | yes | 8 drawn, as expected |
| [Turbulence](../turbulence/opus5.6-medium/utils/README.md) | yes | 3 drawn, as expected |
| [Synchronization](../synchronization/opus5.6-medium/utils/README.md) | yes | 6 drawn, as expected |
| [Resonance](../resonance/opus5.6-medium/utils/README.md) | yes | 8 drawn, as expected |
| [Least Action](../least-action/opus5.6-medium/utils/README.md) | yes | rebuilt in full, see above |
| [The Hammer and the Feather](../hammer-and-feather/opus5.6-medium/utils/README.md) | yes | 7 drawn, as expected |
| [Symmetry and Generalized Symmetries](../symmetry/opus5.6-medium/utils/README.md) | yes | 7 drawn, as expected |
| [Gradient and Curl](../gradient-and-curl/opus5.6-medium/utils/README.md) | yes | 7 drawn, as expected |
| [Divergence](../divergence/opus5.6-medium/utils/README.md) | yes | 10 drawn, as expected |
| [Maxwell's Equations](../maxwells-equations/opus5.6-medium/utils/README.md) | yes | 6 drawn, as expected |
| [Euler's Formula](../eulers-formula/opus5.6-medium/utils/README.md) | yes | 7 drawn, as expected |
| [Curved Surfaces](../curved-surfaces/opus5.6-medium/utils/README.md) | yes | 6 drawn, as expected |
| [The Fourier Transform](../fourier-transform/opus5.6-medium/utils/README.md) | yes | 6 drawn, as expected |
| [False Positives](../false-positives/opus5.6-medium/utils/README.md) | yes | 6 drawn, as expected |
| [What Is a Bit?](../what-is-a-bit/opus5.6-medium/utils/README.md) | yes | 8 drawn, as expected |
| [Random Walks and the Bell Curve](../random-walks-bell-curve/opus5.6-medium/utils/README.md) | yes | 8 drawn, as expected |
| [Nash Equilibrium](../nash-equilibrium/opus5.6-medium/utils/README.md) | yes | 6 drawn, as expected |
| [Voting Paradoxes](../voting-paradoxes/opus5.6-medium/utils/README.md) | yes | 6 drawn, as expected |
| [The Repeated Prisoner's Dilemma](../repeated-prisoners-dilemma/opus5.6-medium/utils/README.md) | yes | 6 drawn, as expected |
