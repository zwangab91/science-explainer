# Rebuild "Feynman Diagrams"

Everything needed to make this film again, frame by frame. The film is drawn by the code here. No video generation model was used.

1. Download [feynman-diagrams-rebuild.tar.gz](https://storage.googleapis.com/science-explainer-films/physics/feynman-diagrams/opus5.6-medium/feynman-diagrams-rebuild.tar.gz) (80 MB, SHA-256 `9b225e6219a1e0e2c1f9401b3feff426a609e10c88cd7b433a67f1d22661094b`) and unpack it. It holds the code you see in this folder plus the fonts, pictures, data and recorded sound.
2. On an empty Ubuntu 24.04, run [prepare-ubuntu.sh](../../../shared/prepare-ubuntu.sh) once as root.
3. Follow [BUILD.md](BUILD.md). It gives the commands in order, how long each step takes, what was tested against the published film, and what can differ.

[INPUTS.md](INPUTS.md) lists every outside file with its source and licence, including those that are fetched rather than shared. The exact tool versions are in [versions.txt](versions.txt). General notes are in [Rebuilding a film](../../../shared/REBUILDING.md).

## Files that are only in the download

| File | Kind | Size | SHA-256 (first 16) |
|---|---|---|---|
| `.gitignore` | other | 0 kB | `dbe1e68dcff9c643` |
| `inputs.sha256` | other | 2 kB | `e00c772a3cfa2101` |
| `audio/final-mix.flac` | other | 33,354 kB | `d21d628b24d49260` |
| `audio/final-mix.m4a` | other | 8,034 kB | `d518df7181247961` |
| `audio/narration.flac` | other | 5,314 kB | `4d4a5718481604f5` |
| `plates/van_close_base.exr` | rendered picture data | 5,888 kB | `3871641dab11e598` |
| `plates/van_close_red.exr` | rendered picture data | 6,357 kB | `b83cefded33bb698` |
| `plates/van_wide_base.exr` | rendered picture data | 6,662 kB | `6ecfeb205e56e29d` |
| `plates/van_wide_green.exr` | rendered picture data | 7,020 kB | `b847717ee8fb93f0` |
| `plates/van_wide_red.exr` | rendered picture data | 6,697 kB | `b8cefa2fda3c02c1` |
| `data/diag5.pkl` | other | 607 kB | `1bee054eea29a72a` |
| `fonts/cormorant-garamond-latin-500-italic.ttf` | font | 89 kB | `cb1408260e52aa39` |
| `fonts/cormorant-garamond-latin-500-normal.ttf` | font | 86 kB | `7305bfb75f8a7426` |
| `fonts/cormorant-garamond-latin-600-normal.ttf` | font | 86 kB | `1c076e57de46a878` |
| `fonts/dejavu.ttf` | font | 757 kB | `7da195a74c55bef9` |
| `fonts/inter-ext.ttf` | font | 82 kB | `73cae11a08cd8ff5` |
| `fonts/inter-greek-400-normal.ttf` | font | 15 kB | `fe39d426fbb48a92` |
| `fonts/inter-latin-400-normal.ttf` | font | 67 kB | `253f4598e87e3738` |
| `fonts/inter-latin-500-normal.ttf` | font | 67 kB | `4f72af5834449595` |
| `fonts/inter-latin-600-normal.ttf` | font | 67 kB | `8fbce8860d2bdf77` |
| `fonts/myn-greek.ttf` | font | 25 kB | `9ea765611d0e3af1` |
| `fonts/myn-latin.ttf` | font | 137 kB | `8db10a27810f161e` |
