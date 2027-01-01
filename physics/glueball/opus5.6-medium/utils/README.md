# Rebuild "The Glueball"

Everything needed to make this film again, frame by frame. The film is drawn by the code here. No video generation model was used.

1. Download [glueball-rebuild.tar.gz](https://storage.googleapis.com/science-explainer-films/physics/glueball/opus5.6-medium/glueball-rebuild.tar.gz) (51 MB, SHA-256 `991d6eeddbcd3b9863eafee97b2b918d50aa58f5a4ec9baf6e9dbaba13995941`) and unpack it. It holds the code you see in this folder plus the fonts, pictures, data and recorded sound.
2. On an empty Ubuntu 24.04, run [prepare-ubuntu.sh](../../../shared/prepare-ubuntu.sh) once as root.
3. Follow [BUILD.md](BUILD.md). It gives the commands in order, how long each step takes, what was tested against the published film, and what can differ.

[INPUTS.md](INPUTS.md) lists every outside file with its source and licence, including those that are fetched rather than shared. The exact tool versions are in [versions.txt](versions.txt). General notes are in [Rebuilding a film](../../../shared/REBUILDING.md).

## Files that are only in the download

| File | Kind | Size | SHA-256 (first 16) |
|---|---|---|---|
| `inputs.sha256` | other | 1 kB | `b2e52fa90ed6d507` |
| `audio/final-mix.flac` | other | 34,608 kB | `81ff803ca1737592` |
| `audio/narration.flac` | other | 5,719 kB | `8ed68ca24475fa2e` |
| `audio/published.m4a` | other | 8,152 kB | `d4df8081284b036b` |
| `data/field.bin` | binary data | 2,654 kB | `765e2b155ec09dbf` |
| `fonts/cormorant-garamond-latin-500-normal.ttf` | font | 86 kB | `7305bfb75f8a7426` |
| `fonts/cormorant-garamond-latin-600-normal.ttf` | font | 86 kB | `1c076e57de46a878` |
| `fonts/inter-greek-400-normal.ttf` | font | 15 kB | `fe39d426fbb48a92` |
| `fonts/inter-latin-400-normal.ttf` | font | 67 kB | `253f4598e87e3738` |
| `fonts/inter-latin-500-normal.ttf` | font | 67 kB | `4f72af5834449595` |
| `fonts/inter-latin-600-normal.ttf` | font | 67 kB | `8fbce8860d2bdf77` |
