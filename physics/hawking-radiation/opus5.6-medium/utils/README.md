# Rebuild "Hawking Radiation"

Everything needed to make this film again, frame by frame. The film is drawn by the code here. No video generation model was used.

1. Download [hawking-radiation-rebuild.tar.gz](https://storage.googleapis.com/science-explainer-films/physics/hawking-radiation/opus5.6-medium/hawking-radiation-rebuild.tar.gz) (76 MB, SHA-256 `b83ef0400760db434e1350fd265306d326b2ece740fa1c61d03235dd391f82ae`) and unpack it. It holds the code you see in this folder plus the fonts, pictures, data and recorded sound.
2. On an empty Ubuntu 24.04, run [prepare-ubuntu.sh](../../../shared/prepare-ubuntu.sh) once as root.
3. Follow [BUILD.md](BUILD.md). It gives the commands in order, how long each step takes, what was tested against the published film, and what can differ.

[INPUTS.md](INPUTS.md) lists every outside file with its source and licence, including those that are fetched rather than shared. The exact tool versions are in [versions.txt](versions.txt). General notes are in [Rebuilding a film](../../../shared/REBUILDING.md).

## Files that are only in the download

| File | Kind | Size | SHA-256 (first 16) |
|---|---|---|---|
| `recorded/mix.flac` | other | 45,615 kB | `91b983f505788d73` |
| `recorded/mix.m4a` | other | 8,891 kB | `9c8e1b97ce933b60` |
| `recorded/voice/a1.flac` | other | 85 kB | `6b35abb8473a4cbd` |
| `recorded/voice/a2.flac` | other | 197 kB | `23d9ee46692ddc4d` |
| `recorded/voice/a3.flac` | other | 67 kB | `89ef0c73c3e9f3e2` |
| `recorded/voice/a4.flac` | other | 125 kB | `65641336ed8ae987` |
| `recorded/voice/b1.flac` | other | 110 kB | `68d71a1417f2376f` |
| `recorded/voice/b2.flac` | other | 84 kB | `d194aa17a5cdc065` |
| `recorded/voice/b3.flac` | other | 309 kB | `1745362e4a36b2db` |
| `recorded/voice/b4.flac` | other | 252 kB | `1803ef76bb1ec29e` |
| `recorded/voice/c1.flac` | other | 61 kB | `227594998d6f8f7b` |
| `recorded/voice/c2.flac` | other | 196 kB | `3ffe92606ff354fa` |
| `recorded/voice/c3.flac` | other | 162 kB | `0e3b9716dcffe016` |
| `recorded/voice/c4.flac` | other | 224 kB | `46f4ad6575d4b68a` |
| `recorded/voice/d1.flac` | other | 100 kB | `5620696a7a3e44b8` |
| `recorded/voice/d2.flac` | other | 213 kB | `9d3fee7d3fd18413` |
| `recorded/voice/d3.flac` | other | 248 kB | `8f334e28621ceddb` |
| `recorded/voice/d4.flac` | other | 128 kB | `f970e98725929e8f` |
| `recorded/voice/e1.flac` | other | 272 kB | `cd700d715f89abb2` |
| `recorded/voice/f1.flac` | other | 182 kB | `50db5d958578e868` |
| `recorded/voice/f2.flac` | other | 131 kB | `e2c2c23f1ab8d3e9` |
| `recorded/voice/f3.flac` | other | 195 kB | `0780beed6e41873a` |
| `recorded/voice/g1.flac` | other | 127 kB | `e2bf115c02724a00` |
| `recorded/voice/g2.flac` | other | 265 kB | `09714c6bf215c645` |
| `recorded/voice/h1.flac` | other | 245 kB | `723d58a1a6b24488` |
| `recorded/voice/h2.flac` | other | 303 kB | `91512ad513eaac49` |
| `recorded/voice/h3.flac` | other | 187 kB | `a081db43530740ea` |
| `recorded/voice/i1.flac` | other | 195 kB | `bb8caf6cd697a024` |
| `recorded/voice/i2.flac` | other | 71 kB | `ddabb5e09a7f84be` |
| `recorded/voice/i3.flac` | other | 174 kB | `fc0c100c6a1bed57` |
| `recorded/voice/i4.flac` | other | 100 kB | `0f65fd2e5d543810` |
| `recorded/voice/i5.flac` | other | 273 kB | `49ee147c9a10ba6f` |
| `recorded/voice/i6.flac` | other | 72 kB | `fd3f1dfee6c07149` |
| `recorded/voice/j1.flac` | other | 323 kB | `0b1706ff95710bb0` |
| `recorded/voice/j2.flac` | other | 273 kB | `aae602631bbd987a` |
| `recorded/voice/j3.flac` | other | 249 kB | `4b5e6ce5fa2a8b53` |
| `recorded/voice/k1.flac` | other | 107 kB | `5d2b3f102fae3068` |
| `recorded/voice/k2.flac` | other | 312 kB | `30cb21b723ea2fa8` |
| `recorded/voice/k3.flac` | other | 136 kB | `aacc1f61e31c029b` |
| `inputs/8k_stars_milky_way.jpg` | picture | 1,906 kB | `1fd005ddd6d53364` |
| `inputs/SHA256SUMS` | other | 0 kB | `f1f8eab4cb873730` |
| `inputs/hygdata_v41.csv` | other | 33,933 kB | `d9f69fd86bbf90a4` |
| `inputs/jost.ttf` | font | 56 kB | `4e38fd85e2c33337` |
