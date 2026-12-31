# Rebuild "Schrödinger's Cat"

Everything needed to make this film again, frame by frame. The film is drawn by the code here. No video generation model was used.

1. Download [schrodingers-cat-rebuild.tar.gz](https://storage.googleapis.com/science-explainer-films/physics/schrodingers-cat/opus5.6-medium/schrodingers-cat-rebuild.tar.gz) (58 MB, SHA-256 `944efb83fd587cf41bbca1b7f973bbe2c0c381deff4179862ad7af5ccf2c2dbd`) and unpack it. It holds the code you see in this folder plus the fonts, pictures, data and recorded sound.
2. On an empty Ubuntu 24.04, run [prepare-ubuntu.sh](../../../shared/prepare-ubuntu.sh) once as root.
3. Follow [BUILD.md](BUILD.md). It gives the commands in order, how long each step takes, what was tested against the published film, and what can differ.

[INPUTS.md](INPUTS.md) lists every outside file with its source and licence, including those that are fetched rather than shared. The exact tool versions are in [versions.txt](versions.txt). General notes are in [Rebuilding a film](../../../shared/REBUILDING.md).

## Files that are only in the download

| File | Kind | Size | SHA-256 (first 16) |
|---|---|---|---|
| `inputs.sha256` | other | 3 kB | `e4a5c3848655544a` |
| `src/web/a/head_c.bin` | binary data | 360 kB | `c9db26b5f2faa658` |
| `src/web/a/head_fc.bin` | binary data | 862 kB | `8e7d1047e68f4f98` |
| `src/web/a/head_fn.bin` | binary data | 862 kB | `441376f27826bec9` |
| `src/web/a/head_fp.bin` | binary data | 3,450 kB | `aa1bbc785f188cbf` |
| `src/web/a/head_i.bin` | binary data | 721 kB | `9b69c5811392588d` |
| `src/web/a/head_n.bin` | binary data | 360 kB | `66f6028965ca4825` |
| `src/web/a/head_p.bin` | binary data | 360 kB | `72d59aaf82afecc6` |
| `src/web/a/lie_c.bin` | binary data | 321 kB | `0d80cb45fa7c5446` |
| `src/web/a/lie_fc.bin` | binary data | 1,200 kB | `ff7a8fda2a315c5d` |
| `src/web/a/lie_fn.bin` | binary data | 1,200 kB | `f5451274f0893fd1` |
| `src/web/a/lie_fp.bin` | binary data | 4,800 kB | `710b9cb63337313f` |
| `src/web/a/lie_i.bin` | binary data | 642 kB | `1130cb4b1b14caf5` |
| `src/web/a/lie_n.bin` | binary data | 321 kB | `f56e00a804ee1904` |
| `src/web/a/lie_p.bin` | binary data | 321 kB | `6b83548b40939f2e` |
| `src/web/a/sit_c.bin` | binary data | 476 kB | `aca32de173503ad5` |
| `src/web/a/sit_fc.bin` | binary data | 1,350 kB | `2bcad2f691c712b5` |
| `src/web/a/sit_fn.bin` | binary data | 1,350 kB | `8ad7bb2ff4c17184` |
| `src/web/a/sit_fp.bin` | binary data | 5,400 kB | `25c3265e57c4457a` |
| `src/web/a/sit_i.bin` | binary data | 951 kB | `3c681b45b1afd154` |
| `src/web/a/sit_n.bin` | binary data | 476 kB | `cbba9e9815a4d6e4` |
| `src/web/a/sit_p.bin` | binary data | 476 kB | `7e53ebf4f662b10f` |
| `audio/film-sound.m4a` | other | 6,225 kB | `59d79152a171f8ae` |
| `audio/final-mix.flac` | other | 15,638 kB | `3df3611edbfae240` |
| `audio/mix-before-limiter.flac` | other | 13,587 kB | `6481249b0e04eb6c` |
| `audio/narration.flac` | other | 4,405 kB | `1fcdddfcd19f5e3e` |
| `fonts/fraunces-latin-500-normal.woff2` | font | 18 kB | `66bd9320d789886c` |
| `fonts/inter-latin-500-normal.woff2` | font | 24 kB | `7cf76116ec98713c` |
| `fonts/inter-latin-600-normal.woff2` | font | 24 kB | `0b0d840f821fa16a` |
