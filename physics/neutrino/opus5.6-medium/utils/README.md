# Rebuild "What If You Were a Neutrino?"

Everything needed to make this film again, frame by frame. The film is drawn by the code here. No video generation model was used.

1. Download [neutrino-rebuild.tar.gz](https://storage.googleapis.com/science-explainer-films/physics/neutrino/opus5.6-medium/neutrino-rebuild.tar.gz) (54 MB, SHA-256 `837dcfbd7edf642711f02582b6cc6dd072888c009fc48bd558810f3a7c6c71e7`) and unpack it. It holds the code you see in this folder plus the fonts, pictures, data and recorded sound.
2. On an empty Ubuntu 24.04, run [prepare-ubuntu.sh](../../../shared/prepare-ubuntu.sh) once as root.
3. Follow [BUILD.md](BUILD.md). It gives the commands in order, how long each step takes, what was tested against the published film, and what can differ.

[INPUTS.md](INPUTS.md) lists every outside file with its source and licence, including those that are fetched rather than shared. The exact tool versions are in [versions.txt](versions.txt). General notes are in [Rebuilding a film](../../../shared/REBUILDING.md).

## Files that are only in the download

| File | Kind | Size | SHA-256 (first 16) |
|---|---|---|---|
| `inputs.sha256` | other | 2 kB | `3bed9d599a47b794` |
| `src/app/tex/clouds.png` | picture | 5,033 kB | `35c46d8b29651a99` |
| `src/app/tex/earth-blue-marble.jpg` | picture | 1,462 kB | `228deba2e4b60014` |
| `src/app/tex/earth-night.jpg` | picture | 715 kB | `355ab23dd1323315` |
| `src/app/tex/earth-water.png` | picture | 430 kB | `3a8132db56aac4e6` |
| `src/app/tex/h513.bin` | binary data | 1,053 kB | `d804fb58e689a0fc` |
| `src/app/tex/hand.glb` | 3D model | 94 kB | `291790c14f7f88a7` |
| `src/app/tex/sun.bin` | binary data | 192 kB | `1596e94c07d87b7e` |
| `src/app/tex/terrain.jpg` | picture | 1,291 kB | `410e2cb3bdd05c3a` |
| `src/app/tex/wood.jpg` | picture | 414 kB | `3986fe3bd7d3c24b` |
| `src/data/dem2k.bin` | binary data | 16,777 kB | `6b21ce8b497ab342` |
| `audio/final-mix.flac` | other | 15,783 kB | `8ba94c5cf364a394` |
| `audio/final-mix.m4a` | other | 7,638 kB | `cf8076ffe4a7c551` |
| `audio/narration.flac` | other | 5,567 kB | `4a6dca35904fd7cf` |
| `fonts/fraunces-latin-400-normal.woff2` | font | 18 kB | `1a95c6de23c78235` |
| `fonts/fraunces-latin-600-normal.woff2` | font | 18 kB | `7d87ec174b20afa4` |
| `fonts/inter-latin-400-normal.woff2` | font | 23 kB | `96065785398c97f8` |
| `fonts/inter-latin-500-normal.woff2` | font | 24 kB | `7cf76116ec98713c` |
