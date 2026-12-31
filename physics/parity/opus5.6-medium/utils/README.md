# Rebuild "Parity Violation"

Everything needed to make this film again, frame by frame. The film is drawn by the code here. No video generation model was used.

1. Download [parity-rebuild.tar.gz](https://storage.googleapis.com/science-explainer-films/physics/parity/opus5.6-medium/parity-rebuild.tar.gz) (25 MB, SHA-256 `b842da2f2d7e103008ea1a26ed2ec91c766aef1952822310a9c33942fd370124`) and unpack it. It holds the code you see in this folder plus the fonts, pictures, data and recorded sound.
2. On an empty Ubuntu 24.04, run [prepare-ubuntu.sh](../../../shared/prepare-ubuntu.sh) once as root.
3. Follow [BUILD.md](BUILD.md). It gives the commands in order, how long each step takes, what was tested against the published film, and what can differ.

[INPUTS.md](INPUTS.md) lists every outside file with its source and licence, including those that are fetched rather than shared. The exact tool versions are in [versions.txt](versions.txt). General notes are in [Rebuilding a film](../../../shared/REBUILDING.md).

## Files that are only in the download

| File | Kind | Size | SHA-256 (first 16) |
|---|---|---|---|
| `inputs.sha256` | other | 2 kB | `951c4ab4c9add2e4` |
| `src/fonts/cormorant-garamond-latin-400-italic.woff2` | font | 24 kB | `68ae5f35af83c08b` |
| `src/fonts/cormorant-garamond-latin-400-normal.woff2` | font | 23 kB | `37a031942ce32a60` |
| `src/fonts/cormorant-garamond-latin-500-italic.woff2` | font | 24 kB | `f68d6dac26b0f860` |
| `src/fonts/cormorant-garamond-latin-500-normal.woff2` | font | 24 kB | `dc618acccd057dd1` |
| `src/fonts/cormorant-garamond-latin-600-italic.woff2` | font | 24 kB | `30aa7c6b1dcee3df` |
| `src/fonts/cormorant-garamond-latin-600-normal.woff2` | font | 24 kB | `b31e87524dd46249` |
| `src/fonts/inter-greek-400-normal.woff2` | font | 7 kB | `000f2ed70e577d37` |
| `src/fonts/inter-greek-500-normal.woff2` | font | 7 kB | `3d948e42f8ea852b` |
| `src/fonts/inter-greek-600-normal.woff2` | font | 7 kB | `0bf4dd752c02e8aa` |
| `src/fonts/inter-latin-400-normal.woff2` | font | 23 kB | `96065785398c97f8` |
| `src/fonts/inter-latin-500-normal.woff2` | font | 24 kB | `7cf76116ec98713c` |
| `src/fonts/inter-latin-600-normal.woff2` | font | 24 kB | `0b0d840f821fa16a` |
| `audio/final-mix.flac` | other | 18,630 kB | `d6f6b9b8981a9b6a` |
| `audio/narration.flac` | other | 5,446 kB | `379ee85e36f4d77d` |
| `fonts/Inter-Medium.otf` | other | 622 kB | `1e65171fccd6f445` |
| `fonts/Inter-Regular.otf` | other | 605 kB | `be6d709dcb730dda` |
| `fonts/Inter-SemiBold.otf` | other | 624 kB | `bd68706b7bf8b3c5` |
| `fonts/LiberationSerif-Regular.ttf` | font | 394 kB | `705903ae1382f015` |
