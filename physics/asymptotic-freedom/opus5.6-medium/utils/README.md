# Rebuild "Asymptotic Freedom"

Everything needed to make this film again, frame by frame. The film is drawn by the code here. No video generation model was used.

1. Download [asymptotic-freedom-rebuild.tar.gz](https://storage.googleapis.com/science-explainer-films/physics/asymptotic-freedom/opus5.6-medium/asymptotic-freedom-rebuild.tar.gz) (28 MB, SHA-256 `70a8f050af4ba4abee681223ad6025a3ddf03de3c29e65652ff5e187467a6dfd`) and unpack it. It holds the code you see in this folder plus the fonts, pictures, data and recorded sound.
2. On an empty Ubuntu 24.04, run [prepare-ubuntu.sh](../../../shared/prepare-ubuntu.sh) once as root.
3. Follow [BUILD.md](BUILD.md). It gives the commands in order, how long each step takes, what was tested against the published film, and what can differ.

[INPUTS.md](INPUTS.md) lists every outside file with its source and licence, including those that are fetched rather than shared. The exact tool versions are in [versions.txt](versions.txt). General notes are in [Rebuilding a film](../../../shared/REBUILDING.md).

## Files that are only in the download

| File | Kind | Size | SHA-256 (first 16) |
|---|---|---|---|
| `inputs.sha256` | other | 1 kB | `f03811a33ae6f904` |
| `audio/final-mix.flac` | other | 22,041 kB | `5954b89fb3c23022` |
| `audio/narration.flac` | other | 6,260 kB | `23555bea3ee3c564` |
| `fonts/jost-latin-300-normal.woff2` | font | 9 kB | `b37daec428431e12` |
| `fonts/jost-latin-400-normal.woff2` | font | 9 kB | `9e0fb8dce108cb25` |
| `fonts/jost-latin-500-normal.woff2` | font | 10 kB | `6f2563b5f4258566` |
