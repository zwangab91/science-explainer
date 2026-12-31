# Rebuild "Entanglement and Bell's Theorem"

Everything needed to make this film again, frame by frame. The film is drawn by the code here. No video generation model was used.

1. Download [entanglement-rebuild.tar.gz](https://storage.googleapis.com/science-explainer-films/physics/entanglement/opus5.6-medium/entanglement-rebuild.tar.gz) (28 MB, SHA-256 `3c1461e3a9ba62987c985646580af28e359befbcb4bd7af42483c2f5101e217c`) and unpack it. It holds the code you see in this folder plus the fonts, pictures, data and recorded sound.
2. On an empty Ubuntu 24.04, run [prepare-ubuntu.sh](../../../shared/prepare-ubuntu.sh) once as root.
3. Follow [BUILD.md](BUILD.md). It gives the commands in order, how long each step takes, what was tested against the published film, and what can differ.

[INPUTS.md](INPUTS.md) lists every outside file with its source and licence, including those that are fetched rather than shared. The exact tool versions are in [versions.txt](versions.txt). General notes are in [Rebuilding a film](../../../shared/REBUILDING.md).

## Files that are only in the download

| File | Kind | Size | SHA-256 (first 16) |
|---|---|---|---|
| `inputs.sha256` | other | 1 kB | `dd281531b10202c1` |
| `src/tex/earth-blue-marble.jpg` | picture | 1,462 kB | `228deba2e4b60014` |
| `src/tex/earth-night.jpg` | picture | 715 kB | `355ab23dd1323315` |
| `src/tex/earth-water.png` | picture | 430 kB | `3a8132db56aac4e6` |
| `audio/mix.flac` | other | 19,512 kB | `bc008aeb186f8e18` |
| `audio/narration.flac` | other | 6,384 kB | `35be49f1e92b942b` |
| `fonts/fraunces-latin-400-italic.woff2` | font | 23 kB | `cdda7cba3d213e89` |
| `fonts/fraunces-latin-600-normal.woff2` | font | 18 kB | `7d87ec174b20afa4` |
| `fonts/inter-latin-400-normal.woff2` | font | 23 kB | `96065785398c97f8` |
| `fonts/inter-latin-600-normal.woff2` | font | 24 kB | `0b0d840f821fa16a` |
| `fonts/inter-latin-700-normal.woff2` | font | 24 kB | `cb93c65d81cf7b6e` |
