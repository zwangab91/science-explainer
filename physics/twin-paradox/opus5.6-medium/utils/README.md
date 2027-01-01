# Rebuild "The Twin Paradox"

Everything needed to make this film again, frame by frame. The film is drawn by the code here. No video generation model was used.

1. Download [twin-paradox-rebuild.tar.gz](https://storage.googleapis.com/science-explainer-films/physics/twin-paradox/opus5.6-medium/twin-paradox-rebuild.tar.gz) (93 MB, SHA-256 `9979c33ed457c8d005a6bf451929009a54bbefe765ad71547df1922bdbf87c91`) and unpack it. It holds the code you see in this folder plus the fonts, pictures, data and recorded sound.
2. On an empty Ubuntu 24.04, run [prepare-ubuntu.sh](../../../shared/prepare-ubuntu.sh) once as root.
3. Follow [BUILD.md](BUILD.md). It gives the commands in order, how long each step takes, what was tested against the published film, and what can differ.

[INPUTS.md](INPUTS.md) lists every outside file with its source and licence, including those that are fetched rather than shared. The exact tool versions are in [versions.txt](versions.txt). General notes are in [Rebuilding a film](../../../shared/REBUILDING.md).

## Files that are only in the download

| File | Kind | Size | SHA-256 (first 16) |
|---|---|---|---|
| `inputs.sha256` | other | 7 kB | `596caa659a5376b6` |
| `src/takes/0f41050765c5bd84f56d1006dc62f5c8.mp3` | other | 105 kB | `19b77b2ddb281e3d` |
| `src/takes/15485553adf4410b8076973354d5f575.mp3` | other | 1,436 kB | `077f9ef8b2f4c2a8` |
| `src/takes/259f6778945ce45959e605da958ab8aa.mp3` | other | 293 kB | `abe2ac0446f4b7a7` |
| `src/takes/29c581a1dd22a24de1f9f7ab3ac3acb7.mp3` | other | 540 kB | `f159c5d53bd1d2fe` |
| `src/takes/2ac03896c45821caa8de5d0c8dd1a0ca.mp3` | other | 422 kB | `2791dfff9818beb6` |
| `src/takes/3b9a29a3c5e7fd9bc8122e99417680fe.mp3` | other | 319 kB | `9efdf597bfd88e13` |
| `src/takes/576efaba29a055bf80a2043e1364706d.mp3` | other | 504 kB | `d67d462e27a37467` |
| `src/takes/5a13aae75911d00508887c1aa83ab15b.mp3` | other | 161 kB | `5ce0e9cb2c21533f` |
| `src/takes/62c925d5386bf98db21948a3614686a3.mp3` | other | 170 kB | `09737ab3d8e3dcb5` |
| `src/takes/6d5a3b8453a4329c6a3bd4618e08fe0a.mp3` | other | 243 kB | `2e5818427f508ad5` |
| `src/takes/74722c9f9c7230f127ccc2f7c5d62949.mp3` | other | 270 kB | `f364e57d91ce380f` |
| `src/takes/929a1a11c009c4c1b9db3972005a9371.mp3` | other | 33 kB | `917bcc536ed8a246` |
| `src/takes/ae357ae739efb748e1e83674fe8f4d4d.mp3` | other | 252 kB | `22c2a0cc2da7c225` |
| `src/takes/b3a7df08396f684f6d3980ec66d222b4.mp3` | other | 693 kB | `3d98b9c97845eed0` |
| `src/takes/c4245011c1fc221c4ffcebe80f10fec0.mp3` | other | 407 kB | `c927ce94852d247e` |
| `src/takes/d324207071bda8a4e3823a6d45ac727a.mp3` | other | 399 kB | `ee8823a7a9a69a47` |
| `src/takes/d9f4ba4a4004d7d2f2b0e1dccc11eec5.mp3` | other | 216 kB | `c86c0f29d5f23085` |
| `src/takes/e8e4c8c5f3a7e58c6b850ac77c1926ee.mp3` | other | 181 kB | `0460faec6cadd27e` |
| `src/takes/f58a9a7154ae50d76d15f685be6185d6.mp3` | other | 103 kB | `da805f194bcb4b5e` |
| `src/takes/fc132df4484aa33c165516896dd5f8f7.mp3` | other | 1,103 kB | `925002d88a7ebdca` |
| `src/takes/fe89bf38e13c984ce658a8aaa2133798.mp3` | other | 453 kB | `5fe8df374603329c` |
| `audio/film-sound.m4a` | other | 22,855 kB | `cb08e5f987eb21ca` |
| `audio/final-mix.flac` | other | 45,470 kB | `fbea2820a57bc479` |
| `audio/narration.flac` | other | 14,020 kB | `c5d6a2c23c775440` |
| `fonts/Inter-Regular.otf` | other | 605 kB | `be6d709dcb730dda` |
| `fonts/Inter-SemiBold.otf` | other | 624 kB | `bd68706b7bf8b3c5` |
| `fonts/JetBrainsMono-Regular.ttf` | font | 267 kB | `bb03b32b13f66bb7` |
| `fonts/fraunces-latin-300-italic.woff2` | font | 23 kB | `2e75a31f73baa1f1` |
| `fonts/fraunces-latin-300-normal.woff2` | font | 18 kB | `e3e7cc0a1ab66b9d` |
| `fonts/fraunces-latin-400-normal.woff2` | font | 18 kB | `1a95c6de23c78235` |
| `textures/earth-blue-marble.jpg` | picture | 1,462 kB | `228deba2e4b60014` |
| `textures/earth-night.jpg` | picture | 715 kB | `355ab23dd1323315` |
| `textures/earth-water.png` | picture | 430 kB | `3a8132db56aac4e6` |
