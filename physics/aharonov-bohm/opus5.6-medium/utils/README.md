# Rebuild "The Aharonov–Bohm Effect"

Everything needed to make this film again, frame by frame. The film is drawn by the code here. No video generation model was used.

1. Download [aharonov-bohm-rebuild.tar.gz](https://storage.googleapis.com/science-explainer-films/physics/aharonov-bohm/opus5.6-medium/aharonov-bohm-rebuild.tar.gz) (52 MB, SHA-256 `32657951d5a0f136be3894b83e6c434b3c4dd557e5fefd7f6a12aa1dda207d9d`) and unpack it. It holds the code you see in this folder plus the fonts, pictures, data and recorded sound.
2. On an empty Ubuntu 24.04, run [prepare-ubuntu.sh](../../../shared/prepare-ubuntu.sh) once as root.
3. Follow [BUILD.md](BUILD.md). It gives the commands in order, how long each step takes, what was tested against the published film, and what can differ.

[INPUTS.md](INPUTS.md) lists every outside file with its source and licence, including those that are fetched rather than shared. The exact tool versions are in [versions.txt](versions.txt). General notes are in [Rebuilding a film](../../../shared/REBUILDING.md).

## Files that are only in the download

| File | Kind | Size | SHA-256 (first 16) |
|---|---|---|---|
| `inputs.sha256` | other | 1 kB | `cb4d9c58efb91d38` |
| `audio/final-mix.flac` | other | 37,475 kB | `3407f2f331dec592` |
| `audio/narration.flac` | other | 6,158 kB | `4c667f3861b64d70` |
| `data/st_0.000.npy.xz` | other | 7,753 kB | `34756a61aa362515` |
| `fonts/cormorant-garamond-latin-500-italic.ttf` | font | 89 kB | `cb1408260e52aa39` |
| `fonts/cormorant-garamond-latin-500-normal.ttf` | font | 86 kB | `7305bfb75f8a7426` |
| `fonts/cormorant-garamond-latin-600-normal.ttf` | font | 86 kB | `1c076e57de46a878` |
| `fonts/inter-latin-400-normal.ttf` | font | 67 kB | `253f4598e87e3738` |
| `fonts/inter-latin-500-normal.ttf` | font | 67 kB | `4f72af5834449595` |
| `fonts/inter-latin-600-normal.ttf` | font | 67 kB | `8fbce8860d2bdf77` |
