# Rebuild "E = mc²"

Everything needed to make this film again, frame by frame. The film is drawn by the code here. No video generation model was used.

1. Download [emc2-rebuild.tar.gz](https://storage.googleapis.com/science-explainer-films/physics/emc2/opus5.6-medium/emc2-rebuild.tar.gz) (34 MB, SHA-256 `91dcda4ac3f67831838d1246e72097e6f6c2bfafcca196834495d4693eb73fbf`) and unpack it. It holds the code you see in this folder plus the fonts, pictures, data and recorded sound.
2. On an empty Ubuntu 24.04, run [prepare-ubuntu.sh](../../../shared/prepare-ubuntu.sh) once as root.
3. Follow [BUILD.md](BUILD.md). It gives the commands in order, how long each step takes, what was tested against the published film, and what can differ.

[INPUTS.md](INPUTS.md) lists every outside file with its source and licence, including those that are fetched rather than shared. The exact tool versions are in [versions.txt](versions.txt). General notes are in [Rebuilding a film](../../../shared/REBUILDING.md).

## Files that are only in the download

| File | Kind | Size | SHA-256 (first 16) |
|---|---|---|---|
| `inputs.sha256` | other | 5 kB | `b47d4cc708509529` |
| `src/web/pl/clip.jpg` | picture | 242 kB | `6525b493df243b89` |
| `src/web/pl/close_+06.000.jpg` | picture | 230 kB | `2247a3c551d413b8` |
| `src/web/pl/wide_+00.000.jpg` | picture | 278 kB | `8fdd2fca43c90327` |
| `src/web/pl/wide_+00.165.jpg` | picture | 278 kB | `40344e5fa1543338` |
| `src/web/pl/wide_+00.330.jpg` | picture | 278 kB | `0c86b37ff5a1d00e` |
| `src/web/pl/wide_+00.495.jpg` | picture | 278 kB | `0c801fffcccae5f2` |
| `src/web/pl/wide_+00.660.jpg` | picture | 278 kB | `ccfc7501ceba6f4b` |
| `src/web/pl/wide_+00.825.jpg` | picture | 279 kB | `d67f319b309b2ec9` |
| `src/web/pl/wide_+00.990.jpg` | picture | 278 kB | `aff1995a7a40c507` |
| `src/web/pl/wide_+01.155.jpg` | picture | 278 kB | `3d3148151ca84d26` |
| `src/web/pl/wide_+01.320.jpg` | picture | 278 kB | `bf90e33194341910` |
| `src/web/pl/wide_+01.485.jpg` | picture | 278 kB | `52ec643511654040` |
| `src/web/pl/wide_+01.650.jpg` | picture | 278 kB | `c7a4f2f3a84873b1` |
| `src/web/pl/wide_+01.815.jpg` | picture | 278 kB | `04e7c830478e42c9` |
| `src/web/pl/wide_+01.980.jpg` | picture | 278 kB | `b4d1356007414251` |
| `src/web/pl/wide_+02.145.jpg` | picture | 278 kB | `caaba526f7fe7888` |
| `src/web/pl/wide_+02.310.jpg` | picture | 278 kB | `c2a8bef863b85e7e` |
| `src/web/pl/wide_+02.475.jpg` | picture | 278 kB | `ef70cec981efa645` |
| `src/web/pl/wide_+02.640.jpg` | picture | 278 kB | `6c486851a13e735e` |
| `src/web/pl/wide_+02.805.jpg` | picture | 278 kB | `a9993ce279e502ea` |
| `src/web/pl/wide_+02.970.jpg` | picture | 278 kB | `0805b33daf817d38` |
| `src/web/pl/wide_+03.135.jpg` | picture | 278 kB | `b1e1a8cc37d01632` |
| `src/web/pl/wide_+03.300.jpg` | picture | 278 kB | `42c094ebade5b7e9` |
| `src/web/pl/wide_+03.465.jpg` | picture | 278 kB | `0a5aa04679e2b45a` |
| `src/web/pl/wide_+03.630.jpg` | picture | 278 kB | `e8ba8afd660163e1` |
| `src/web/pl/wide_+03.795.jpg` | picture | 278 kB | `48af48b03689e7b1` |
| `src/web/pl/wide_+03.960.jpg` | picture | 278 kB | `49fe7141fe7f1f4c` |
| `src/web/pl/wide_+04.125.jpg` | picture | 278 kB | `c87ec229bc53c7a2` |
| `src/web/pl/wide_+04.290.jpg` | picture | 278 kB | `9e307fc1158913cf` |
| `src/web/pl/wide_+04.455.jpg` | picture | 278 kB | `2434508d02752732` |
| `src/web/pl/wide_+04.620.jpg` | picture | 278 kB | `bc00c339e68f52db` |
| `src/web/pl/wide_+04.785.jpg` | picture | 278 kB | `a0b4b0ac3999eb3f` |
| `src/web/pl/wide_+04.950.jpg` | picture | 278 kB | `f456cddcac29103b` |
| `src/web/pl/wide_+05.115.jpg` | picture | 278 kB | `922b4a9fc1c64a76` |
| `src/web/pl/wide_+05.280.jpg` | picture | 278 kB | `a574575f1b74c06b` |
| `src/web/pl/wide_+05.445.jpg` | picture | 278 kB | `0754bf2d69260201` |
| `src/web/pl/wide_+05.610.jpg` | picture | 278 kB | `8b084af6a28d7d35` |
| `src/web/pl/wide_+05.775.jpg` | picture | 278 kB | `f62d746a4c5492a2` |
| `src/web/pl/wide_+05.940.jpg` | picture | 278 kB | `e5c3076343811be8` |
| `src/web/pl/wide_+06.105.jpg` | picture | 278 kB | `10ea83e14512fbee` |
| `src/web/pl/wide_+06.270.jpg` | picture | 278 kB | `1b740e20f37e0196` |
| `src/web/pl/wide_+06.435.jpg` | picture | 278 kB | `1092688e3a509813` |
| `src/web/pl/wide_+06.600.jpg` | picture | 278 kB | `b737f90a6b2f8c86` |
| `src/web/fonts/fraunces-latin-400-italic.woff2` | font | 23 kB | `cdda7cba3d213e89` |
| `src/web/fonts/fraunces-latin-400-normal.woff2` | font | 18 kB | `1a95c6de23c78235` |
| `src/web/fonts/fraunces-latin-600-italic.woff2` | font | 24 kB | `4db179ea8697786e` |
| `src/web/fonts/fraunces-latin-600-normal.woff2` | font | 18 kB | `7d87ec174b20afa4` |
| `src/web/fonts/inter-latin-400-normal.woff2` | font | 23 kB | `96065785398c97f8` |
| `src/web/fonts/inter-latin-500-normal.woff2` | font | 24 kB | `7cf76116ec98713c` |
| `src/web/fonts/inter-latin-600-normal.woff2` | font | 24 kB | `0b0d840f821fa16a` |
| `audio/final-mix.flac` | other | 17,080 kB | `9f611d532de18980` |
| `audio/narration.flac` | other | 5,032 kB | `05f8e34f0d37e63d` |
