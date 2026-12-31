# Rebuild "Symmetry and Generalized Symmetries"

Everything needed to make this film again, frame by frame. The film is drawn by the code here. No video generation model was used.

1. Download [symmetry-rebuild.tar.gz](https://storage.googleapis.com/science-explainer-films/physics/symmetry/opus5.6-medium/symmetry-rebuild.tar.gz) (55 MB, SHA-256 `9b7f75a3713d5029f34788971170b3bfed3ccb4553528a7ed2a5b819dfd4f548`) and unpack it. It holds the code you see in this folder plus the fonts, pictures, data and recorded sound.
2. On an empty Ubuntu 24.04, run [prepare-ubuntu.sh](../../../shared/prepare-ubuntu.sh) once as root.
3. Follow [BUILD.md](BUILD.md). It gives the commands in order, how long each step takes, what was tested against the published film, and what can differ.

[INPUTS.md](INPUTS.md) lists every outside file with its source and licence, including those that are fetched rather than shared. The exact tool versions are in [versions.txt](versions.txt). General notes are in [Rebuilding a film](../../../shared/REBUILDING.md).

## Files that are only in the download

| File | Kind | Size | SHA-256 (first 16) |
|---|---|---|---|
| `inputs.sha256` | other | 1 kB | `939289c7e690c400` |
| `assets/flake_big.png` | picture | 1,066 kB | `733d56ae2afe67c4` |
| `assets/mag.json` | large data file | 1,501 kB | `53da5a400405d6d9` |
| `assets/needles.bin` | binary data | 3,803 kB | `9b0adc5352dfe75b` |
| `assets/sup.json` | large data file | 206 kB | `1e1d5aece9a9ca72` |
| `audio/final-mix.flac` | other | 44,491 kB | `05c247504c112f64` |
| `audio/narration.flac` | other | 5,860 kB | `efa0b83a87f31a02` |
| `fonts/inter-latin-400-normal.woff2` | font | 23 kB | `96065785398c97f8` |
| `fonts/spectral-latin-200-italic.woff2` | font | 25 kB | `7ef803aa95e1c75e` |
| `fonts/spectral-latin-200-normal.woff2` | font | 24 kB | `1687d77462763789` |
| `fonts/spectral-latin-300-italic.woff2` | font | 26 kB | `498427346abaf865` |
| `fonts/spectral-latin-300-normal.woff2` | font | 25 kB | `ba2572f5b1eec8cc` |
