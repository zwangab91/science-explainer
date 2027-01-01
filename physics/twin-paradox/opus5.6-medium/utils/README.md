# Rebuild "The Twin Paradox"

Everything needed to make this film again, frame by frame. The film is drawn by the code here. No video generation model was used.

1. Download [twin-paradox-rebuild.tar.gz](https://storage.googleapis.com/science-explainer-films/physics/twin-paradox/opus5.6-medium/twin-paradox-rebuild.tar.gz) (93 MB, SHA-256 `8cfa0628098f75d6ca31521f735a230ffa4ae12981f860284bc4126e61c8e859`) and unpack it. It holds the code you see in this folder plus the fonts, pictures, data and recorded sound.
2. On an empty Ubuntu 24.04, run [prepare-ubuntu.sh](../../../shared/prepare-ubuntu.sh) once as root.
3. Follow [BUILD.md](BUILD.md). It gives the commands in order, how long each step takes, what was tested against the published film, and what can differ.

[INPUTS.md](INPUTS.md) lists every outside file with its source and licence, including those that are fetched rather than shared. The exact tool versions are in [versions.txt](versions.txt). General notes are in [Rebuilding a film](../../../shared/REBUILDING.md).

## Files that are only in the download

| File | Kind | Size | SHA-256 (first 16) |
|---|---|---|---|
| `inputs.sha256` | other | 2 kB | `958daa8b71d45ff0` |
| `audio/film-sound.m4a` | other | 23,538 kB | `9a076e310b52745b` |
| `audio/final-mix.flac` | other | 50,930 kB | `084b1329b258da89` |
| `audio/narration.flac` | other | 15,925 kB | `9a4fc5f469d363f5` |
| `fonts/Inter-Regular.otf` | other | 605 kB | `be6d709dcb730dda` |
| `fonts/Inter-SemiBold.otf` | other | 624 kB | `bd68706b7bf8b3c5` |
| `fonts/JetBrainsMono-Regular.ttf` | font | 267 kB | `bb03b32b13f66bb7` |
| `fonts/fraunces-latin-300-italic.woff2` | font | 23 kB | `2e75a31f73baa1f1` |
| `fonts/fraunces-latin-300-normal.woff2` | font | 18 kB | `e3e7cc0a1ab66b9d` |
| `fonts/fraunces-latin-400-normal.woff2` | font | 18 kB | `1a95c6de23c78235` |
| `textures/earth-blue-marble.jpg` | picture | 1,462 kB | `228deba2e4b60014` |
| `textures/earth-night.jpg` | picture | 715 kB | `355ab23dd1323315` |
| `textures/earth-water.png` | picture | 430 kB | `3a8132db56aac4e6` |
