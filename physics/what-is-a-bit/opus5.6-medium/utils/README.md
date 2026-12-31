# Rebuild "What Is a Bit?"

Everything needed to make this film again, frame by frame. The film is drawn by the code here. No video generation model was used.

1. Download [what-is-a-bit-rebuild.tar.gz](https://storage.googleapis.com/science-explainer-films/physics/what-is-a-bit/opus5.6-medium/what-is-a-bit-rebuild.tar.gz) (160 MB, SHA-256 `5837367e66eaaec486338d500dc7d0563665f552ff2348b76abf5f45549a6223`) and unpack it. It holds the code you see in this folder plus the fonts, pictures, data and recorded sound.
2. On an empty Ubuntu 24.04, run [prepare-ubuntu.sh](../../../shared/prepare-ubuntu.sh) once as root.
3. Follow [BUILD.md](BUILD.md). It gives the commands in order, how long each step takes, what was tested against the published film, and what can differ.

[INPUTS.md](INPUTS.md) lists every outside file with its source and licence, including those that are fetched rather than shared. The exact tool versions are in [versions.txt](versions.txt). General notes are in [Rebuilding a film](../../../shared/REBUILDING.md).

## Files that are only in the download

| File | Kind | Size | SHA-256 (first 16) |
|---|---|---|---|
| `src/web/a/l0.bin` | binary data | 13 kB | `039167294fdc7747` |
| `src/web/a/l1.bin` | binary data | 13 kB | `d7da3f2cf974218f` |
| `src/web/a/l2.bin` | binary data | 13 kB | `dc64fd92b7d88a67` |
| `src/web/a/l3.bin` | binary data | 13 kB | `b94bc7aae2529229` |
| `src/web/a/l4.bin` | binary data | 13 kB | `fc00afbed46ba953` |
| `src/web/a/l5.bin` | binary data | 13 kB | `f0f65ed739b405f7` |
| `src/web/a/l6.bin` | binary data | 13 kB | `6952d20a6a67f193` |
| `src/web/a/l7.bin` | binary data | 13 kB | `65cd81fbe934aafe` |
| `src/web/a/m0.bin` | binary data | 38 kB | `3525ba9580111e81` |
| `src/web/a/m1.bin` | binary data | 38 kB | `acb132ca0d62bba1` |
| `src/web/a/m2.bin` | binary data | 38 kB | `1c5617c0f87cfeee` |
| `src/web/a/m3.bin` | binary data | 38 kB | `fc1235c3ae44b160` |
| `src/web/a/m4.bin` | binary data | 38 kB | `45e7b746cfea27af` |
| `src/web/a/m5.bin` | binary data | 38 kB | `8588db7dd8d4b8fd` |
| `src/web/a/m6.bin` | binary data | 38 kB | `c722679c1e306991` |
| `src/web/a/m7.bin` | binary data | 38 kB | `3f64aa3303b0a628` |
| `src/web/a/p0.bin` | binary data | 20,957 kB | `5dce650151bd7954` |
| `src/web/a/p0.png` | picture | 962 kB | `dec6d623372957f1` |
| `src/web/a/p1.bin` | binary data | 22,282 kB | `6dbf50e08d9db0ca` |
| `src/web/a/p1.png` | picture | 1,023 kB | `5ccbffdeff981462` |
| `src/web/a/p2.bin` | binary data | 16,781 kB | `87a2b3932a93914a` |
| `src/web/a/p2.png` | picture | 926 kB | `b4e9edddc576e3c5` |
| `src/web/a/p3.bin` | binary data | 19,939 kB | `d24d5fe3c2e5bd66` |
| `src/web/a/p3.png` | picture | 970 kB | `72af38b12138b1a7` |
| `src/web/a/p4.bin` | binary data | 17,549 kB | `359c5b380a7b9d02` |
| `src/web/a/p4.png` | picture | 876 kB | `4f355e35a700d7d0` |
| `src/web/a/p5.bin` | binary data | 17,280 kB | `1bb18a61a5eed85c` |
| `src/web/a/p5.png` | picture | 1,187 kB | `8586da59c150460b` |
| `src/web/a/p6.bin` | binary data | 18,806 kB | `92d12315cb8c9d7d` |
| `src/web/a/p6.png` | picture | 1,071 kB | `7fb29c1bb6c768dc` |
| `src/web/a/p7.bin` | binary data | 18,211 kB | `6ad27f1625cba00a` |
| `src/web/a/p7.png` | picture | 849 kB | `4dde097bab1c22a6` |
| `src/fonts/Fraunces.ttf` | font | 37 kB | `c2ec24ac36d7b8e1` |
| `src/fonts/Inter500.ttf` | font | 67 kB | `2142c375345938ce` |
| `src/fonts/Inter600.ttf` | font | 67 kB | `3855d498f014480c` |
| `data/face.png` | picture | 931 kB | `6425f4856d6fe5f4` |
| `data/final-mix.m4a` | other | 7,153 kB | `f596ca72a57328f2` |
| `data/mix.flac` | other | 35,840 kB | `78416225f168857b` |
| `data/music.flac` | other | 8,052 kB | `de803e39c25e90ab` |
| `data/vo.flac` | other | 4,845 kB | `53570102a99c4c24` |
| `data/geo/ne_10m_admin_0_boundary_lines_land.geojson.gz` | other | 675 kB | `dcade47b46a88b8e` |
| `data/geo/ne_10m_lakes.geojson.gz` | other | 1,564 kB | `a7571a3dcda5d057` |
| `data/geo/ne_10m_land.geojson.gz` | other | 3,571 kB | `0cc6e5cba3e318be` |
| `data/geo/ne_10m_minor_islands.geojson.gz` | other | 304 kB | `bcc5b37ee3f1e977` |
| `data/maps/building.parquet` | other | 30,603 kB | `c7cceda0d308f875` |
| `data/maps/rome_building.parquet` | other | 20,153 kB | `5f5e108bd66662d1` |
| `data/maps/rome_water.parquet` | other | 938 kB | `f818e2aa0483fe28` |
| `data/maps/water.parquet` | other | 4,746 kB | `b70e1f168df22a48` |
