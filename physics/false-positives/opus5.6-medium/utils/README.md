# Rebuild "False Positives"

Everything needed to make this film again, frame by frame. The film is drawn by the code here. No video generation model was used.

1. Download [false-positives-rebuild.tar.gz](https://storage.googleapis.com/science-explainer-films/physics/false-positives/opus5.6-medium/false-positives-rebuild.tar.gz) (107 MB, SHA-256 `2b75a57aab5a66e4e0b99b2499a6016c623c314a725565f954c0b9f7fae65c3d`) and unpack it. It holds the code you see in this folder plus the fonts, pictures, data and recorded sound.
2. On an empty Ubuntu 24.04, run [prepare-ubuntu.sh](../../../shared/prepare-ubuntu.sh) once as root.
3. Follow [BUILD.md](BUILD.md). It gives the commands in order, how long each step takes, what was tested against the published film, and what can differ.

[INPUTS.md](INPUTS.md) lists every outside file with its source and licence, including those that are fetched rather than shared. The exact tool versions are in [versions.txt](versions.txt). General notes are in [Rebuilding a film](../../../shared/REBUILDING.md).

## Files that are only in the download

| File | Kind | Size | SHA-256 (first 16) |
|---|---|---|---|
| `src/web/a/al_amb.png` | picture | 2,002 kB | `330d97130939bf68` |
| `src/web/a/al_led.png` | picture | 1,644 kB | `3297d899f0456bd5` |
| `src/web/a/kit_amb.png` | picture | 1,908 kB | `e6be99466798fc5d` |
| `src/web/a/kit_fire.png` | picture | 1,836 kB | `ceb5c24a91b977a5` |
| `src/web/a/p0.bin` | binary data | 3,293 kB | `c1e7e87c9e1b5cd5` |
| `src/web/a/p0.png` | picture | 962 kB | `dec6d623372957f1` |
| `src/web/a/p1.bin` | binary data | 3,414 kB | `1407953550d82304` |
| `src/web/a/p1.png` | picture | 1,023 kB | `5ccbffdeff981462` |
| `src/web/a/p10.bin` | binary data | 3,018 kB | `bfd7705b9eccf62c` |
| `src/web/a/p10.png` | picture | 1,071 kB | `7fb29c1bb6c768dc` |
| `src/web/a/p11.bin` | binary data | 2,916 kB | `46a6cdd3fdb67020` |
| `src/web/a/p11.png` | picture | 849 kB | `4dde097bab1c22a6` |
| `src/web/a/p12.bin` | binary data | 2,801 kB | `3fe045d169fb5342` |
| `src/web/a/p12.png` | picture | 1,006 kB | `2a690f7ea6a6dc6b` |
| `src/web/a/p13.bin` | binary data | 3,331 kB | `9f2168d39c5ea233` |
| `src/web/a/p13.png` | picture | 960 kB | `7eb4e9265f7815ee` |
| `src/web/a/p14.bin` | binary data | 2,785 kB | `2e8c92d21e6e15b3` |
| `src/web/a/p14.png` | picture | 959 kB | `7aef9722e9c2f266` |
| `src/web/a/p15.bin` | binary data | 2,547 kB | `5195735d02b42fd6` |
| `src/web/a/p15.png` | picture | 723 kB | `988450d5e755a2c1` |
| `src/web/a/p2.bin` | binary data | 2,701 kB | `2f9618c7b096b002` |
| `src/web/a/p2.png` | picture | 926 kB | `b4e9edddc576e3c5` |
| `src/web/a/p3.bin` | binary data | 3,140 kB | `6c5a3f17a1f8e9f6` |
| `src/web/a/p3.png` | picture | 970 kB | `72af38b12138b1a7` |
| `src/web/a/p4.bin` | binary data | 3,482 kB | `ddbb83ef540a1710` |
| `src/web/a/p4.png` | picture | 977 kB | `de07f45580c39227` |
| `src/web/a/p5.bin` | binary data | 3,174 kB | `5dd7e1c9bf06314a` |
| `src/web/a/p5.png` | picture | 1,031 kB | `b8f62734e8af6cd2` |
| `src/web/a/p6.bin` | binary data | 3,383 kB | `697e6bc850188e65` |
| `src/web/a/p6.png` | picture | 1,046 kB | `593dd034f77c20a8` |
| `src/web/a/p7.bin` | binary data | 3,472 kB | `7a2cf3d741138041` |
| `src/web/a/p7.png` | picture | 944 kB | `772749f2506d0c0a` |
| `src/web/a/p8.bin` | binary data | 2,687 kB | `7faf3ddc5e0bf81f` |
| `src/web/a/p8.png` | picture | 876 kB | `4f355e35a700d7d0` |
| `src/web/a/p9.bin` | binary data | 2,721 kB | `65d085e352a9ea05` |
| `src/web/a/p9.png` | picture | 1,187 kB | `8586da59c150460b` |
| `src/web/a/test_macro.png` | picture | 1,277 kB | `bd670065db904758` |
| `src/web/a/test_wide.png` | picture | 1,380 kB | `868c3bcbde3abf36` |
| `audio/film-sound.m4a` | other | 7,608 kB | `d95e90b4b96c1da3` |
| `audio/final-mix.flac` | other | 37,552 kB | `5d24510496b42f17` |
| `audio/narration.flac` | other | 5,171 kB | `fb40f7d28f73b60c` |
