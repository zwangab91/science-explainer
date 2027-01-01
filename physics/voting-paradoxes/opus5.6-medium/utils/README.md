# Rebuild "Voting Paradoxes"

Everything needed to make this film again, frame by frame. The film is drawn by the code here. No video generation model was used.

1. Download [voting-paradoxes-rebuild.tar.gz](https://storage.googleapis.com/science-explainer-films/physics/voting-paradoxes/opus5.6-medium/voting-paradoxes-rebuild.tar.gz) (47 MB, SHA-256 `63840c4e43087719468eca32bd21be49bd8febd40c7f88bd30186fa8f592a967`) and unpack it. It holds the code you see in this folder plus the fonts, pictures, data and recorded sound.
2. On an empty Ubuntu 24.04, run [prepare-ubuntu.sh](../../../shared/prepare-ubuntu.sh) once as root.
3. Follow [BUILD.md](BUILD.md). It gives the commands in order, how long each step takes, what was tested against the published film, and what can differ.

[INPUTS.md](INPUTS.md) lists every outside file with its source and licence, including those that are fetched rather than shared. The exact tool versions are in [versions.txt](versions.txt). General notes are in [Rebuilding a film](../../../shared/REBUILDING.md).

## Files that are only in the download

| File | Kind | Size | SHA-256 (first 16) |
|---|---|---|---|
| `audio/final-mix.m4a` | other | 7,849 kB | `3daba41fce6e8b2f` |
| `audio/mix.flac` | other | 33,024 kB | `50f14e550064a93d` |
| `audio/lines-flac/a1.flac` | other | 119 kB | `4cdcab450c25f382` |
| `audio/lines-flac/a2.flac` | other | 63 kB | `1fd296608fc0242b` |
| `audio/lines-flac/a3.flac` | other | 91 kB | `e122b8323fce97bf` |
| `audio/lines-flac/a4.flac` | other | 93 kB | `b1c4ed004fa00d83` |
| `audio/lines-flac/a5.flac` | other | 132 kB | `b60901bba32692cb` |
| `audio/lines-flac/a6.flac` | other | 77 kB | `9ca29986ce26b12a` |
| `audio/lines-flac/a7.flac` | other | 56 kB | `3abf21be76445b22` |
| `audio/lines-flac/a8.flac` | other | 80 kB | `b2c9683cf5306f21` |
| `audio/lines-flac/a9.flac` | other | 51 kB | `92e0e02f08062688` |
| `audio/lines-flac/b1.flac` | other | 61 kB | `530b650000c4b9a5` |
| `audio/lines-flac/b2.flac` | other | 58 kB | `3de3587bcd5fd5d0` |
| `audio/lines-flac/b3.flac` | other | 58 kB | `f82e373201aacb2c` |
| `audio/lines-flac/b4.flac` | other | 73 kB | `d2ee52a8ea697823` |
| `audio/lines-flac/b5.flac` | other | 91 kB | `7362a2e9fa5d3f7d` |
| `audio/lines-flac/b6.flac` | other | 96 kB | `1dfe1df6b9d4f465` |
| `audio/lines-flac/b7.flac` | other | 164 kB | `3c1e8a23d87b45a2` |
| `audio/lines-flac/c1.flac` | other | 96 kB | `d866102aca2940dc` |
| `audio/lines-flac/c2.flac` | other | 150 kB | `ad6a9e24c162e591` |
| `audio/lines-flac/c3.flac` | other | 127 kB | `7b5e66abbb55178b` |
| `audio/lines-flac/c4.flac` | other | 72 kB | `b5019372f70e5954` |
| `audio/lines-flac/c5.flac` | other | 72 kB | `9c336b02e057c160` |
| `audio/lines-flac/c6.flac` | other | 84 kB | `9716b292f06e3ed5` |
| `audio/lines-flac/c7.flac` | other | 135 kB | `92caf42a8631e4ef` |
| `audio/lines-flac/d1.flac` | other | 86 kB | `e636d2b9669cd48d` |
| `audio/lines-flac/d2.flac` | other | 103 kB | `dfc288e5e42de770` |
| `audio/lines-flac/d3.flac` | other | 106 kB | `a60d44460540b6e0` |
| `audio/lines-flac/d4.flac` | other | 92 kB | `d439149ffeb0750e` |
| `audio/lines-flac/d5.flac` | other | 87 kB | `da19073a1b87f90a` |
| `audio/lines-flac/d6.flac` | other | 137 kB | `b3f4c22b6ea2498b` |
| `audio/lines-flac/e1.flac` | other | 97 kB | `641c8b821e354008` |
| `audio/lines-flac/e2.flac` | other | 217 kB | `363242d755874660` |
| `audio/lines-flac/e3.flac` | other | 64 kB | `bf7de8945f5db9b5` |
| `audio/lines-flac/e4.flac` | other | 74 kB | `50000867603dfffe` |
| `audio/lines-flac/e5.flac` | other | 126 kB | `d1d355ff00fb1835` |
| `audio/lines-flac/e6.flac` | other | 92 kB | `ce742107351a7bbb` |
| `audio/lines-flac/e7.flac` | other | 110 kB | `72793aaf1a3c2070` |
| `audio/lines-flac/e8.flac` | other | 127 kB | `2900e9cbb5f5f72e` |
| `audio/lines-flac/e9.flac` | other | 81 kB | `2454310b74adec26` |
| `audio/lines-flac/f1.flac` | other | 213 kB | `ea10c23d66e2f73e` |
| `audio/lines-flac/f2.flac` | other | 112 kB | `2774c263c8b42221` |
| `audio/lines-flac/f3.flac` | other | 97 kB | `12029621f871321e` |
| `audio/lines-flac/f4.flac` | other | 159 kB | `b5fe83605a4c7822` |
| `audio/lines-flac/f5.flac` | other | 41 kB | `59905e691821d58a` |
| `audio/lines-flac/f6.flac` | other | 118 kB | `04cd628d05cc1a2a` |
| `audio/lines-flac/f7.flac` | other | 210 kB | `7e9bc23f404d76be` |
| `audio/lines-flac/f8.flac` | other | 87 kB | `8629920ecb9c6092` |
| `audio/lines-flac/g1.flac` | other | 102 kB | `39a61217499aa489` |
| `audio/lines-flac/g2.flac` | other | 167 kB | `4b9f82e25621b6cf` |
| `audio/lines-flac/g3.flac` | other | 181 kB | `20bfd9f7b6f8ff96` |
| `audio/lines-flac/g4.flac` | other | 189 kB | `abe5b4530fb731e5` |
| `audio/lines-flac/g5.flac` | other | 106 kB | `5e013e3356e15688` |
| `audio/lines-flac/h1.flac` | other | 222 kB | `9de91a7b3e21677b` |
| `audio/lines-flac/h2.flac` | other | 110 kB | `e007a1a61a208095` |
| `audio/lines-flac/h3.flac` | other | 156 kB | `bd991887c22b94fb` |
| `audio/lines-flac/h4.flac` | other | 82 kB | `b2f217f36c4496f6` |
| `audio/lines-flac/h5.flac` | other | 75 kB | `dfc7c9460e508cc8` |
| `inputs/fonts/Fraunces-500i.ttf` | font | 49 kB | `49307714e0e50aff` |
| `inputs/fonts/Fraunces-600.ttf` | font | 37 kB | `ec4475ac8be39da4` |
| `inputs/fonts/Inter-500.ttf` | font | 67 kB | `0987e60d1872477f` |
| `inputs/fonts/Inter-700.ttf` | font | 67 kB | `f6d6fc1ad1322668` |
