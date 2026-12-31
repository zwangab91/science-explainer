# Rebuild "Time Dilation"

Everything needed to make this film again, frame by frame. The film is drawn by the code here. No video generation model was used.

1. Download [muon-time-dilation-rebuild.tar.gz](https://storage.googleapis.com/science-explainer-films/physics/muon-time-dilation/opus5.6-medium/muon-time-dilation-rebuild.tar.gz) (70 MB, SHA-256 `7b80a57d1c19adc3d498db529dde429bc7537b88e205f98832e1ae9014071851`) and unpack it. It holds the code you see in this folder plus the fonts, pictures, data and recorded sound.
2. On an empty Ubuntu 24.04, run [prepare-ubuntu.sh](../../../shared/prepare-ubuntu.sh) once as root.
3. Follow [BUILD.md](BUILD.md). It gives the commands in order, how long each step takes, what was tested against the published film, and what can differ.

[INPUTS.md](INPUTS.md) lists every outside file with its source and licence, including those that are fetched rather than shared. The exact tool versions are in [versions.txt](versions.txt). General notes are in [Rebuilding a film](../../../shared/REBUILDING.md).

## Files that are only in the download

| File | Kind | Size | SHA-256 (first 16) |
|---|---|---|---|
| `inputs.sha256` | other | 2 kB | `66172d9cf4b1bd9a` |
| `src/data/dem2k.bin` | binary data | 16,777 kB | `6b21ce8b497ab342` |
| `src/data/earth-blue-marble.jpg` | picture | 1,462 kB | `228deba2e4b60014` |
| `src/data/earth-water.png` | picture | 430 kB | `3a8132db56aac4e6` |
| `src/data/h513.bin` | binary data | 1,053 kB | `d804fb58e689a0fc` |
| `src/data/hand.glb` | 3D model | 94 kB | `291790c14f7f88a7` |
| `src/data/terrain.jpg` | picture | 1,064 kB | `3800eb5b67a1d19a` |
| `src/fonts/fraunces-latin-400-italic.woff2` | font | 23 kB | `cdda7cba3d213e89` |
| `src/fonts/fraunces-latin-400-normal.woff2` | font | 18 kB | `1a95c6de23c78235` |
| `src/fonts/fraunces-latin-600-normal.woff2` | font | 18 kB | `7d87ec174b20afa4` |
| `src/fonts/inter-latin-400-normal.woff2` | font | 23 kB | `96065785398c97f8` |
| `src/fonts/inter-latin-500-normal.woff2` | font | 24 kB | `7cf76116ec98713c` |
| `src/fonts/inter-latin-600-normal.woff2` | font | 24 kB | `0b0d840f821fa16a` |
| `audio/final-mix.flac` | other | 38,120 kB | `17df902bf80d72a3` |
| `audio/final-mix.m4a` | other | 7,899 kB | `2b4e2b2de2412caf` |
| `audio/narration.flac` | other | 5,265 kB | `bb80f967c083e7ea` |
| `fonts/LiberationSerif-Regular.ttf` | font | 394 kB | `705903ae1382f015` |
