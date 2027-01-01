# Rebuild "Why Fast Objects Look Rotated"

Everything needed to make this film again, frame by frame. The film is drawn by the code here. No video generation model was used.

1. Download [rotated-objects-rebuild.tar.gz](https://storage.googleapis.com/science-explainer-films/physics/rotated-objects/opus5.6-medium/rotated-objects-rebuild.tar.gz) (51 MB, SHA-256 `7270b1843a192b7b1461f52faf307596df274682b198ac06dd2650af662b9e97`) and unpack it. It holds the code you see in this folder plus the fonts, pictures, data and recorded sound.
2. On an empty Ubuntu 24.04, run [prepare-ubuntu.sh](../../../shared/prepare-ubuntu.sh) once as root.
3. Follow [BUILD.md](BUILD.md). It gives the commands in order, how long each step takes, what was tested against the published film, and what can differ.

[INPUTS.md](INPUTS.md) lists every outside file with its source and licence, including those that are fetched rather than shared. The exact tool versions are in [versions.txt](versions.txt). General notes are in [Rebuilding a film](../../../shared/REBUILDING.md).

## Files that are only in the download

| File | Kind | Size | SHA-256 (first 16) |
|---|---|---|---|
| `inputs.sha256` | other | 1 kB | `ba6e19b4615f2005` |
| `img/cube.png` | picture | 82 kB | `2d6b773b0e380bb2` |
| `img/frame.png` | picture | 349 kB | `240123489c9b901a` |
| `img/sphere.png` | picture | 143 kB | `c960bc70c405e048` |
| `audio/final-mix.flac` | other | 35,788 kB | `e412651350d6550b` |
| `audio/final-mix.m4a` | other | 8,569 kB | `b8957700e3b5a722` |
| `audio/narration.flac` | other | 5,762 kB | `7e9e0f846939e736` |
| `fonts/cormorant-garamond-latin-500-normal.ttf` | font | 86 kB | `7305bfb75f8a7426` |
| `fonts/cormorant-garamond-latin-600-normal.ttf` | font | 86 kB | `1c076e57de46a878` |
| `fonts/inter-latin-400-normal.ttf` | font | 67 kB | `253f4598e87e3738` |
| `fonts/inter-latin-500-normal.ttf` | font | 67 kB | `4f72af5834449595` |
| `fonts/inter-latin-600-normal.ttf` | font | 67 kB | `8fbce8860d2bdf77` |
