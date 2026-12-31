# Rebuild "General Relativity"

Everything needed to make this film again, frame by frame. The film is drawn by the code here. No video generation model was used.

1. Download [general-relativity-rebuild.tar.gz](https://storage.googleapis.com/science-explainer-films/physics/general-relativity/opus5.6-medium/general-relativity-rebuild.tar.gz) (25 MB, SHA-256 `973ad3391601b0848b437f89881ee4d48889401ea1118fd74b890ecc409b148a`) and unpack it. It holds the code you see in this folder plus the fonts, pictures, data and recorded sound.
2. On an empty Ubuntu 24.04, run [prepare-ubuntu.sh](../../../shared/prepare-ubuntu.sh) once as root.
3. Follow [BUILD.md](BUILD.md). It gives the commands in order, how long each step takes, what was tested against the published film, and what can differ.

[INPUTS.md](INPUTS.md) lists every outside file with its source and licence, including those that are fetched rather than shared. The exact tool versions are in [versions.txt](versions.txt). General notes are in [Rebuilding a film](../../../shared/REBUILDING.md).

## Files that are only in the download

| File | Kind | Size | SHA-256 (first 16) |
|---|---|---|---|
| `inputs.sha256` | other | 1 kB | `9b5d4ea9f46f4c93` |
| `src/tex/earth-blue-marble.jpg` | picture | 1,462 kB | `228deba2e4b60014` |
| `src/tex/earth-night.jpg` | picture | 715 kB | `355ab23dd1323315` |
| `src/tex/earth-water.png` | picture | 430 kB | `3a8132db56aac4e6` |
| `audio/final-mix.flac` | other | 15,924 kB | `3be38d8e83846787` |
| `audio/narration.flac` | other | 5,510 kB | `667abb684f516918` |
| `fonts/Inter-Medium.otf` | other | 622 kB | `1e65171fccd6f445` |
| `fonts/Inter-Regular.otf` | other | 605 kB | `be6d709dcb730dda` |
| `fonts/Inter-SemiBold.otf` | other | 624 kB | `bd68706b7bf8b3c5` |
| `fonts/InterDisplay-Medium.otf` | other | 618 kB | `cf438d4cd4979fda` |
| `fonts/InterDisplay-Regular.otf` | other | 603 kB | `42263268dce7a121` |
| `fonts/InterDisplay-SemiBold.otf` | other | 619 kB | `12aec2b9f93d2c7a` |
