# Rebuild "Quantum Computing"

Everything needed to make this film again, frame by frame. The film is drawn by the code here. No video generation model was used.

1. Download [quantum-computing-rebuild.tar.gz](https://storage.googleapis.com/science-explainer-films/physics/quantum-computing/opus5.6-medium/quantum-computing-rebuild.tar.gz) (36 MB, SHA-256 `1e174b5bae02d4efea1687f8530b1ea47b33931045929095408d7106d59a0c3b`) and unpack it. It holds the code you see in this folder plus the fonts, pictures, data and recorded sound.
2. On an empty Ubuntu 24.04, run [prepare-ubuntu.sh](../../../shared/prepare-ubuntu.sh) once as root.
3. Follow [BUILD.md](BUILD.md). It gives the commands in order, how long each step takes, what was tested against the published film, and what can differ.

[INPUTS.md](INPUTS.md) lists every outside file with its source and licence, including those that are fetched rather than shared. The exact tool versions are in [versions.txt](versions.txt). General notes are in [Rebuilding a film](../../../shared/REBUILDING.md).

## Files that are only in the download

| File | Kind | Size | SHA-256 (first 16) |
|---|---|---|---|
| `inputs.sha256` | other | 1 kB | `5c1f4d45d1e5af86` |
| `src/web/fonts/fraunces-latin-500-normal.woff2` | font | 18 kB | `66bd9320d789886c` |
| `src/web/fonts/inter-latin-500-normal.woff2` | font | 24 kB | `7cf76116ec98713c` |
| `src/web/fonts/inter-latin-600-normal.woff2` | font | 24 kB | `0b0d840f821fa16a` |
| `audio/film-sound.m4a` | other | 8,478 kB | `8f635b8c3a85103f` |
| `audio/final-mix.flac` | other | 20,901 kB | `c5079112c34e2d43` |
| `audio/narration.flac` | other | 6,217 kB | `b397f7474567d3d1` |
