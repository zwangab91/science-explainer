# Rebuild "The Double Slit"

Everything needed to make this film again, frame by frame. The film is drawn by the code here. No video generation model was used.

1. Download [double-slit-rebuild.tar.gz](https://storage.googleapis.com/science-explainer-films/physics/double-slit/opus5.6-medium/double-slit-rebuild.tar.gz) (45 MB, SHA-256 `b81b1c01ce414d3fd1af1416f8e44a3596b856a07ca41cab27c6f9c5f142a7d5`) and unpack it. It holds the code you see in this folder plus the fonts, pictures, data and recorded sound.
2. On an empty Ubuntu 24.04, run [prepare-ubuntu.sh](../../../shared/prepare-ubuntu.sh) once as root.
3. Follow [BUILD.md](BUILD.md). It gives the commands in order, how long each step takes, what was tested against the published film, and what can differ.

[INPUTS.md](INPUTS.md) lists every outside file with its source and licence, including those that are fetched rather than shared. The exact tool versions are in [versions.txt](versions.txt). General notes are in [Rebuilding a film](../../../shared/REBUILDING.md).

## Files that are only in the download

| File | Kind | Size | SHA-256 (first 16) |
|---|---|---|---|
| `inputs.sha256` | other | 1 kB | `a16a77f1048fbe40` |
| `audio/final-mix.flac` | other | 37,341 kB | `c3697f5b59df4bd9` |
| `audio/narration.flac` | other | 5,450 kB | `47e8b1262211315c` |
| `tex/earth-blue-marble.jpg` | picture | 1,462 kB | `228deba2e4b60014` |
| `tex/earth-night.jpg` | picture | 715 kB | `355ab23dd1323315` |
| `fonts/cormorant-garamond-latin-500-normal.woff2` | font | 24 kB | `dc618acccd057dd1` |
| `fonts/cormorant-garamond-latin-600-italic.woff2` | font | 24 kB | `30aa7c6b1dcee3df` |
| `fonts/inter-latin-400-normal.woff2` | font | 23 kB | `96065785398c97f8` |
| `fonts/inter-latin-500-normal.woff2` | font | 24 kB | `7cf76116ec98713c` |
