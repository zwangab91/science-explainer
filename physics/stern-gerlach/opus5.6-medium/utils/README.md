# Rebuild "Quantum Spin"

Everything needed to make this film again, frame by frame. The film is drawn by the code here. No video generation model was used.

1. Download [stern-gerlach-rebuild.tar.gz](https://storage.googleapis.com/science-explainer-films/physics/stern-gerlach/opus5.6-medium/stern-gerlach-rebuild.tar.gz) (23 MB, SHA-256 `327764c0d6237fbfddb57c02f44d9e663821bee707adb5380d0c83cba4ddba64`) and unpack it. It holds the code you see in this folder plus the fonts, pictures, data and recorded sound.
2. On an empty Ubuntu 24.04, run [prepare-ubuntu.sh](../../../shared/prepare-ubuntu.sh) once as root.
3. Follow [BUILD.md](BUILD.md). It gives the commands in order, how long each step takes, what was tested against the published film, and what can differ.

[INPUTS.md](INPUTS.md) lists every outside file with its source and licence, including those that are fetched rather than shared. The exact tool versions are in [versions.txt](versions.txt). General notes are in [Rebuilding a film](../../../shared/REBUILDING.md).

## Files that are only in the download

| File | Kind | Size | SHA-256 (first 16) |
|---|---|---|---|
| `src/app/d/bmap.png` | picture | 6 kB | `a7fefb66088f94a8` |
| `src/app/d/plate_cl.png` | picture | 24 kB | `9609aeda17f86297` |
| `src/app/d/plate_off.png` | picture | 4 kB | `8569a3be0591faff` |
| `src/app/d/plate_q.png` | picture | 30 kB | `84123a16049a72bd` |
| `data/final-mix.flac` | other | 17,515 kB | `e6b3dc1b82cdbc94` |
| `data/narration.flac` | other | 5,514 kB | `ad782adcf3bc48e7` |
| `fonts/fraunces-latin-400-normal.woff2` | font | 18 kB | `1a95c6de23c78235` |
| `fonts/fraunces-latin-600-normal.woff2` | font | 18 kB | `7d87ec174b20afa4` |
| `fonts/inter-latin-400-normal.woff2` | font | 23 kB | `96065785398c97f8` |
| `fonts/inter-latin-500-normal.woff2` | font | 24 kB | `7cf76116ec98713c` |
