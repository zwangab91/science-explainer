# Rebuild "The Quantum Eraser"

Everything needed to make this film again, frame by frame. The film is drawn by the code here. No video generation model was used.

1. Download [quantum-eraser-rebuild.tar.gz](https://storage.googleapis.com/science-explainer-films/physics/quantum-eraser/opus5.6-medium/quantum-eraser-rebuild.tar.gz) (54 MB, SHA-256 `3a689b432c880d965aa141e20c20c298ec0566e6b1195a8ec3edcfd82765a8f7`) and unpack it. It holds the code you see in this folder plus the fonts, pictures, data and recorded sound.
2. On an empty Ubuntu 24.04, run [prepare-ubuntu.sh](../../../shared/prepare-ubuntu.sh) once as root.
3. Follow [BUILD.md](BUILD.md). It gives the commands in order, how long each step takes, what was tested against the published film, and what can differ.

[INPUTS.md](INPUTS.md) lists every outside file with its source and licence, including those that are fetched rather than shared. The exact tool versions are in [versions.txt](versions.txt). General notes are in [Rebuilding a film](../../../shared/REBUILDING.md).

## Files that are only in the download

| File | Kind | Size | SHA-256 (first 16) |
|---|---|---|---|
| `elevation-tiles.sha256` | other | 7 kB | `a7d6ce2a46bccc5a` |
| `inputs.sha256` | other | 1 kB | `df277497335492d2` |
| `src/web/dem.bin` | binary data | 2,753 kB | `1a462884197626eb` |
| `audio/film-sound.m4a` | other | 8,883 kB | `bfbd90ebc04cfffe` |
| `audio/final-mix.flac` | other | 38,737 kB | `a0747c83de119115` |
| `audio/narration.flac` | other | 6,100 kB | `53da9d1ffcb15936` |
