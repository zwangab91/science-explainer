# Rebuild "Standing on a Neutron Star"

Everything needed to make this film again, frame by frame. The film is drawn by the code here. No video generation model was used.

1. Download [neutron-star-surface-rebuild.tar.gz](https://storage.googleapis.com/science-explainer-films/physics/neutron-star-surface/opus5.6-medium/neutron-star-surface-rebuild.tar.gz) (57 MB, SHA-256 `9aff2d5628d865a45c4d7289467be3220c75280a955437bd569a5796efce1add`) and unpack it. It holds the code you see in this folder plus the fonts, pictures, data and recorded sound.
2. On an empty Ubuntu 24.04, run [prepare-ubuntu.sh](../../../shared/prepare-ubuntu.sh) once as root.
3. Follow [BUILD.md](BUILD.md). It gives the commands in order, how long each step takes, what was tested against the published film, and what can differ.

[INPUTS.md](INPUTS.md) lists every outside file with its source and licence, including those that are fetched rather than shared. The exact tool versions are in [versions.txt](versions.txt). General notes are in [Rebuilding a film](../../../shared/REBUILDING.md).

## Files that are only in the download

| File | Kind | Size | SHA-256 (first 16) |
|---|---|---|---|
| `inputs.sha256` | other | 4 kB | `ae82eb34e6311bde` |
| `audio/final-mix.flac` | other | 35,153 kB | `b46cc8f77b5cb6a7` |
| `audio/final-mix.m4a` | other | 7,290 kB | `7af471adf62b589a` |
| `audio/narration/a1.flac` | other | 133 kB | `5b5ec0becd1cc828` |
| `audio/narration/a2.flac` | other | 194 kB | `e2df4dc37161a118` |
| `audio/narration/a3.flac` | other | 128 kB | `a53ed7422ef9cf02` |
| `audio/narration/a4.flac` | other | 130 kB | `8c77353b4c8feb60` |
| `audio/narration/b1.flac` | other | 279 kB | `d09a587ec5d98fe1` |
| `audio/narration/b2.flac` | other | 138 kB | `ce35cba781456555` |
| `audio/narration/c1.flac` | other | 233 kB | `e7786f9498b0a79f` |
| `audio/narration/c2.flac` | other | 45 kB | `c6dde3763db8a7f3` |
| `audio/narration/c3.flac` | other | 146 kB | `18cf544e346c5ba1` |
| `audio/narration/c4.flac` | other | 183 kB | `0a94d618dad1b12e` |
| `audio/narration/c5.flac` | other | 129 kB | `ea5c309b9b5e1cda` |
| `audio/narration/d1.flac` | other | 59 kB | `d9d391572abf508c` |
| `audio/narration/d2.flac` | other | 222 kB | `bc7d934efee3f5e6` |
| `audio/narration/d3.flac` | other | 187 kB | `4d1a7b4c3455d9f8` |
| `audio/narration/d4.flac` | other | 175 kB | `27d1d94877f9e3bf` |
| `audio/narration/d5.flac` | other | 220 kB | `5710e310d8a583c4` |
| `audio/narration/e1.flac` | other | 269 kB | `7604b980d8749946` |
| `audio/narration/e2.flac` | other | 52 kB | `585a1b105ecc87f7` |
| `audio/narration/e3.flac` | other | 174 kB | `5e17c36e59f26a6b` |
| `audio/narration/e4.flac` | other | 115 kB | `b497aeb956d154c7` |
| `audio/narration/e5.flac` | other | 60 kB | `bb3f43479d922d51` |
| `audio/narration/f1.flac` | other | 254 kB | `023c02c925e40211` |
| `audio/narration/f2.flac` | other | 333 kB | `79f6edac3bf9dfc0` |
| `audio/narration/g1.flac` | other | 191 kB | `7a86250b31a01fc5` |
| `audio/narration/g2.flac` | other | 124 kB | `d0f0c0639ee48aab` |
| `audio/narration/h1.flac` | other | 74 kB | `8d560c81a85302a8` |
| `audio/narration/h2.flac` | other | 208 kB | `4f538b1c99bac676` |
| `audio/narration/h3.flac` | other | 358 kB | `51c39f0080e47ade` |
| `audio/narration/h4.flac` | other | 33 kB | `2d2cbbb7fd1a577f` |
| `audio/narration/h5.flac` | other | 156 kB | `a99b9ca4f3642505` |
| `audio/narration/h6.flac` | other | 70 kB | `000670372fd5f0b3` |
| `audio/narration/i1.flac` | other | 178 kB | `ea092caf72e49e27` |
| `audio/narration/i2.flac` | other | 136 kB | `2eadf343c42c2c86` |
| `fonts/fraunces-latin-300-normal.ttf` | font | 37 kB | `fb3a63df98912c30` |
| `fonts/fraunces-latin-400-normal.ttf` | font | 37 kB | `4ad4daa8ee1aaa5e` |
| `fonts/fraunces-latin-600-normal.ttf` | font | 37 kB | `5d10dad2f9683904` |
| `fonts/inter-latin-400-normal.ttf` | font | 67 kB | `6b5df1ce8c43e6c7` |
| `fonts/inter-latin-500-normal.ttf` | font | 67 kB | `ff6bc169dde1eabf` |
| `fonts/inter-latin-600-normal.ttf` | font | 67 kB | `cd5bb481d2efb483` |
| `inputs/earth-blue-marble.jpg` | picture | 1,462 kB | `228deba2e4b60014` |
| `inputs/eso0932a.jpg` | picture | 8,229 kB | `60400c92c54b7c1b` |
