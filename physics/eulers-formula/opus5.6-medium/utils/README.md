# Rebuild "Euler's Formula"

Everything needed to make this film again, frame by frame. The film is drawn by the code here. No video generation model was used.

1. Download [eulers-formula-rebuild.tar.gz](https://storage.googleapis.com/science-explainer-films/physics/eulers-formula/opus5.6-medium/eulers-formula-rebuild.tar.gz) (54 MB, SHA-256 `85be0d8fb9b0aec562ccbc1ee1bc5362e60b709818c84fc4e11522ba8c99be76`) and unpack it. It holds the code you see in this folder plus the fonts, pictures, data and recorded sound.
2. On an empty Ubuntu 24.04, run [prepare-ubuntu.sh](../../../shared/prepare-ubuntu.sh) once as root.
3. Follow [BUILD.md](BUILD.md). It gives the commands in order, how long each step takes, what was tested against the published film, and what can differ.

[INPUTS.md](INPUTS.md) lists every outside file with its source and licence, including those that are fetched rather than shared. The exact tool versions are in [versions.txt](versions.txt). General notes are in [Rebuilding a film](../../../shared/REBUILDING.md).

## Files that are only in the download

| File | Kind | Size | SHA-256 (first 16) |
|---|---|---|---|
| `src/web/m/walker.glb` | 3D model | 821 kB | `ceb6a89d7be3a7cc` |
| `src/web/fonts/KaTeX_Main-Regular.ttf` | font | 54 kB | `d0332f52868370fd` |
| `src/web/fonts/KaTeX_Math-Italic.ttf` | font | 31 kB | `08ce98e51b04d589` |
| `src/web/fonts/cormorant-garamond-latin-500-italic.ttf` | font | 89 kB | `cb1408260e52aa39` |
| `src/web/fonts/cormorant-garamond-latin-600-normal.ttf` | font | 86 kB | `1c076e57de46a878` |
| `src/web/fonts/inter-latin-500-normal.ttf` | font | 67 kB | `4f72af5834449595` |
| `src/web/fonts/inter-latin-600-normal.ttf` | font | 67 kB | `8fbce8860d2bdf77` |
| `recorded/final-mix.m4a` | other | 7,904 kB | `96a9478c37174f75` |
| `recorded/mix.flac` | other | 40,111 kB | `a33fe3ef63f3a317` |
| `recorded/narration.flac` | other | 4,953 kB | `14f87e5453aec8f1` |
