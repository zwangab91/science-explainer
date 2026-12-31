# Rebuild "Ghost Particles in Antarctic Ice"

Everything needed to make this film again, frame by frame. The film is drawn by the code here. No video generation model was used.

1. Download [ghost-particles-ice-rebuild.tar.gz](https://storage.googleapis.com/science-explainer-films/physics/ghost-particles-ice/opus5.6-medium/ghost-particles-ice-rebuild.tar.gz) (49 MB, SHA-256 `205e35c4eb269f2c4c2c5fe3bfa6f95fe92b0db0358458026a957673635e4c8b`) and unpack it. It holds the code you see in this folder plus the fonts, pictures, data and recorded sound.
2. On an empty Ubuntu 24.04, run [prepare-ubuntu.sh](../../../shared/prepare-ubuntu.sh) once as root.
3. Follow [BUILD.md](BUILD.md). It gives the commands in order, how long each step takes, what was tested against the published film, and what can differ.

[INPUTS.md](INPUTS.md) lists every outside file with its source and licence, including those that are fetched rather than shared. The exact tool versions are in [versions.txt](versions.txt). General notes are in [Rebuilding a film](../../../shared/REBUILDING.md).

## Files that are only in the download

| File | Kind | Size | SHA-256 (first 16) |
|---|---|---|---|
| `inputs.sha256` | other | 1 kB | `08dd3f633d155167` |
| `src/app/tex/bert.bin` | binary data | 8,960 kB | `dfee54c453413bb7` |
| `src/app/tex/clouds.png` | picture | 5,039 kB | `b4e9830cfd1a64f7` |
| `src/app/tex/earth-blue-marble.jpg` | picture | 1,468 kB | `f3f91e71ce2784a7` |
| `src/app/tex/ernie.bin` | binary data | 8,960 kB | `2a68c3a3e360d999` |
| `src/app/tex/muon.bin` | binary data | 4,800 kB | `65d348a3f6862188` |
| `src/app/tex/sky.bin` | binary data | 505 kB | `19e3cb47bb200f56` |
| `src/app/tex/skyz.bin` | binary data | 9 kB | `b325c0badb1557eb` |
| `src/phys/icecube.geo` | other | 154 kB | `07f4506e4bffdd71` |
| `audio/final-mix.m4a` | other | 8,414 kB | `720b7dba7fd9a973` |
| `audio/mix.flac` | other | 16,878 kB | `cf2f8e945b173ee0` |
| `audio/narration.flac` | other | 6,448 kB | `a9290cfe39d326f3` |
