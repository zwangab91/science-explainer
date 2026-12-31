# Rebuild "The Equivalence Principle"

Everything needed to make this film again, frame by frame. The film is drawn by the code here. No video generation model was used.

1. Download [equivalence-principle-rebuild.tar.gz](https://storage.googleapis.com/science-explainer-films/physics/equivalence-principle/opus5.6-medium/equivalence-principle-rebuild.tar.gz) (40 MB, SHA-256 `6df27ca1f7a6bc96ccce038e06bab73f8d376a8c71e1faead3a758da286f71e4`) and unpack it. It holds the code you see in this folder plus the fonts, pictures, data and recorded sound.
2. On an empty Ubuntu 24.04, run [prepare-ubuntu.sh](../../../shared/prepare-ubuntu.sh) once as root.
3. Follow [BUILD.md](BUILD.md). It gives the commands in order, how long each step takes, what was tested against the published film, and what can differ.

[INPUTS.md](INPUTS.md) lists every outside file with its source and licence, including those that are fetched rather than shared. The exact tool versions are in [versions.txt](versions.txt). General notes are in [Rebuilding a film](../../../shared/REBUILDING.md).

## Files that are only in the download

| File | Kind | Size | SHA-256 (first 16) |
|---|---|---|---|
| `inputs.sha256` | other | 0 kB | `72268d6e9cd611f8` |
| `src/web/tex/clouds.png` | picture | 5,033 kB | `35c46d8b29651a99` |
| `src/web/tex/earth-blue-marble.jpg` | picture | 1,462 kB | `228deba2e4b60014` |
| `src/web/tex/earth-topology.png` | picture | 378 kB | `839b12da2e4dd346` |
| `src/web/tex/earth-water.png` | picture | 430 kB | `3a8132db56aac4e6` |
| `src/web/tex/wood.jpg` | picture | 414 kB | `3986fe3bd7d3c24b` |
| `audio/final-mix.flac` | other | 18,051 kB | `4b4293c596781b63` |
| `audio/final-mix.m4a` | other | 8,238 kB | `374f469105b3a24e` |
| `audio/narration.flac` | other | 6,075 kB | `1cf799b260800977` |
