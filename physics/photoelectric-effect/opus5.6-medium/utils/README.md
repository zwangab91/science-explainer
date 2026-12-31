# Rebuild "The Photoelectric Effect"

Everything needed to make this film again, frame by frame. The film is drawn by the code here. No video generation model was used.

1. Download [photoelectric-effect-rebuild.tar.gz](https://storage.googleapis.com/science-explainer-films/physics/photoelectric-effect/opus5.6-medium/photoelectric-effect-rebuild.tar.gz) (33 MB, SHA-256 `e7ef430358807a34f7bef11ac35a8370264f6a790c13b47de9b2059a1e653761`) and unpack it. It holds the code you see in this folder plus the fonts, pictures, data and recorded sound.
2. On an empty Ubuntu 24.04, run [prepare-ubuntu.sh](../../../shared/prepare-ubuntu.sh) once as root.
3. Follow [BUILD.md](BUILD.md). It gives the commands in order, how long each step takes, what was tested against the published film, and what can differ.

[INPUTS.md](INPUTS.md) lists every outside file with its source and licence, including those that are fetched rather than shared. The exact tool versions are in [versions.txt](versions.txt). General notes are in [Rebuilding a film](../../../shared/REBUILDING.md).

## Files that are only in the download

| File | Kind | Size | SHA-256 (first 16) |
|---|---|---|---|
| `inputs.sha256` | other | 1 kB | `d27790b57dcc78ab` |
| `audio/film-sound.m4a` | other | 7,937 kB | `8538e98fd88fd97f` |
| `audio/final-mix.flac` | other | 17,811 kB | `d39501ccbdb1ffcf` |
| `audio/narration.flac` | other | 5,813 kB | `86e9cbda3342970e` |
| `fonts/Inter-Bold.otf` | other | 626 kB | `00fd6f4691ee8884` |
| `fonts/Inter-Regular.otf` | other | 605 kB | `be6d709dcb730dda` |
| `fonts/Inter-SemiBold.otf` | other | 624 kB | `bd68706b7bf8b3c5` |
| `fonts/InterDisplay-Bold.otf` | other | 623 kB | `4253eed76d9014a4` |
| `fonts/InterDisplay-Medium.otf` | other | 618 kB | `cf438d4cd4979fda` |
| `fonts/InterDisplay-SemiBold.otf` | other | 619 kB | `12aec2b9f93d2c7a` |
