import sys,json; sys.path.insert(0,'/tmp/w/tools'); from build import *
A='/home/user/science-explainer'; res=json.load(open('/tmp/w/res.json'))
G=[('Relativity',['light-speed','rotated-objects','twin-paradox','twin-paradox-the-numbers','muon-time-dilation','simultaneity','michelson-morley','emc2']),
('Gravity and black holes',['general-relativity','weighing-the-earth','equivalence-principle','eclipse-1919','gps-and-einstein','gravitational-waves','black-hole-horizon','photographing-black-hole','hawking-radiation']),
('Quantum physics',['double-slit','uncertainty-principle','quantum-tunnelling','schrodingers-cat','entanglement','quantum-eraser','quantum-teleportation','quantum-computing','aharonov-bohm','stern-gerlach','pauli-exclusion','bose-einstein-condensate','laser-cooling','superconductivity','superfluid-helium']),
('Atoms and light',['photoelectric-effect','blackbody-radiation','atomic-spectra','lasers','rutherford-gold-foil']),
('Particles and forces',['standard-model','feynman-diagrams','higgs-field','antimatter','why-there-is-something','fission-and-fusion','asymptotic-freedom','glueball','parity','half-life','nuclear-clocks','neutrino-oscillation','ghost-particles-ice']),
('The universe and empty space',['first-three-minutes','cosmic-inflation','cmb-afterglow','where-elements-come-from','dead-stars','expanding-universe','olbers-paradox','dark-energy','dark-matter','quantum-fluctuations','casimir-effect']),
('What would I see?',['atom-film','electron-film','molecule','neutrino','collider-proton','neutron-star-surface','falling-into-the-sun','shrinking']),
('Matter, symmetry and mathematics',['magnets','renormalization','quantum-hall-effect','transistor','entropy','maxwells-demon','brownian-motion','chaos','foucaults-pendulum','turbulence','synchronization','resonance','least-action','hammer-and-feather','symmetry','gradient-and-curl','divergence','maxwells-equations','eulers-formula','curved-surfaces','fourier-transform','false-positives','what-is-a-bit','random-walks-bell-curve','nash-equilibrium','voting-paradoxes','repeated-prisoners-dilemma'])]
assert sorted(sum([b for a,b in G],[]))==sorted(M)
CLN=json.load(open('/tmp/w/clean.json')) if os.path.exists('/tmp/w/clean.json') else {}
def CL(f):
    if f in TST and not TST[f].startswith('an earlier'): return 'yes | rebuilt in full, see above'
    c=CLN.get(f)
    if not c: return 'not tried yet | '
    if not c['setup']: return 'not yet | '
    if c['test'] is None: return 'yes | no quick test in this package'
    return 'yes | '+(f"{c['n']} drawn, as expected" if c['test'] else 'not finished yet')
RBH=json.load(open('/tmp/w/rbhost.json')); TST=json.load(open('/tmp/w/tested.json')) if os.path.exists('/tmp/w/tested.json') else {}
def table(pre):
    o=''
    for g,fs in G:
        o+=f'\n### {g}\n\n| Film | Length | Independent fact-check | Watch | Rebuild |\n|---|---|---|---|---|\n'
        for f in fs:
            L=f'{pre}{f}/opus5.6-medium'
            if f in HOLD or f not in res: o+=f'| [{M[f][1]}]({L}) | | correction in progress | not yet | |\n'
            else:
                r=res[f]; o+=f'| [{r["title"]}]({L}) | {r["dur"]} | '+('passed' if r['st']=='passed' else f'[corrected]({L}/fact-check/corrections.md)')+' | '+(f'[film]({HOST[f]})' if f in HOST else 'link coming')+' | '+(f'[package]({L}/utils/README.md)' if f in RBH else 'code only so far')+' |\n'
    return o
n=len(res); c=sum(r['st']=='corrected' for r in res.values()); cost=sum(r['cost'] for k,r in res.items() if k not in HOLD)
ph=f'''Each topic has a folder, and inside it one folder per way of making the film. `opus5.6-medium` means Claude Opus 5.6 at medium effort, so other models or settings can be added next to it for comparison.

| Folder | What is in it |
|---|---|
| `research/` | The scientific research behind the film: sources, derivations, known simplifications |
| `prompts/` | Every instruction the model was given, in order |
| `script/` | Timed narration, director's notes, script files, contact sheet |
| `film/` | Link to the film, captions, a still, checksum |
| `fact-check/` | The independent report and what was corrected because of it |
| `utils/` | The code for the calculations, pictures, voice, music and edit, and how to rebuild the film |
'''
w(f'{A}/README.md',f'''# Science Explainer

Short films about the ideas and experiments that modern physics rests on, each under five minutes except The Twin Paradox and The Numbers. Each one aims to be clear enough that you could explain the topic to a friend afterwards.

**The films were made by an AI.** Claude Opus 5.6 did the research, derivations, scripts, animation code, music and edits, from a short brief written by a person. The voices are synthetic: Miles from ElevenLabs in the two Twin Paradox films, and the free Kokoro voice in all others. A separate Claude then fact-checked every film against the literature. No human expert has reviewed them, so please [open an issue](../../issues) if you find a mistake.

This repository holds everything behind each film: the research, the exact prompts, the scripts, the fact-check evidence and the code.

## Films
{table('physics/')}
## How the folders work

{ph}
Also here:

- [What was asked for all films](physics/shared/production-standards.md), and [lessons from the fact-checks](physics/shared/fact-check-lessons.md)
- [How the fact-check was instructed](physics/shared/fact-check-prompts.md)
- [The longer topic list](physics/topic-list.md) these films were chosen from
- [Working notes on how the films were made](physics/shared/production-pipeline.md), and the [scripts that build this repository](physics/shared/repo-tools)
- [How to rebuild a film exactly](physics/shared/REBUILDING.md), and what can differ
- [Credits for data, images and tools](CREDITS.md)
- [Licence](LICENSE.md)

## Numbers

- {n-len([h for h in HOLD if h in res])} films are published here. {c} of them were corrected after the fact-check, and the corrections are listed film by film.
- The model cost of making them was about ${cost:,.0f} at list prices, an estimate that leaves out the fact-checks, the reviews of The Twin Paradox and the coordinating Claude.
- Nearly all of it was made on 31 December 2026 and 1 January 2027. The Twin Paradox was last remade on 2 January.

## Versions

The film and package checksums listed in a version say which files on Google Cloud Storage belong to it.

- **Current, 2 January 2027:** all 96 films, with the 11:44 cut of The Twin Paradox, which explains everything in one film ([files of this version](https://github.com/zwangab91/science-explainer/tree/46a0ceb27b34492eb700cfb9bcd1cd99ea69a824)).
- **Late on 1 January 2027:** the first version with all 96 films and the 11:33 cut of The Twin Paradox. The Twin Paradox was restructured after four independent reviews, and The Numbers was added ([files of that version](https://github.com/zwangab91/science-explainer/tree/3001be909807cf31f642494f8b7f6ffc5d19f5fd)).
- **Early on 1 January 2027:** the first complete version, with 95 films and the 12:17 cut of The Twin Paradox ([files of that version](https://github.com/zwangab91/science-explainer/tree/742bfe5491b5106b5fed7c990de0814560bdb80b)).

The cloud storage serves only the newest Twin Paradox film and package, so those two don't match the checksums in the older versions.
''')
w(f'{A}/physics/README.md',f'# Physics\n\n{ph}{table("")}')
w(f'{A}/LICENSE.md','''# Licence

Copyright 2026, the owner of this repository. All rights reserved.

You are welcome to read, watch and link to everything here. Please ask before reusing or republishing it.

Material from other people keeps its own licence. See [CREDITS](CREDITS.md).
''')
w(f'{A}/CREDITS.md','''# Credits

Data, images and tools by other people that were used to make the films. Each film's own notes in its `research` folder say what was used where. The rebuild packages include files by others only where their licence allows sharing. Each package's `INPUTS.md` names the source and licence of every such file, and gives the address of the ones that are not included.

## Data

| What | Source |
|---|---|
| Star positions, brightness and colours | [HYG Database](https://github.com/astronexus/HYG-Database), CC BY-SA 4.0; ESA Hipparcos; Yale Bright Star Catalogue |
| Dust in the Milky Way | Schlegel, Finkbeiner and Davis 1998 |
| Big Bang afterglow | ESA Planck, NASA COBE and WMAP |
| Black hole telescope data | [Event Horizon Telescope Collaboration, 2019-D01-01](https://github.com/eventhorizontelescope/2019-D01-01) |
| Terrain | [Terrain Tiles on AWS](https://registry.opendata.aws/terrain-tiles/) (Mapzen and its listed sources) |
| GPS satellite orbits | Public GPS almanac |
| Weather in Chaos | ERA5 reanalysis (contains modified Copernicus Climate Change Service information 2026), run forward with [NeuralGCM](https://github.com/neuralgcm/neuralgcm) (model weights CC BY-SA 4.0) |
| World population, buildings and water in What Is a Bit? | [Kontur Population](https://data.humdata.org/dataset/kontur-population-dataset), CC BY 4.0; [Overture Maps](https://overturemaps.org) and © OpenStreetMap contributors, ODbL |
| Positions of the IceCube sensors in Ghost Particles in Antarctic Ice | [Prometheus](https://github.com/Harvard-Neutrino/prometheus), LGPL 2.1 |
| Women's heights and Michelson's 1879 light-speed measurements in Random Walks and the Bell Curve | US National Center for Health Statistics survey through the [R package NHANES](https://github.com/cran/NHANES), GPL 2 or later (survey data: public domain); [Rdatasets](https://github.com/vincentarelbundock/Rdatasets) |
| Real pictures of the Terrell–Penrose effect in Why Fast Objects Look Rotated | D. Hornof, V. Helm, E. de Dios Rodriguez, T. Juffmann, P. Haslinger and P. Schattschneider, "A snapshot of relativistic motion: visualizing the Terrell-Penrose effect", [Communications Physics 8, 161 (2025)](https://doi.org/10.1038/s42005-025-02003-6), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The photo of the cube is cropped. |
| The 63 programs of the 1980 tournament in The Repeated Prisoner's Dilemma | [TourExec](https://github.com/Axelrod-Python/TourExec), MIT licence |
| Coastlines | Natural Earth, through the `world-atlas` package |

## Images and models

| What | Source |
|---|---|
| Milky Way panorama in Standing on a Neutron Star | ESO/S. Brunier, CC BY 4.0, edited |
| Milky Way in Hawking Radiation; Earth in The Michelson–Morley Experiment | Solar System Scope, CC BY 4.0 |
| Earth and Moon surfaces | NASA Blue Marble and NASA-derived maps, through the `three` and `three-globe` packages |
| People | [Microsoft Rocketbox avatars](https://github.com/microsoft/Microsoft-Rocketbox), MIT licence |
| Astronaut suit, lunar lander and Apollo 15 landing site in The Hammer and the Feather | [NASA 3D Resources](https://github.com/nasa/NASA-3D-Resources) |
| Hand model | `@webxr-input-profiles/assets` |

## Tools

three.js, Blender, headless Chromium, FFmpeg, NumPy, SciPy, Pillow, OpenCV, Astropy, healpy, Pythia 8, and the Kokoro synthetic voice. The two Twin Paradox films are narrated by Miles, a voice from the [ElevenLabs](https://elevenlabs.io) library. Fonts come from the Fontsource packages (Inter, Fraunces, Cormorant Garamond, Jost, Spectral, Old Standard TT, Instrument Serif) and DejaVu.

Music and sound effects were synthesised for the films, except that the opening of Gravitational Waves is made from the published LIGO signal.

If something here is missing or wrong, please open an issue.
''')
hum=lambda s:[k for k in HUM if k.endswith(s)][0]
def u(s): t,x=human(hum(s)); return f'Project owner, {hm(t)}:\n\n{quote(x)}\n'
w(f'{A}/physics/shared/production-standards.md',f'''# What was asked for every film

These messages from the project owner applied to all films. Times are UTC on 31 December 2026.

## The brief

{u('VDNWDE')}
## Scientific standard

{u('8D6eFU')}
## Title

{u('Xo6KU9')}
## More films

{u('LsDUYs')}
## Working notes the film-makers shared

- Read credible primary literature and derive what is shown from first principles.
- Show the title near the start, plainly naming the topic.
- When a viewer would raise an obvious objection, answer it in the film. Prefer the most telling picture to a terse metaphor.
- Pictures: three.js in headless Chromium, or Python renderers, drawing fixed frames that go straight to FFmpeg. 1080p at 30 frames a second takes about 10 to 30 minutes for a four-minute film with four workers.
- Preview the whole film at low resolution first, to catch motion and timing problems.
- Voice: Kokoro, a free synthetic voice, for all films except the final cuts of the two Twin Paradox films, which use Miles from ElevenLabs ([how it was chosen](../twin-paradox/opus5.6-medium/script/voice.md)). Check it by transcribing it again. Words with two pronunciations, such as "close", may need the sounds spelled out.
- Music and effects: made in NumPy and lowered under the voice, at about -14.5 LUFS.
''')
import re as _r
L=open('/tmp/w/lessons.md').read()
import subprocess; subprocess.run(['python3','/tmp/w/tools/shared.py'],check=True)
o='# How the fact-check was instructed\n\nNine separate Claudes (Claude Opus 5.6 at xhigh effort), none of which had made a film, each checked one group of films. One of them later checked Bose–Einstein Condensate as well. Times are UTC on 31 December 2026.\n\nThe coordinator had suggested checking the films at high effort. The project owner answered:\n\n'+u('yL44GS')+'\nEach checker also received the scientific standard and this instruction:\n'
for k,v in T.items():
    if v['title'].startswith('Fact-check'): o+=f'\n## {v["title"]}\n\n{quote(scrub(v["note"]))}\n'
w(f'{A}/physics/shared/fact-check-prompts.md',o)

R=[f for g,fs in G for f in fs if f in RBH]
import shutil; shutil.copy('/tmp/w/prepare-ubuntu.sh',f'{A}/physics/shared/prepare-ubuntu.sh')
w(f'{A}/physics/shared/REBUILDING.md',f"""# Rebuilding a film

The films are made by programs. The programs work out the physics, draw every frame, make the synthetic voice, compute the music and join it all with ffmpeg. **No video generation model was used**, so running the same programs gives the same film.

{f'All {n}' if len(R)==n else f'{len(R)} of {n}'} films have a complete rebuild package.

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

{chr(10).join(f"- **{res[f]['title']}:** {TST[f]}" for f in R if f in TST) or "None yet. This test is under way."}

## Films with a package, and quick tests on an empty system

Each package was also tried on an empty Ubuntu 24.04 system: `prepare-ubuntu.sh`, then the film's own `setup.sh` with all its downloads, then `test.sh`, which draws a few frames and compares them with the published film. "As expected" means every frame matches as closely as it did for the film-maker, whose figures are in each `BUILD.md`. Thirteen older packages had no such test, so one was written for them in this round: their figures in `BUILD.md` come from it, and what differs is no more than video compression explains. Turbulence was tested on its slow-pipe scene only, because its other water flows take about four hours to compute.

| Film | Installs | Test frames |
|---|---|---|
{chr(10).join(f"| [{res[f]['title']}](../{f}/opus5.6-medium/utils/README.md) | {CL(f)} |" for f in R)}
""")
