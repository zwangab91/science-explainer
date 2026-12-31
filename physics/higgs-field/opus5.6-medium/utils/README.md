# Rebuild "The Higgs Field"

Everything needed to make this film again, frame by frame. The film is drawn by the code here. No video generation model was used.

1. Download [higgs-field-rebuild.tar.gz](https://storage.googleapis.com/science-explainer-films/physics/higgs-field/opus5.6-medium/higgs-field-rebuild.tar.gz) (39 MB, SHA-256 `f8d5dbcd4c1cb35be2d4cacaf9712ab6abafebe2811241763b614418ec8d622f`) and unpack it. It holds the code you see in this folder plus the fonts, pictures, data and recorded sound.
2. On an empty Ubuntu 24.04, run [prepare-ubuntu.sh](../../../shared/prepare-ubuntu.sh) once as root.
3. Follow [BUILD.md](BUILD.md). It gives the commands in order, how long each step takes, what was tested against the published film, and what can differ.

[INPUTS.md](INPUTS.md) lists every outside file with its source and licence, including those that are fetched rather than shared. The exact tool versions are in [versions.txt](versions.txt). General notes are in [Rebuilding a film](../../../shared/REBUILDING.md).

## Files that are only in the download

| File | Kind | Size | SHA-256 (first 16) |
|---|---|---|---|
| `inputs.sha256` | other | 2 kB | `3a8332af972ba37e` |
| `src/web/pl/both.png` | picture | 2,105 kB | `a4f58abd33ead2f8` |
| `src/web/pl/cut.png` | picture | 2,533 kB | `14530b5ff3bc10e8` |
| `src/web/pl/ratio.jpg` | picture | 143 kB | `a6c8b00000d6fd83` |
| `src/web/pl/scale.png` | picture | 2,142 kB | `a7aa4a9e5b5d9f38` |
| `src/web/pl/table.png` | picture | 1,993 kB | `1eb3ccc655fa3cb4` |
| `src/web/fonts/fraunces-latin-400-italic.woff2` | font | 23 kB | `cdda7cba3d213e89` |
| `src/web/fonts/fraunces-latin-400-normal.woff2` | font | 18 kB | `1a95c6de23c78235` |
| `src/web/fonts/fraunces-latin-600-normal.woff2` | font | 18 kB | `7d87ec174b20afa4` |
| `src/web/fonts/inter-latin-400-normal.woff2` | font | 23 kB | `96065785398c97f8` |
| `src/web/fonts/inter-latin-500-normal.woff2` | font | 24 kB | `7cf76116ec98713c` |
| `src/web/fonts/inter-latin-600-normal.woff2` | font | 24 kB | `0b0d840f821fa16a` |
| `audio/final-mix.flac` | other | 17,424 kB | `c80d5ea6e3942d99` |
| `audio/final-mix.m4a` | other | 7,068 kB | `a98177410fe69a63` |
| `audio/narration.flac` | other | 5,305 kB | `9d351528a6ce8cd0` |
