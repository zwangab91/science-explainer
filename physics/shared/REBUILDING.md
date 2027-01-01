# Rebuilding a film

The films are made by programs. The programs work out the physics, draw every frame, record the synthetic voice, compute the music and join it all with ffmpeg. **No video generation model was used**, so running the same programs gives the same film.

87 of 88 films have a complete rebuild package so far. The others have their code in `utils/`, but still lack some inputs, tool versions or build steps. Packages are being added.

## How to do it

1. Open the film's `utils/` folder and download the package named there (mostly 20 to 100 MB). Check its SHA-256. Unpack it into a folder whose path has no spaces, because some packages don't handle them.
2. Use a Linux machine (Ubuntu 24.04, x86-64, 4 or more processor cores, 16 GB of memory). No graphics card is needed.
3. Follow `BUILD.md`. In most packages that means `bash setup.sh`, then `bash build.sh`. A film takes from 15 minutes to a few hours.

On an empty Ubuntu 24.04, for example a new container or virtual machine, first run [prepare-ubuntu.sh](prepare-ubuntu.sh) once as root. It installs the base tools that the cloud machines which made the films already had: Python 3.13.18, Node.js 22.24.0, ffmpeg, and the libraries that Blender, OpenGL and Chrome need. Some packages don't install these themselves.

## What "exactly" means

- **On the same type of processor with the pinned tools**, the parts that were drawn again came out identical to the originals, byte for byte, unless a film's `BUILD.md` says otherwise.
- **The last step, compressing the sound to AAC,** can come out very slightly different with Ubuntu's own ffmpeg 6.1.1, because the films were made with a slightly different build of that version. In the two films tested, the picture came out identical and only this differed; the measured difference was about 45 dB quieter than the sound. The uncompressed mix isn't affected. To get the exact published sound, copy it from the film: `ffmpeg -i film.mp4 -map 0:a -c copy sound.m4a`
- **On another type of processor**, some calculations round differently in the last digit. The film looks and sounds the same, but its checksum differs.
- **Compare the picture and sound streams, not the whole file.** Copying a film into storage can add a small tag to the file. This command gives comparable checksums: `ffmpeg -i film.mp4 -map 0 -c copy -f streamhash -hash md5 -`
- **The text that the AI wrote is not repeatable.** Giving the same prompts to the model again would produce a different script and different code. What is repeatable is the step from the published code to the film.

Each `BUILD.md` lists what was tested, what has not been tested yet, and, under "Known gaps", anything that is really missing. The copy of `BUILD.md` shown here on GitHub is the newest one; the copy inside a download may be older.

## What is fetched instead of shared

`setup.sh` downloads these from their own homes and checks each file:

- the Kokoro voice model, and the Whisper model used only to check the narration
- Chrome for Testing, three.js, and the Python packages
- any picture or data whose licence does not allow sharing, or whose origin is not stated

## Films rebuilt from start to finish on a second machine

- **The Twin Paradox:** rebuilt in full on another machine of a similar type, from the public package, on 31 December 2026. The sound is identical. Of 8,117 frames, 7,772 are identical pixel for pixel. The other 345 follow the one place where some old, unused frames could not be kept, so they are compressed slightly differently (lowest SSIM 0.992, which the eye can't see).
- **The Michelson–Morley Experiment:** rebuilt in full on an empty Ubuntu 24.04 system, from the public package, on 31 December 2026. The sound was made again from the text and came out identical, and so did all 6,154 frames of the compressed picture, bit for bit. The last step, compressing the sound, came out very slightly different, because Ubuntu's build of ffmpeg differs a little from the one used for the film. The package now includes the published compressed sound, and with it the picture and sound are both identical.
- **Falling Into a Black Hole:** rebuilt in full on an empty Ubuntu 24.04 system, from the public package, on 31 December 2026. All 5,976 frames, the compressed picture, the narration and the sound mix are identical, bit for bit. The last step, compressing the sound, came out very slightly different, because the published films used a slightly different build of the same ffmpeg version. The package now includes the published compressed sound, and with it the picture and sound are both identical.
- **Least Action:** rebuilt in full on an empty Ubuntu 24.04 system, from the public package, on 31 December 2026, in 27 minutes. The Blender backgrounds, narration and music were made again too, not taken from the package. The sound mix came out identical. The final compression of this film's picture doesn't repeat exactly from run to run, so 2,951 of the 5,572 finished frames are identical pixel for pixel and the others differ only as two compressions of the same picture do (PSNR 41.4 dB or more, which the eye can't see).

## Films with a package

- [Moving at the Speed of Light](../light-speed/opus5.6-medium/utils/README.md)
- [The Twin Paradox](../twin-paradox/opus5.6-medium/utils/README.md)
- [Time Dilation](../muon-time-dilation/opus5.6-medium/utils/README.md)
- [The Relativity of Simultaneity](../simultaneity/opus5.6-medium/utils/README.md)
- [The Michelson–Morley Experiment](../michelson-morley/opus5.6-medium/utils/README.md)
- [E = mc²](../emc2/opus5.6-medium/utils/README.md)
- [General Relativity](../general-relativity/opus5.6-medium/utils/README.md)
- [Weighing the Earth](../weighing-the-earth/opus5.6-medium/utils/README.md)
- [The Equivalence Principle](../equivalence-principle/opus5.6-medium/utils/README.md)
- [The 1919 Eclipse](../eclipse-1919/opus5.6-medium/utils/README.md)
- [GPS and Einstein](../gps-and-einstein/opus5.6-medium/utils/README.md)
- [Gravitational Waves](../gravitational-waves/opus5.6-medium/utils/README.md)
- [Falling Into a Black Hole](../black-hole-horizon/opus5.6-medium/utils/README.md)
- [Photographing a Black Hole](../photographing-black-hole/opus5.6-medium/utils/README.md)
- [Hawking Radiation](../hawking-radiation/opus5.6-medium/utils/README.md)
- [The Double Slit](../double-slit/opus5.6-medium/utils/README.md)
- [The Uncertainty Principle](../uncertainty-principle/opus5.6-medium/utils/README.md)
- [Quantum Tunnelling](../quantum-tunnelling/opus5.6-medium/utils/README.md)
- [Schrödinger's Cat](../schrodingers-cat/opus5.6-medium/utils/README.md)
- [Entanglement and Bell's Theorem](../entanglement/opus5.6-medium/utils/README.md)
- [The Quantum Eraser](../quantum-eraser/opus5.6-medium/utils/README.md)
- [Quantum Teleportation](../quantum-teleportation/opus5.6-medium/utils/README.md)
- [Quantum Computing](../quantum-computing/opus5.6-medium/utils/README.md)
- [The Aharonov–Bohm Effect](../aharonov-bohm/opus5.6-medium/utils/README.md)
- [Quantum Spin](../stern-gerlach/opus5.6-medium/utils/README.md)
- [The Pauli Exclusion Principle](../pauli-exclusion/opus5.6-medium/utils/README.md)
- [Bose–Einstein Condensate](../bose-einstein-condensate/opus5.6-medium/utils/README.md)
- [Laser Cooling](../laser-cooling/opus5.6-medium/utils/README.md)
- [Superconductivity](../superconductivity/opus5.6-medium/utils/README.md)
- [Superfluid Helium](../superfluid-helium/opus5.6-medium/utils/README.md)
- [The Photoelectric Effect](../photoelectric-effect/opus5.6-medium/utils/README.md)
- [Blackbody Radiation](../blackbody-radiation/opus5.6-medium/utils/README.md)
- [Atomic Spectra](../atomic-spectra/opus5.6-medium/utils/README.md)
- [Lasers](../lasers/opus5.6-medium/utils/README.md)
- [Rutherford's Gold Foil](../rutherford-gold-foil/opus5.6-medium/utils/README.md)
- [Feynman Diagrams](../feynman-diagrams/opus5.6-medium/utils/README.md)
- [The Higgs Field](../higgs-field/opus5.6-medium/utils/README.md)
- [Antimatter](../antimatter/opus5.6-medium/utils/README.md)
- [Why Is There Something?](../why-there-is-something/opus5.6-medium/utils/README.md)
- [Fission and Fusion](../fission-and-fusion/opus5.6-medium/utils/README.md)
- [Asymptotic Freedom](../asymptotic-freedom/opus5.6-medium/utils/README.md)
- [Parity Violation](../parity/opus5.6-medium/utils/README.md)
- [Radioactive Half-Life](../half-life/opus5.6-medium/utils/README.md)
- [Neutrino Oscillation](../neutrino-oscillation/opus5.6-medium/utils/README.md)
- [Ghost Particles in Antarctic Ice](../ghost-particles-ice/opus5.6-medium/utils/README.md)
- [The First Three Minutes](../first-three-minutes/opus5.6-medium/utils/README.md)
- [Cosmic Inflation](../cosmic-inflation/opus5.6-medium/utils/README.md)
- [The Big Bang's Afterglow](../cmb-afterglow/opus5.6-medium/utils/README.md)
- [Where Elements Come From](../where-elements-come-from/opus5.6-medium/utils/README.md)
- [What Holds Up a Dead Star?](../dead-stars/opus5.6-medium/utils/README.md)
- [The Expanding Universe](../expanding-universe/opus5.6-medium/utils/README.md)
- [Olbers' Paradox](../olbers-paradox/opus5.6-medium/utils/README.md)
- [Dark Energy](../dark-energy/opus5.6-medium/utils/README.md)
- [Dark Matter](../dark-matter/opus5.6-medium/utils/README.md)
- [Quantum Fluctuations](../quantum-fluctuations/opus5.6-medium/utils/README.md)
- [The Casimir Effect](../casimir-effect/opus5.6-medium/utils/README.md)
- [What If You Were an Atom?](../atom-film/opus5.6-medium/utils/README.md)
- [What If You Were an Electron?](../electron-film/opus5.6-medium/utils/README.md)
- [What If You Were a Molecule?](../molecule/opus5.6-medium/utils/README.md)
- [What If You Were a Neutrino?](../neutrino/opus5.6-medium/utils/README.md)
- [What If You Were a Proton in a Collider?](../collider-proton/opus5.6-medium/utils/README.md)
- [Standing on a Neutron Star](../neutron-star-surface/opus5.6-medium/utils/README.md)
- [What If You Fell Into the Sun?](../falling-into-the-sun/opus5.6-medium/utils/README.md)
- [What If I Kept Shrinking?](../shrinking/opus5.6-medium/utils/README.md)
- [Magnets and Phase Transitions](../magnets/opus5.6-medium/utils/README.md)
- [Renormalization](../renormalization/opus5.6-medium/utils/README.md)
- [The Quantum Hall Effect](../quantum-hall-effect/opus5.6-medium/utils/README.md)
- [The Transistor](../transistor/opus5.6-medium/utils/README.md)
- [Entropy and the Arrow of Time](../entropy/opus5.6-medium/utils/README.md)
- [Maxwell's Demon](../maxwells-demon/opus5.6-medium/utils/README.md)
- [Brownian Motion](../brownian-motion/opus5.6-medium/utils/README.md)
- [Chaos](../chaos/opus5.6-medium/utils/README.md)
- [Foucault's Pendulum](../foucaults-pendulum/opus5.6-medium/utils/README.md)
- [Synchronization](../synchronization/opus5.6-medium/utils/README.md)
- [Resonance](../resonance/opus5.6-medium/utils/README.md)
- [Least Action](../least-action/opus5.6-medium/utils/README.md)
- [The Hammer and the Feather](../hammer-and-feather/opus5.6-medium/utils/README.md)
- [Symmetry and Generalized Symmetries](../symmetry/opus5.6-medium/utils/README.md)
- [Gradient and Curl](../gradient-and-curl/opus5.6-medium/utils/README.md)
- [Divergence](../divergence/opus5.6-medium/utils/README.md)
- [Maxwell's Equations](../maxwells-equations/opus5.6-medium/utils/README.md)
- [Euler's Formula](../eulers-formula/opus5.6-medium/utils/README.md)
- [The Fourier Transform](../fourier-transform/opus5.6-medium/utils/README.md)
- [False Positives](../false-positives/opus5.6-medium/utils/README.md)
- [What Is a Bit?](../what-is-a-bit/opus5.6-medium/utils/README.md)
- [Nash Equilibrium](../nash-equilibrium/opus5.6-medium/utils/README.md)
- [The Repeated Prisoner's Dilemma](../repeated-prisoners-dilemma/opus5.6-medium/utils/README.md)
