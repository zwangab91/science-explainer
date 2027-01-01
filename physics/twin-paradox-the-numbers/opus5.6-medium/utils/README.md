# Rebuild "The Twin Paradox: The Numbers"

Everything needed to make this film again, frame by frame. The film is drawn by the code here. No video generation model was used.

1. Download [twin-paradox-the-numbers-rebuild.tar.gz](https://storage.googleapis.com/science-explainer-films/physics/twin-paradox-the-numbers/opus5.6-medium/twin-paradox-the-numbers-rebuild.tar.gz) (124 MB, SHA-256 `f10a47701a2d4e25c9fc7c75376893a819858cd6d9c6397371822f210f1a6c39`) and unpack it. It holds the code you see in this folder plus the fonts, pictures, data and recorded sound.
2. On an empty Ubuntu 24.04, run [prepare-ubuntu.sh](../../../shared/prepare-ubuntu.sh) once as root.
3. Follow [BUILD.md](BUILD.md). It gives the commands in order, how long each step takes, what was tested against the published film, and what can differ.

[INPUTS.md](INPUTS.md) lists every outside file with its source and licence, including those that are fetched rather than shared. The exact tool versions are in [versions.txt](versions.txt). General notes are in [Rebuilding a film](../../../shared/REBUILDING.md).

## Files that are only in the download

| File | Kind | Size | SHA-256 (first 16) |
|---|---|---|---|
| `inputs.sha256` | other | 7 kB | `79e123e7acea44d5` |
| `src/takes/014964ecc1c369fd8d6d8cb3d0bbec14.mp3` | other | 239 kB | `119deaeed8c34671` |
| `src/takes/0d1c02fb408b765a9e2e9d24e0932ef5.mp3` | other | 393 kB | `7ab43e44a3cf85ec` |
| `src/takes/15a09459723ea767106c168826ef4b51.mp3` | other | 180 kB | `0c7df4ede57daa89` |
| `src/takes/15d8b73b03fdd0e3d482303e47a48bd5.mp3` | other | 649 kB | `120ac0a9241056bc` |
| `src/takes/163801c16d13c2bcdb676f8a04774ad7.mp3` | other | 380 kB | `42d95dba8ba995d6` |
| `src/takes/22fa4da065204eec7af8a3bb8ed3860e.mp3` | other | 1,783 kB | `79878c8d17f72ad9` |
| `src/takes/38088f82a1d3868ea6c0b6023cd7f2d8.mp3` | other | 351 kB | `ea48ef22a0f4e342` |
| `src/takes/41d14ea33eae7a1014a144403ad820f1.mp3` | other | 372 kB | `1cbcf632831eee53` |
| `src/takes/62525ecbbc47197d1ff129316d91aded.mp3` | other | 834 kB | `283e69d7e2a74c13` |
| `src/takes/7346c0c25147c4827dcd03dfbe13eb23.mp3` | other | 327 kB | `d8acac50c1e5febe` |
| `src/takes/7354a218230d2d15e6ef9d78c1704768.mp3` | other | 721 kB | `d7723e2841464cfc` |
| `src/takes/886ba2686f1600d9f01200172552cd11.mp3` | other | 376 kB | `8756ebcf7edca263` |
| `src/takes/b4d74bcd790d704e76b2634ee72cbc58.mp3` | other | 128 kB | `b2aba290b487c724` |
| `src/takes/ba6d30d844d3b0208c6f145bb9ce5738.mp3` | other | 1,559 kB | `947a28e0e60f35d8` |
| `src/takes/ca9aeb884d7abf80d141fd353fc8fe06.mp3` | other | 574 kB | `8aa44c4e12dbd5bc` |
| `src/takes/d0e2318f2d08c5974955835d011110c3.mp3` | other | 775 kB | `d6093e63b109b2d2` |
| `src/takes/d5289dcfeb4077a62ba65cb1cfc961d1.mp3` | other | 316 kB | `39df3c5136a7a74c` |
| `src/takes/dd44c34aae199252d9cd690287b35c3c.mp3` | other | 228 kB | `95060da6d34eece7` |
| `src/takes/e87fa925e15e498d0f1363bfcc3fd5d9.mp3` | other | 681 kB | `6d0c60bc7363b602` |
| `src/takes/ef3d79816735643c19e05afc99c72525.mp3` | other | 180 kB | `75e559034bba1ee7` |
| `audio/film-sound.m4a` | other | 30,949 kB | `04cb4ec8eea1a2e2` |
| `audio/final-mix.flac` | other | 61,270 kB | `dac5c013e950861b` |
| `audio/narration.flac` | other | 18,900 kB | `d3920e648c02b0d6` |
| `fonts/Inter-Regular.otf` | other | 605 kB | `be6d709dcb730dda` |
| `fonts/Inter-SemiBold.otf` | other | 624 kB | `bd68706b7bf8b3c5` |
| `fonts/JetBrainsMono-Regular.ttf` | font | 267 kB | `bb03b32b13f66bb7` |
| `fonts/fraunces-latin-300-italic.woff2` | font | 23 kB | `2e75a31f73baa1f1` |
| `fonts/fraunces-latin-300-normal.woff2` | font | 18 kB | `e3e7cc0a1ab66b9d` |
| `fonts/fraunces-latin-400-normal.woff2` | font | 18 kB | `1a95c6de23c78235` |
| `textures/earth-blue-marble.jpg` | picture | 1,462 kB | `228deba2e4b60014` |
| `textures/earth-night.jpg` | picture | 715 kB | `355ab23dd1323315` |
| `textures/earth-water.png` | picture | 430 kB | `3a8132db56aac4e6` |
