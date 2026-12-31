# Rebuild "Quantum Tunnelling"

Everything needed to make this film again, frame by frame. The film is drawn by the code here. No video generation model was used.

1. Download [quantum-tunnelling-rebuild.tar.gz](https://storage.googleapis.com/science-explainer-films/physics/quantum-tunnelling/opus5.6-medium/quantum-tunnelling-rebuild.tar.gz) (46 MB, SHA-256 `2218a10bf402f02b0c390141c431909944e73541ea3c5b515e0851accaaa57fe`) and unpack it. It holds the code you see in this folder plus the fonts, pictures, data and recorded sound.
2. On an empty Ubuntu 24.04, run [prepare-ubuntu.sh](../../../shared/prepare-ubuntu.sh) once as root.
3. Follow [BUILD.md](BUILD.md). It gives the commands in order, how long each step takes, what was tested against the published film, and what can differ.

[INPUTS.md](INPUTS.md) lists every outside file with its source and licence, including those that are fetched rather than shared. The exact tool versions are in [versions.txt](versions.txt). General notes are in [Rebuilding a film](../../../shared/REBUILDING.md).

## Files that are only in the download

| File | Kind | Size | SHA-256 (first 16) |
|---|---|---|---|
| `inputs.sha256` | other | 1 kB | `3ea37aa7e4da92a9` |
| `src/web/alpha.bin` | binary data | 4,805 kB | `0211c28bbcd4ae97` |
| `src/web/fraunces-latin-wght-normal.woff2` | font | 38 kB | `bbcd950be662f580` |
| `src/web/proton.bin` | binary data | 3,845 kB | `26aa69da065409f1` |
| `src/web/stat.bin` | binary data | 29 kB | `a340330bde835cb2` |
| `src/web/wall.bin` | binary data | 7,382 kB | `bc8638b2ce1d8904` |
| `audio/film-sound.m4a` | other | 7,572 kB | `8afa3b2c8ac2ffa8` |
| `audio/final-mix.flac` | other | 17,867 kB | `f25e45a5f1ad374e` |
| `audio/narration.flac` | other | 5,365 kB | `12275d066f2650c0` |
| `fonts/InterDisplay-Medium.otf` | other | 618 kB | `cf438d4cd4979fda` |
| `fonts/InterDisplay-SemiBold.otf` | other | 619 kB | `12aec2b9f93d2c7a` |
