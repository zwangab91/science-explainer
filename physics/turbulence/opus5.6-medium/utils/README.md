# Rebuild "Turbulence"

Everything needed to make this film again, frame by frame. The film is drawn by the code here. No video generation model was used.

1. Download [turbulence-rebuild.tar.gz](https://storage.googleapis.com/science-explainer-films/physics/turbulence/opus5.6-medium/turbulence-rebuild.tar.gz) (51 MB, SHA-256 `0fb5c87406605b78e95159e2de1bca265ca3d083e3c83d71dfa88bbf81d6f476`) and unpack it. It holds the code you see in this folder plus the fonts, pictures, data and recorded sound.
2. On an empty Ubuntu 24.04, run [prepare-ubuntu.sh](../../../shared/prepare-ubuntu.sh) once as root.
3. Follow [BUILD.md](BUILD.md). It gives the commands in order, how long each step takes, what was tested against the published film, and what can differ.

[INPUTS.md](INPUTS.md) lists every outside file with its source and licence, including those that are fetched rather than shared. The exact tool versions are in [versions.txt](versions.txt). General notes are in [Rebuilding a film](../../../shared/REBUILDING.md).

## Files that are only in the download

| File | Kind | Size | SHA-256 (first 16) |
|---|---|---|---|
| `audio/final-mix.m4a` | other | 8,367 kB | `31f0fc5e9cde59e0` |
| `audio/mix.flac` | other | 36,467 kB | `f4a3286226d7207b` |
| `audio/vo.flac` | other | 5,842 kB | `89d3f86d924f6de3` |
| `fonts/cormorant-garamond-latin-500-italic.ttf` | font | 89 kB | `cb1408260e52aa39` |
| `fonts/cormorant-garamond-latin-500-normal.ttf` | font | 86 kB | `7305bfb75f8a7426` |
| `fonts/cormorant-garamond-latin-600-normal.ttf` | font | 86 kB | `1c076e57de46a878` |
| `fonts/dejavu.ttf` | font | 757 kB | `7da195a74c55bef9` |
| `fonts/inter-ext.ttf` | font | 82 kB | `73cae11a08cd8ff5` |
| `fonts/inter-greek-400-normal.ttf` | font | 15 kB | `fe39d426fbb48a92` |
| `fonts/inter-latin-400-normal.ttf` | font | 67 kB | `253f4598e87e3738` |
| `fonts/inter-latin-500-normal.ttf` | font | 67 kB | `4f72af5834449595` |
| `fonts/inter-latin-600-normal.ttf` | font | 67 kB | `8fbce8860d2bdf77` |
