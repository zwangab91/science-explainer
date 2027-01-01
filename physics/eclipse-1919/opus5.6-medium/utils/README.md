# Rebuild "The 1919 Eclipse"

Everything needed to make this film again, frame by frame. The film is drawn by the code here. No video generation model was used.

1. Download [eclipse-1919-rebuild.tar.gz](https://storage.googleapis.com/science-explainer-films/physics/eclipse-1919/opus5.6-medium/eclipse-1919-rebuild.tar.gz) (28 MB, SHA-256 `9ba1ade5a33f4d087b53bc7cae1ac6cde5045f0b6040bd226b606623b361202f`) and unpack it. It holds the code you see in this folder plus the fonts, pictures, data and recorded sound.
2. On an empty Ubuntu 24.04, run [prepare-ubuntu.sh](../../../shared/prepare-ubuntu.sh) once as root.
3. Follow [BUILD.md](BUILD.md). It gives the commands in order, how long each step takes, what was tested against the published film, and what can differ.

[INPUTS.md](INPUTS.md) lists every outside file with its source and licence, including those that are fetched rather than shared. The exact tool versions are in [versions.txt](versions.txt). General notes are in [Rebuilding a film](../../../shared/REBUILDING.md).

## Files that are only in the download

| File | Kind | Size | SHA-256 (first 16) |
|---|---|---|---|
| `inputs.sha256` | other | 2 kB | `1d9e4a427e88e890` |
| `audio/final-mix.flac` | other | 20,200 kB | `6eeea9e97e0f3a4c` |
| `audio/narration.flac` | other | 6,023 kB | `f5701aba47d0d642` |
| `fonts/Inter-Medium.otf` | other | 622 kB | `1e65171fccd6f445` |
| `fonts/Inter-Regular.otf` | other | 605 kB | `be6d709dcb730dda` |
| `fonts/Inter-SemiBold.otf` | other | 624 kB | `bd68706b7bf8b3c5` |
| `fonts/InterDisplay-Medium.otf` | other | 618 kB | `cf438d4cd4979fda` |
| `fonts/InterDisplay-Regular.otf` | other | 603 kB | `42263268dce7a121` |
| `fonts/InterDisplay-SemiBold.otf` | other | 619 kB | `12aec2b9f93d2c7a` |
