# Rebuild "GPS and Einstein"

Everything needed to make this film again, frame by frame. The film is drawn by the code here. No video generation model was used.

1. Download [gps-and-einstein-rebuild.tar.gz](https://storage.googleapis.com/science-explainer-films/physics/gps-and-einstein/opus5.6-medium/gps-and-einstein-rebuild.tar.gz) (33 MB, SHA-256 `d72e8f308d5abd3aa7d77dae8f9300be8b84d9247aba8e67a83e34f39c6bd9d8`) and unpack it. It holds the code you see in this folder plus the fonts, pictures, data and recorded sound.
2. On an empty Ubuntu 24.04, run [prepare-ubuntu.sh](../../../shared/prepare-ubuntu.sh) once as root.
3. Follow [BUILD.md](BUILD.md). It gives the commands in order, how long each step takes, what was tested against the published film, and what can differ.

[INPUTS.md](INPUTS.md) lists every outside file with its source and licence, including those that are fetched rather than shared. The exact tool versions are in [versions.txt](versions.txt). General notes are in [Rebuilding a film](../../../shared/REBUILDING.md).

## Files that are only in the download

| File | Kind | Size | SHA-256 (first 16) |
|---|---|---|---|
| `inputs.sha256` | other | 2 kB | `eabb3f9b23b3921e` |
| `audio/final-mix.flac` | other | 18,271 kB | `7afbb91c8c2495f0` |
| `audio/final-mix.m4a` | other | 7,933 kB | `0ca6f951b3aef404` |
| `audio/narration.flac` | other | 5,862 kB | `0dec0d1c2ce4beae` |
| `fonts/LiberationSerif-Regular.ttf` | font | 394 kB | `705903ae1382f015` |
| `textures/ny.jpg` | picture | 1,199 kB | `0f35c25b1fc8367d` |
