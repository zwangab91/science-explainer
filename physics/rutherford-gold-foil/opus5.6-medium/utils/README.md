# Rebuild "Rutherford's Gold Foil"

Everything needed to make this film again, frame by frame. The film is drawn by the code here. No video generation model was used.

1. Download [rutherford-gold-foil-rebuild.tar.gz](https://storage.googleapis.com/science-explainer-films/physics/rutherford-gold-foil/opus5.6-medium/rutherford-gold-foil-rebuild.tar.gz) (29 MB, SHA-256 `630188c5867830e2104f205f6aef2b453800319d1b3f6f967650d409a2e43807`) and unpack it. It holds the code you see in this folder plus the fonts, pictures, data and recorded sound.
2. On an empty Ubuntu 24.04, run [prepare-ubuntu.sh](../../../shared/prepare-ubuntu.sh) once as root.
3. Follow [BUILD.md](BUILD.md). It gives the commands in order, how long each step takes, what was tested against the published film, and what can differ.

[INPUTS.md](INPUTS.md) lists every outside file with its source and licence, including those that are fetched rather than shared. The exact tool versions are in [versions.txt](versions.txt). General notes are in [Rebuilding a film](../../../shared/REBUILDING.md).

## Files that are only in the download

| File | Kind | Size | SHA-256 (first 16) |
|---|---|---|---|
| `inputs.sha256` | other | 1 kB | `aa4e9a77ef0f5bf8` |
| `src/webfonts/fraunces-latin-400-normal.woff2` | font | 18 kB | `1a95c6de23c78235` |
| `src/webfonts/fraunces-latin-600-normal.woff2` | font | 18 kB | `7d87ec174b20afa4` |
| `src/webfonts/inter-latin-400-normal.woff2` | font | 23 kB | `96065785398c97f8` |
| `src/webfonts/inter-latin-500-normal.woff2` | font | 24 kB | `7cf76116ec98713c` |
| `audio/film-sound.m4a` | other | 7,956 kB | `bc237c71bcff5419` |
| `audio/final-mix.flac` | other | 14,868 kB | `4e0632407c6cb2f9` |
| `audio/narration.flac` | other | 5,614 kB | `2726f0ed229eb222` |
| `fonts/LiberationSerif-Bold.ttf` | font | 370 kB | `9e66c25e20868756` |
| `fonts/LiberationSerif-Regular.ttf` | font | 394 kB | `705903ae1382f015` |
