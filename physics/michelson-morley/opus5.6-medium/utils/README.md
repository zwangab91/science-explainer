# Rebuild "The Michelson–Morley Experiment"

Everything needed to make this film again, frame by frame. The film is drawn by the code here. No video generation model was used.

1. Download [michelson-morley-rebuild.tar.gz](https://storage.googleapis.com/science-explainer-films/physics/michelson-morley/opus5.6-medium/michelson-morley-rebuild.tar.gz) (36 MB, SHA-256 `9c09465a4a6da3fa570f155e9aa992cb445d3b3fb719ddfef0957bb9de8ba8f6`) and unpack it. It holds the code you see in this folder plus the fonts, pictures, data and recorded sound.
2. On an empty Ubuntu 24.04, run [prepare-ubuntu.sh](../../../shared/prepare-ubuntu.sh) once as root.
3. Follow [BUILD.md](BUILD.md). It gives the commands in order, how long each step takes, what was tested against the published film, and what can differ.

[INPUTS.md](INPUTS.md) lists every outside file with its source and licence, including those that are fetched rather than shared. The exact tool versions are in [versions.txt](versions.txt). General notes are in [Rebuilding a film](../../../shared/REBUILDING.md).

## Files that are only in the download

| File | Kind | Size | SHA-256 (first 16) |
|---|---|---|---|
| `inputs.sha256` | other | 1 kB | `71db51fac2233f3a` |
| `audio/final-mix.flac` | other | 18,667 kB | `29fadb3c4276bb3e` |
| `audio/final-mix.m4a` | other | 8,638 kB | `d4809367d91ea66d` |
| `audio/narration.flac` | other | 5,551 kB | `5c13cd2abd72718c` |
| `fonts/Inter-Medium.otf` | other | 622 kB | `1e65171fccd6f445` |
| `fonts/Inter-Regular.otf` | other | 605 kB | `be6d709dcb730dda` |
| `fonts/Inter-SemiBold.otf` | other | 624 kB | `bd68706b7bf8b3c5` |
| `fonts/InterDisplay-Medium.otf` | other | 618 kB | `cf438d4cd4979fda` |
| `fonts/InterDisplay-Regular.otf` | other | 603 kB | `42263268dce7a121` |
| `fonts/InterDisplay-SemiBold.otf` | other | 619 kB | `12aec2b9f93d2c7a` |
| `textures/earth_bump_roughness_clouds_4096.jpg` | picture | 1,508 kB | `0796f4211c209d1a` |
| `textures/earth_day_4096.jpg` | picture | 473 kB | `cd7712d3e891425d` |
| `textures/earth_night_4096.jpg` | picture | 267 kB | `17a868f79c7be40f` |
