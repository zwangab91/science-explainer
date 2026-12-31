# Rebuild "Lasers"

Everything needed to make this film again, frame by frame. The film is drawn by the code here. No video generation model was used.

1. Download [lasers-rebuild.tar.gz](https://storage.googleapis.com/science-explainer-films/physics/lasers/opus5.6-medium/lasers-rebuild.tar.gz) (85 MB, SHA-256 `048590f0d09b8d7d569d55069c141315025ac7fcc27149223c4c26761fa7c462`) and unpack it. It holds the code you see in this folder plus the fonts, pictures, data and recorded sound.
2. On an empty Ubuntu 24.04, run [prepare-ubuntu.sh](../../../shared/prepare-ubuntu.sh) once as root.
3. Follow [BUILD.md](BUILD.md). It gives the commands in order, how long each step takes, what was tested against the published film, and what can differ.

[INPUTS.md](INPUTS.md) lists every outside file with its source and licence, including those that are fetched rather than shared. The exact tool versions are in [versions.txt](versions.txt). General notes are in [Rebuilding a film](../../../shared/REBUILDING.md).

## Files that are only in the download

| File | Kind | Size | SHA-256 (first 16) |
|---|---|---|---|
| `inputs.sha256` | other | 4 kB | `64b6498966d73b68` |
| `src/web/a/bar.png` | picture | 1,330 kB | `cf2d30363e72649b` |
| `src/web/a/desk_amb.png` | picture | 1,463 kB | `bf96ba51aa6d4f0d` |
| `src/web/a/desk_bulb.png` | picture | 1,200 kB | `184f8477aaf4028f` |
| `src/web/a/desk_las.png` | picture | 1,228 kB | `62ac79acd99f24d8` |
| `src/web/a/dome_amb.png` | picture | 1,292 kB | `87bc74c861c5e0f1` |
| `src/web/a/dome_red.png` | picture | 335 kB | `9439a6634f722141` |
| `src/web/a/earth.jpg` | picture | 1,462 kB | `228deba2e4b60014` |
| `src/web/a/f_idle.fbx` | 3D model | 2,959 kB | `fd68b33ea9e290dc` |
| `src/web/a/f_walk.fbx` | 3D model | 1,003 kB | `e210c9e34949a4ea` |
| `src/web/a/fibre.png` | picture | 1,488 kB | `7520ab1041fd6dd6` |
| `src/web/a/m_idle.fbx` | 3D model | 2,419 kB | `818cc185af213905` |
| `src/web/a/m_walk.fbx` | 3D model | 959 kB | `93089851a370e3a1` |
| `src/web/a/mai_amb.png` | picture | 1,633 kB | `dd078f9d9c30cee9` |
| `src/web/a/mai_flash.png` | picture | 948 kB | `20db9c60848789e9` |
| `src/web/a/mai_ruby.png` | picture | 801 kB | `e3a33c63d0a36f2f` |
| `src/web/a/moon.jpg` | picture | 244 kB | `c9ea355fda8491e3` |
| `src/web/a/moon_red.png` | picture | 1,331 kB | `d7c298f14439ab16` |
| `src/web/a/moon_sun.png` | picture | 2,463 kB | `c0e6b27f9901ff13` |
| `src/web/a/p0.fbx` | 3D model | 609 kB | `8cbaf86576004b96` |
| `src/web/a/p0.png` | picture | 962 kB | `dec6d623372957f1` |
| `src/web/a/p1.fbx` | 3D model | 636 kB | `a1a0debc6851d0ff` |
| `src/web/a/p1.png` | picture | 1,023 kB | `5ccbffdeff981462` |
| `src/web/a/p2.fbx` | 3D model | 530 kB | `ba3d6050d57d806b` |
| `src/web/a/p2.png` | picture | 926 kB | `b4e9edddc576e3c5` |
| `src/web/a/p3.fbx` | 3D model | 592 kB | `faaa677ad270784b` |
| `src/web/a/p3.png` | picture | 970 kB | `72af38b12138b1a7` |
| `src/web/a/p4.fbx` | 3D model | 540 kB | `1c65e292e9057a23` |
| `src/web/a/p4.png` | picture | 876 kB | `4f355e35a700d7d0` |
| `src/web/a/p5.fbx` | 3D model | 514 kB | `7064a9f50c95975c` |
| `src/web/a/p5.png` | picture | 1,187 kB | `8586da59c150460b` |
| `src/web/a/p6.fbx` | 3D model | 536 kB | `cd0e17505d7b4148` |
| `src/web/a/p6.png` | picture | 1,071 kB | `7fb29c1bb6c768dc` |
| `src/web/a/p7.fbx` | 3D model | 516 kB | `acad3095ae886a58` |
| `src/web/a/p7.png` | picture | 849 kB | `4dde097bab1c22a6` |
| `src/web/a/simB.json` | large data file | 348 kB | `0e74a5dc9a1fed14` |
| `src/web/a/steel.png` | picture | 1,188 kB | `a8e3b54d262e75a7` |
| `audio/final-mix.flac` | other | 40,560 kB | `7fe505ca3b50b6d4` |
| `audio/final-mix.m4a` | other | 8,096 kB | `c61a5cead25f6869` |
| `audio/narration.flac` | other | 5,833 kB | `4bae277f0fc97ca0` |
| `fonts/InterDisplay-MediumItalic.otf` | other | 595 kB | `ca1760ec23b87184` |
