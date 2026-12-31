# Rebuild "Falling Into a Black Hole"

Everything needed to make this film again, frame by frame. The film is drawn by the code here. No video generation model was used.

1. Download [black-hole-horizon-rebuild.tar.gz](https://storage.googleapis.com/science-explainer-films/physics/black-hole-horizon/opus5.6-medium/black-hole-horizon-rebuild.tar.gz) (67 MB, SHA-256 `41e1a1be939b5c9cafec47e2aa33abe7a5e1c88e3fbc35a60a9a55c14dbbe6a6`) and unpack it. It holds the code you see in this folder plus the fonts, pictures, data and recorded sound.
2. On an empty Ubuntu 24.04, run [prepare-ubuntu.sh](../../../shared/prepare-ubuntu.sh) once as root.
3. Follow [BUILD.md](BUILD.md). It gives the commands in order, how long each step takes, what was tested against the published film, and what can differ.

[INPUTS.md](INPUTS.md) lists every outside file with its source and licence, including those that are fetched rather than shared. The exact tool versions are in [versions.txt](versions.txt). General notes are in [Rebuilding a film](../../../shared/REBUILDING.md).

## Files that are only in the download

| File | Kind | Size | SHA-256 (first 16) |
|---|---|---|---|
| `recorded/mix.flac` | other | 37,324 kB | `a2d724cb3c184425` |
| `recorded/mix.m4a` | other | 9,396 kB | `8d889ed87568b57b` |
| `recorded/voice/a1.flac` | other | 90 kB | `2f89343dbf1f088a` |
| `recorded/voice/a2.flac` | other | 62 kB | `6632a8ea336a8ae3` |
| `recorded/voice/a3.flac` | other | 151 kB | `6c5d15d58ef4479b` |
| `recorded/voice/a4.flac` | other | 56 kB | `1d958e60af8f85cf` |
| `recorded/voice/a5.flac` | other | 182 kB | `5f9aaa897c789768` |
| `recorded/voice/b1.flac` | other | 53 kB | `998c156bbd22aba5` |
| `recorded/voice/b2.flac` | other | 264 kB | `205db75ec4f94c7f` |
| `recorded/voice/b3.flac` | other | 143 kB | `a4e9dc42acce31aa` |
| `recorded/voice/b4.flac` | other | 232 kB | `e0d530b570c88dea` |
| `recorded/voice/c1.flac` | other | 131 kB | `dc8fe95250870599` |
| `recorded/voice/c2.flac` | other | 103 kB | `55a5d4c3aa0e23f7` |
| `recorded/voice/c3.flac` | other | 169 kB | `779a74b42c329ca5` |
| `recorded/voice/c4.flac` | other | 96 kB | `8de3ced9eefc2ba1` |
| `recorded/voice/d1.flac` | other | 208 kB | `c0b06c66c5ba2c3f` |
| `recorded/voice/d2.flac` | other | 122 kB | `1d362af1b8a4a926` |
| `recorded/voice/d3.flac` | other | 28 kB | `2ac0b015d2a7fe5f` |
| `recorded/voice/d4.flac` | other | 28 kB | `d991728a01427df4` |
| `recorded/voice/d5.flac` | other | 29 kB | `17d453b00ab69c5c` |
| `recorded/voice/d6.flac` | other | 50 kB | `727f11d5d5a502e6` |
| `recorded/voice/d7.flac` | other | 173 kB | `772b457e06228e9e` |
| `recorded/voice/d8.flac` | other | 98 kB | `dcd1172cca7caf70` |
| `recorded/voice/e1.flac` | other | 231 kB | `dbd601d8b4ff69f9` |
| `recorded/voice/e2.flac` | other | 184 kB | `49e009098b51b128` |
| `recorded/voice/e3.flac` | other | 63 kB | `cdb59d5f18eda00a` |
| `recorded/voice/e4.flac` | other | 172 kB | `888340bd1fed7cd9` |
| `recorded/voice/e5.flac` | other | 61 kB | `9151bab6f5122be8` |
| `recorded/voice/e6.flac` | other | 80 kB | `7bd9d43c8d89a39a` |
| `recorded/voice/e7.flac` | other | 229 kB | `5976a9d486535cfb` |
| `recorded/voice/e8.flac` | other | 132 kB | `290501354a38d3d8` |
| `recorded/voice/f1.flac` | other | 89 kB | `fcb9930d1e32d0f5` |
| `recorded/voice/f2.flac` | other | 28 kB | `0cb1e40815cd2a54` |
| `recorded/voice/f3.flac` | other | 46 kB | `5423a87dbe666b72` |
| `recorded/voice/f4.flac` | other | 150 kB | `a3dfccf6de8d3986` |
| `recorded/voice/f5.flac` | other | 181 kB | `5ec24538fcaa7946` |
| `recorded/voice/f6.flac` | other | 57 kB | `0fb0dd45903d6411` |
| `recorded/voice/g0.flac` | other | 68 kB | `d45664993026b898` |
| `recorded/voice/g1.flac` | other | 151 kB | `866f55c31275a22f` |
| `recorded/voice/g2.flac` | other | 114 kB | `75b21c185ee9079d` |
| `recorded/voice/g3.flac` | other | 135 kB | `db757a5ec66f96d1` |
| `recorded/voice/g4.flac` | other | 175 kB | `e7adf47434f9cd59` |
| `inputs/8k_stars_milky_way.jpg` | picture | 1,906 kB | `1fd005ddd6d53364` |
| `inputs/Jost-wght.ttf` | font | 135 kB | `6343b70971000b04` |
| `inputs/SHA256SUMS` | other | 0 kB | `16d32a5d94f68f08` |
| `inputs/hygdata_v41.csv` | other | 33,933 kB | `d9f69fd86bbf90a4` |
